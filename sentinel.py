import feedparser
import requests
import re
import os
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta, date

# ==============================================================================
# CONFIGURATION
# ==============================================================================
REPO_OWNER = "alexnubla" 
REPO_NAME = "ZeroDay-Sentinel"
GITHUB_RAW_URL = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main/rss-sources.md"

# Email Configuration (Loaded from GitHub Secrets)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "")
RECIPIENT_EMAILS = [e.strip() for e in os.getenv("RECIPIENT_EMAILS", "").split(",") if e.strip()]

# Signal vs Noise Keywords
RELEVANT_KEYWORDS = [
    'cve', 'exploit', 'zero-day', 'ai', 'llm', 'cloud', 'breach', 
    'supply chain', 'npm', 'pypi', 'container', 'kubernetes', 
    'privilege escalation', 'injection', 'bypass', 'jailbreak', 
    'prompt injection', 'agent', 'model release', 'iam', 'misconfiguration',
    'csharp', '.net', 'php', 'soc2', 'compliance',
    'ai-model-security', 'model-backdoor', 'weight-poisoning', 'inference-vuln', 
    'agentic-exploit', 'compliance-risk', 'audit-gap'
]

SKIP_KEYWORDS = [
    'phishing kit', 'career', 'recruitment', 'opinion', 'marketing',
    'cost optimization', 'generic enterprise', 'ransomware victim'
]

# ==============================================================================
# CORE LOGIC
# ==============================================================================
def get_rss_links():
    """Fetches rss-sources.md and extracts valid RSS/Atom URLs."""
    try:
        response = requests.get(GITHUB_RAW_URL, timeout=10)
        if response.status_code != 200:
            print(f"❌ Failed to fetch rss-sources.md: HTTP {response.status_code}")
            return []
        
        # Step 1: Extract ALL http/https URLs regardless of markdown or plain text format
        all_urls = re.findall(r'https?://[^\s\)]+', response.text)
        
        # Step 2: Filter for actual RSS/Atom feed indicators
        feed_indicators = ['.xml', '.rss', '/feed', '/atom', 'Feedburner']
        rss_urls = [
            url.rstrip('/').rstrip('?') 
            for url in all_urls 
            if any(indicator in url.lower() for indicator in feed_indicators)
        ]
        
        cleaned_urls = list(set(rss_urls))
        print(f"📡 Extracted {len(cleaned_urls)} unique RSS sources")
        return cleaned_urls
        
    except Exception as e:
        print(f"❌ Error fetching source list: {e}")
        return []

def is_relevant(title):
    """Filters items based on Relevant vs Skippable criteria."""
    lower_title = title.lower()
    if any(kw in lower_title for kw in SKIP_KEYWORDS):
        return False
    return any(kw in lower_title for kw in RELEVANT_KEYWORDS)

def fetch_new_items(feeds, hours=24):
    """Scans feeds for relevant items within the specified timeframe."""
    new_items = []
    cutoff_time = datetime.now() - timedelta(hours=hours)
    
    for url in feeds:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    item_date = datetime(*entry.published_parsed[:6])
                    if item_date > cutoff_time and is_relevant(entry.title):
                        new_items.append({
                            'title': entry.title,
                            'link': entry.link,
                            'source': feed.feed.title if hasattr(feed.feed, 'title') else url
                        })
        except Exception:
            continue
    return new_items

def extract_trending_cves(entries):
    """Extracts and ranks CVEs from threat entries."""
    cve_pattern = re.compile(r'CVE-\d{4}-\d{4,7}')
    cve_counts = {}
    
    for entry in entries:
        # Search both title and summary/description
        text_to_search = entry.get('title', '') + ' ' + entry.get('summary', '')
        matches = cve_pattern.findall(text_to_search)
        for cve in matches:
            cve_counts[cve] = cve_counts.get(cve, 0) + 1
            
    # Return top 15 most mentioned CVEs
    return sorted(cve_counts.items(), key=lambda x: x[1], reverse=True)[:15]

def save_dashboard_data(threats, source_count):
    """Saves daily snapshot AND maintains 7-day rolling history."""
    today = date.today().isoformat()
    
    # ✅ CRITICAL: Call the extraction function here
    trending_cves = extract_trending_cves(threats)
    
    output = {
        "date": today,
        "last_updated": datetime.now().isoformat(),
        "total_sources_monitored": source_count,
        "relevant_threats": threats,
        "trending_cves": [{"id": cve, "mentions": count} for cve, count in trending_cves]  # ✅ Add this line
    }
    
    os.makedirs("public/data", exist_ok=True)
    
    # Save dated file
    with open(f"public/data/{today}.json", "w") as f:
        json.dump(output, f, indent=2)
        
    # Save default file
    with open("public/data/threats.json", "w") as f:
        json.dump(output, f, indent=2)
    
    # Cleanup old files (7 days)
    cutoff = date.today() - timedelta(days=7)
    for fname in os.listdir("public/data"):
        if fname.endswith(".json") and fname != "threats.json":
            try:
                file_date = date.fromisoformat(fname.replace(".json", ""))
                if file_date < cutoff:
                    os.remove(f"public/data/{fname}")
                    print(f"🗑️ Cleaned up old data: {fname}")
            except ValueError:
                continue
                
    # ✅ Updated log message to confirm CVE extraction worked
    print(f"💾 Saved {today}.json | Total threats: {len(threats)} | Trending CVEs: {len(trending_cves)}")

def send_email(threats):
    """Formats and sends the threat digest via SMTP."""
    if not SENDER_EMAIL or not RECIPIENT_EMAILS:
        print("⚠️ Email credentials missing. Skipping send.")
        return

    msg = MIMEMultipart('alternative')
    msg['Subject'] = f"🚨 ZeroDay Sentinel: {len(threats)} New Threats Detected"
    msg['From'] = SENDER_EMAIL
    msg['To'] = ", ".join(RECIPIENT_EMAILS)

    html_body = "<html><body style='font-family: sans-serif;'>"
    html_body += "<h2 style='color: #d9534f;'>Daily Threat Intelligence Summary</h2>"
    html_body += f"<p>Found <strong>{len(threats)}</strong> relevant items:</p><ul>"
    
    for t in threats:
        html_body += f"<li style='margin-bottom: 10px;'><strong>[{t['source']}]</strong> <a href='{t['link']}' style='color: #337ab7;'>{t['title']}</a></li>"
        
    html_body += "</ul><hr><p style='font-size: 12px; color: #777;'><em>Generated by The AI Council ZeroDay-Sentinel</em></p></body></html>"
    
    msg.attach(MIMEText(html_body, 'html'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECIPIENT_EMAILS, msg.as_string())
        server.quit()
        print("📧 Email sent successfully to stakeholders.")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

# ==============================================================================
# EXECUTION
# ==============================================================================
if __name__ == "__main__":
    print("🕵️ ZeroDay-Sentinel: Scanning global signals...")
    links = get_rss_links()
    
    threats = fetch_new_items(links, hours=24) 
    
    if threats:
        print(f"🚨 Found {len(threats)} relevant threats:")
        for t in threats:
            print(f"- [{t['source']}] {t['title']}")
        send_email(threats)
    else:
        print("✅ No new high-priority threats found in the last 24h.")
    
    # ALWAYS generate JSON for the website, even if no new threats found
    save_dashboard_data(threats, len(links))
