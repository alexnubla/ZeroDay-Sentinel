# RSS Sources — AI & Security Signal

These are the sources the fetcher checks during each digest run.

---

## General Cybersecurity & Threat Intelligence — Primary

- The Hacker News — https://feeds.feedburner.com/TheHackersNews
- BleepingComputer — https://www.bleepingcomputer.com/feed/
- Krebs on Security — https://krebsonsecurity.com/feed/
- Dark Reading — https://www.darkreading.com/rss.xml
- Unit 42 Palo Alto Networks — https://unit42.paloaltonetworks.com/feed/
- Securelist (Kaspersky) — https://securelist.com/feed/
- The Record (Recorded Future) — https://therecord.media/feed
- Flashpoint Intel — https://flashpoint.io/blog/category/intelligence/feed/
- SecurityWeek — https://feeds.feedburner.com/securityweek
- CrowdStrike Blog — https://www.crowdstrike.com/en-us/blog/feed
- Cofense — https://cofense.com/feed
- SANS Internet Storm Center (Daily Podcast) — https://isc.sans.edu/dailypodcast.xml

## Malware URLs & IOC Feeds (Technical/Blocklists)

- URLhaus Recent Malware URLs — https://urlhaus.abuse.ch/downloads/text_recent/ (TXT)
- URLhaus Full Malware URL List — https://urlhaus.abuse.ch/downloads/text/ (TXT)
- URLhaus Database Export — https://urlhaus.abuse.ch/downloads/csv/ (CSV)
- URLhaus Response Policy Zone — https://urlhaus.abuse.ch/downloads/rpz/ (RPZ)

## Government, Compliance & SOC2

- CISA Known Exploited Vulnerabilities (KEV) - https://www.cisa.gov/known-exploited-vulnerabilities-catalog/rss.xml
- CISA Alerts — https://www.cisa.gov/cybersecurity-advisories/all.xml
- NVD (National Vulnerability Database) - https://nvd.nist.gov/feeds/xml/cve/misc/nvd-rss-analyzed.xml
- FBI Flash Alerts - https://www.fbi.gov/news/stories/rss.xml
- OWASP Top 10 for LLMs - https://owasp.org/www-project-top-10-for-large-language-model-applications/feed/
- ENISA (EU Cybersecurity Agency) - https://www.enisa.europa.eu/news/rss
- NCSC UK (National Cyber Security Centre) - https://www.ncsc.gov.uk/api/1/services/v1/news-rss-feed.xml
- ISO 27001 Academy (Standards Updates) - https://27001academy.com/feed/
- FTC Consumer Protection (Privacy Enforcement) - https://www.ftc.gov/news-events/news/press-releases/rss.xml
- NIST CSF Updates - https://csrc.nist.gov/feeds/csf-updates.xml

## Cloud & Infrastructure (Azure/AWS/GCP/Edge)

- Microsoft Security Response Center (MSRC) — https://msrc.microsoft.com/blog/feed
- AWS Security Blog — https://aws.amazon.com/blogs/security/feed/
- AWS News Blog — https://aws.amazon.com/blogs/aws/feed/
- Google Cloud Security — https://cloudblog.withgoogle.com/products/identity-security/rss/
- Google Cloud Threat Intelligence — https://cloud.google.com/blog/topics/threat-intelligence/feed
- Datadog Security Labs — https://securitylabs.datadoghq.com/rss/feed.xml
- Sysdig Blog — https://sysdig.com/feed/
- Cloudflare Security Blog — https://blog.cloudflare.com/tag/security/rss/
- Wiz Blog Research - https://www.wiz.io/feed/rss.xml


## Developer, Supply Chain & Language Specific

- Snyk Vulnerability DB - https://snyk.io/vuln/feed/
- OpenSSF Blog - https://openssf.org/blog/feed/
- GitHub Security Advisories - https://github.blog/category/security/advisories/feed/
- Hugging Face Security - https://huggingface.co/blog/security/feed
- Hugging Face Blog — https://huggingface.co/blog/feed.xml

## Cybersecurity — Research, Offensive & Threat Intel

- SentinelOne Labs — https://www.sentinelone.com/feed/
- Cisco Talos — https://blog.talosintelligence.com/rss/
- PortSwigger Research — https://portswigger.net/research/rss
- Trail of Bits — https://blog.trailofbits.com/feed/
- Google Project Zero — https://projectzero.google/feed.xml
- watchTowr Labs — https://labs.watchtowr.com/rss/
- The DFIR Report — https://thedfirreport.com/feed/

## AI Security & LLM Red-Teaming

- arXiv CS.CR (Cryptography & Security / Adversarial ML) — https://rss.arxiv.org/rss/cs.CR
- Hugging Face Security — https://huggingface.co/blog/security/feed
- OWASP Top 10 for LLMs — https://owasp.org/www-project-top-10-for-large-language-model-applications/feed/
- Microsoft Security Response Center (AI Red Team tag/releases) — https://msrc.microsoft.com/blog/feed
- Lakera Blog (AI Security & Agentic Red-Teaming) — *check `https://www.lakera.ai/blog/rss.xml` or subscribe via aggregator*
- MITRE ATLAS (Adversarial Threat Landscape for AI Systems) — *track GitHub releases/commits at `https://github.com/mitre-atlas/atlas-data/releases.atom`*

> **Filtering tip:** `arXiv CS.CR` is high-volume. Filter titles/abstracts in your fetcher for keywords like `prompt injection`, `jailbreak`, `red team`, `LLM`, `agent`, `MCP`, or `adversarial`.

## CVE & Patch Tracking

- MITRE CVE - https://cve.mitre.org/data/downloads/allitems.xml
- OpenCVE - https://www.opencve.io/feed.xml
- Apache Security Announcements - https://blogs.apache.org/security/feed/
- Oracle Critical Patch Update - https://blogs.oracle.com/security/feed/
- Cisco Security Advisories - https://tools.cisco.com/security/center/rss/CiscoSecurityAdvisory.xml
- OSV.dev (Open Source Vulnerabilities) - https://osv.dev/feed/all.json

## AI — Labs & Model Launches

- OpenAI Blog — https://openai.com/blog/rss.xml
- Google DeepMind — https://deepmind.google/blog/rss.xml
- Google AI Blog — https://blog.google/technology/ai/rss/

> **No RSS available:** Anthropic, Meta AI, DeepSeek, Zhipu/GLM, Alibaba Qwen.
> These are covered via Twitter/X feeds below and TechCrunch AI.

## AI — News & Analysis

- TechCrunch AI — https://techcrunch.com/category/artificial-intelligence/feed/
- The Verge AI — https://www.theverge.com/rss/ai-artificial-intelligence/index.xml
- MIT Technology Review (AI Topic) - https://www.technologyreview.com/topic/artificial-intelligence/feed/
- VentureBeat AI - https://venturebeat.com/category/ai/feed/
- The Decoder (English) - https://the-decoder.com/feed/
- arXiv CS.AI - http://export.arxiv.org/rss/cs.AI
- Papers With Code (Trending) - https://paperswithcode.com/rss
- Hugging Face Daily Papers - https://huggingface.co/papers/rss

## Twitter / X (manual — automation blocked)

X/Twitter blocks all public RSS bridges (RSSHub, Nitter). These accounts are
worth checking manually until a self-hosted solution is set up. To automate
later: self-host RSSHub with Twitter API keys, or use a paid service like
RSS.app.

### AI Labs (no RSS feed — Twitter is the primary channel)

- @AnthropicAI — Anthropic launches, Claude updates, safety research
- @OpenAI — covered by blog RSS, but Twitter has faster announcements
- @GoogleDeepMind — covered by blog RSS
- @huggingface — covered by blog RSS
- @deepseek_ai — DeepSeek model releases (no blog RSS exists)
- @Alibaba_Qwen — Qwen model releases (no blog RSS exists)

### Security Researchers

- @_JohnHammond — exploit demos, CTF content
- @SwiftOnSecurity — infosec commentary, Windows security
- @GossiTheDog — threat intel, enterprise security
- @taviso — Google Project Zero researcher
- @ProjectDiscovery — nuclei, security tooling
- @PortSwigger — web security research

> **Note on cloud security vendors:** Datadog Security Labs, Sysdig, and
> Cloudflare are now included above. Wiz, Upwind, Orca, and Aqua Security
> are still easiest to track via RSS aggregators or the Primary cybersec feeds.

---

## What's Relevant vs Skippable

### RELEVANT — include in digest

**Security (technical focus):**
- Novel attack techniques, exploitation primitives, kill chains
- Critical/high CVEs, especially under active exploitation
- Supply chain compromises (npm, PyPI, GitHub Actions, container images)
- Zero-days with technical detail
- Offensive/defensive tool releases with real utility
- Major breaches ONLY if technically interesting or > 100k users
- Source code leaks, credential exposures

**Cloud (AWS, GCP, Azure):**
- New cloud service launches with security implications
- IAM misconfigurations, privilege escalation, cross-account attacks
- Container/Kubernetes security findings
- Cloud-native security tool releases (Wiz, Datadog, Upwind, Orca findings)
- Cloud provider security incidents or outages
- CSPM/CNAPP/CWPP tool capabilities that matter to practitioners

**AI (launches & substance):**
- New model releases from any lab (Anthropic, OpenAI, Google, Meta, Chinese labs)
- Significant model updates, benchmarks, capability jumps
- AI safety incidents, jailbreaks, prompt injection research
- AI + security intersection (LLM vulns, AI-assisted attacks, AI in defense)
- Developer tool launches (agents, APIs, frameworks)
- Regulatory actions with real impact on AI deployment

### SKIPPABLE — list in digest but don't draft a post

- Generic breach disclosures without technical substance ("X company got hacked")
- Regional/local incidents (city government ransomware, single-org phishing)
- Individual phishing kits without novel technique
- Ransomware victim disclosures without TTPs or IOCs
- "FBI/CISA warns" advisories without new IOCs or technical guidance
- Generic enterprise IT (cloud migration, cost optimization)
- Marketing content disguised as news
- Opinion pieces without news value
- Recruitment or career content
- Duplicate coverage (pick the best source, skip the rest)
- Routine patch Tuesday unless a single CVE is critical + exploited
