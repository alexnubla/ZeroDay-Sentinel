import feedparser
import requests
import re
from datetime import datetime, timedelta

# Configuration
REPO_OWNER = "alex-nubla" # Replace with your actual GitHub username
REPO_NAME = "ZeroDay-Sentinel"
GITHUB_RAW_URL = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main/rss-sources.md"

# 1. RELEVANT Keywords (The "Signal")
# Focused on technical substance, AI/Security intersection, and cloud infrastructure.
RELEVANT_KEYWORDS = [
    'cve', 'exploit', 'zero-day', 'ai', 'llm', 'cloud', 'breach', 
    'supply chain', 'npm', 'pypi', 'container', 'kubernetes', 
    'privilege escalation', 'injection', 'bypass', 'jailbreak', 
    'prompt injection', 'agent', 'model release', 'iam', 'misconfiguration'
]

# 2. SKIPPABLE Keywords (The "Noise")
# Items to ignore based on your "Skippable" section.
SKIP_KEYWORDS = [
    'phishing kit', 'career', 'recruitment', 'opinion', 'marketing',
    'cost optimization', 'generic enterprise', 'ransomware victim'
]

def get_rss_links():
    """Fetches rss-sources.md and extracts all valid RSS/Atom URLs."""
    try:
        response = requests.get(GITHUB_RAW_URL, timeout=10)
        if response.status_code != 200:
            return []
        # Regex to find URLs ending in .xml, .rss, or /feed
        urls = re.findall(r'(https?://[^\s]+(?:\.xml|\.rss|/feed))', response.text)
        return list(set(urls))
    except Exception as e:
        print(f"Error fetching source list: {e}")
        return []

def is_relevant(title):
    """Checks if an item matches our 'Relevant' criteria and avoids 'Skippable' ones."""
    lower_title = title.lower()
    
    # If it contains skippable terms, ignore it immediately
    if any(kw in lower_title for kw in SKIP_KEYWORDS):
        return False
        
    # If it contains relevant terms, keep it
    return any(kw in lower_title for kw in RELEVANT_KEYWORDS)

def fetch_new_items(feeds, hours=24):
    new_items = []
    cutoff_time = datetime.now() - timedelta(hours=hours)
    
    for url in feeds:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                # Check if the item has a date and if it's recent
                if hasattr(entry, 'published_parsed') and entry.published_parsed:
                    item_date = datetime(*entry.published_parsed[:6])
                    if item_date > cutoff_time:
                        if is_relevant(entry.title):
                            new_items.append({
                                'title': entry.title,
                                'link': entry.link,
                                'source': feed.feed.title if hasattr(feed.feed, 'title') else url
                            })
        except Exception:
            continue
    return new_items

if __name__ == "__main__":
    print("🕵️ ZeroDay-Sentinel: Scanning global signals...")
    links = get_rss_links()
    print(f"📡 Monitoring {len(links)} sources from rss-sources.md")
    
    threats = fetch_new_items(links)
    
    if threats:
        print(f"🚨 Found {len(threats)} relevant threats:")
        for t in threats:
            print(f"- [{t['source']}] {t['title']}")
    else:
        print("✅ No new high-priority threats found in the last 24h.")
