# src/config/sources.py
# Curated list of trusted AI & tech RSS feeds for the Scout Agent.
# Note: feedparser.USER_AGENT is configured globally in the agents to prevent
# blocking from sites like openai.com and blog.google.

from urllib.parse import quote_plus


def _gnews(query: str) -> str:
    """Google News topic feed: works for IGs with no dedicated blog RSS."""
    return (
        "https://news.google.com/rss/search?q="
        + quote_plus(query)
        + "&hl=en-US&gl=US&ceid=US:en"
    )


AI_RSS_FEEDS = [
    # --- Major Tech & AI News ---
    "https://openai.com/news/rss.xml",
    "https://huggingface.co/blog/feed.xml",
    "https://blog.google/technology/ai/rss/",
    "https://deepmind.google/blog/rss.xml",
    "https://blogs.nvidia.com/feed/",
    "https://blogs.nvidia.com/blog/category/deep-learning/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://feeds.arstechnica.com/arstechnica/technology-lab",
    "https://techcrunch.com/tag/artificial-intelligence/feed/",
    "https://www.technologyreview.com/topic/artificial-intelligence/feed/",
    "https://planet-ai.net/rss.xml",

    # --- Research & Academic ---
    "https://rss.arxiv.org/rss/cs.AI",
    "https://rss.arxiv.org/rss/cs.LG",
    "https://rss.arxiv.org/rss/cs.CL",
    "https://www.amazon.science/index.rss",
    "https://blog.ml.cmu.edu/feed/",
    "https://lilianweng.github.io/lil-log/feed.xml",
    "https://jalammar.github.io/feed.xml",

    # --- Aggregated / Community ---
    "https://hnrss.org/frontpage?q=AI",
    "https://hnrss.org/best",  # Community-curated best stories - high signal

    # --- Model / product releases (was Data Science + Generative AI) ---
    "https://medium.com/feed/kaggle-blog",
    "https://towardsdatascience.com/feed",
    "https://www.kdnuggets.com/feed",
    "https://databricks.com/feed",
    "https://aws.amazon.com/blogs/big-data/feed/",
    "https://machinelearningmastery.com/blog/feed/",
]


WEB_DEV_RSS_FEEDS = [
    "https://blog.pragmaticengineer.com/rss/",
    "https://github.blog/engineering/feed/",
    "https://slack.engineering/feed",
    "https://devblogs.microsoft.com/feed/",
    "https://aws.amazon.com/blogs/aws/feed/",
    "https://www.producthunt.com/feed",
    "https://hnrss.org/launches",
    "https://hnrss.org/show",
    "https://www.ycombinator.com/blog/feed",
    "https://techcrunch.com/feed/",
    "https://css-tricks.com/feed/",
    "https://smashingmagazine.com/feed/",
    "https://frontendfoc.us/rss",
    "https://davidwalsh.name/feed"
]

UI_UX_RSS_FEEDS = [
    "https://uxdesign.cc/feed",
    "https://www.awwwards.com/blog/feed/",
    "https://uxplanet.org/feed",
    # --- Added: balance coverage (3 → 8 feeds) ---
    "https://www.nngroup.com/feed/rss/",          # Nielsen Norman Group — UX research gold standard
    "https://alistapart.com/main/feed/",           # A List Apart — web design standards & best practices
    "https://www.uxmatters.com/index.xml",         # UXmatters — UX practice & research
    "https://www.webdesignerdepot.com/feed/",      # Webdesigner Depot — design trends & tutorials
    "https://uxmovement.com/feed/",                # UX Movement — UI patterns and usability
]

CYBER_SEC_RSS_FEEDS = [
    "https://krebsonsecurity.com/feed/",
    "https://thehackernews.com/feeds/posts/default",
    # --- Added: balance coverage (2 → 8 feeds) ---
    "https://www.bleepingcomputer.com/feed/",      # BleepingComputer — breach reporting & malware
    "https://www.darkreading.com/rss.xml",         # Dark Reading — enterprise security analysis
    "https://www.securityweek.com/feed/",          # SecurityWeek — CVE coverage & breach reports
    "https://feeds.feedburner.com/eset/blog",      # ESET — threat research & malware analysis
    "https://www.infosecurity-magazine.com/rss/news/",  # Infosecurity Magazine — industry news
    "https://www.cybersecuritydive.com/feeds/news/",    # Cybersecurity Dive — enterprise security
    "https://blog.qualys.com/feed",                # Qualys — vulnerability research
]

DEVOPS_RSS_FEEDS = [
    "https://kubernetes.io/feed.xml",              # Kubernetes — orchestration & platform
    "https://aws.amazon.com/blogs/devops/feed/",   # AWS DevOps — CI/CD & cloud delivery
    "https://thenewstack.io/feed/",                # The New Stack — cloud native & platform eng
    "https://www.hashicorp.com/blog/feed.xml",     # HashiCorp — Terraform, Vault, IaC
    "https://www.redhat.com/en/rss/blog",          # Red Hat — Linux, OpenShift, automation
    "https://stackoverflow.blog/feed/",            # Stack Overflow — engineering practice
    "https://www.infoq.com/feed/",                 # InfoQ — architecture & DevOps reporting
]

GAME_DEV_RSS_FEEDS = [
    "https://www.gamedeveloper.com/rss.xml",       # Game Developer (Gamasutra successor)
    "https://80.lv/feed/",                         # 80 Level — art, tech & production
    "https://unity.com/blog/feed",                 # Unity Blog — engine & tooling
    "https://www.gamesindustry.biz/feed",          # GamesIndustry.biz — industry news
    "https://www.pocketgamer.biz/rss/",            # PocketGamer.biz — mobile games market
    "https://gamedevjs.com/feed/",                 # Gamedev.js — web/HTML5 game dev
]

DATA_ANALYTICS_RSS_FEEDS = [
    "https://www.analyticsvidhya.com/feed/",               # Analytics Vidhya — analytics practice
    "https://powerbi.microsoft.com/en-us/blog/feed/",      # Power BI — BI platform updates
    "https://www.kdnuggets.com/feed",                      # KDnuggets — analytics & data mining
    "https://www.datamation.com/feed/",                    # Datamation — enterprise analytics
]

DSA_RSS_FEEDS = [
    "https://dev.to/feed/tag/algorithms",                  # DEV — algorithms
    "https://dev.to/feed/tag/leetcode",                    # DEV — LeetCode practice
    "https://dev.to/feed/tag/dsa",                         # DEV — DSA fundamentals
    "https://medium.com/feed/tag/competitive-programming", # Medium — competitive programming
    "https://medium.com/feed/tag/algorithms",              # Medium — algorithms
    "https://medium.com/feed/tag/data-structures",         # Medium — data structures
    "https://medium.com/feed/tag/leetcode",                # Medium — LeetCode solutions
    "https://www.hackerrank.com/blog/feed/",               # HackerRank — problem solving
    "https://www.codingninjas.com/blog/feed/",             # Coding Ninjas — DSA tutorials
]

BLOCKCHAIN_RSS_FEEDS = [
    "https://cointelegraph.com/rss",                        # Cointelegraph — market & tech news
    "https://www.coindesk.com/arc/outboundfeeds/rss/",      # CoinDesk — industry reporting
    "https://decrypt.co/feed",                             # Decrypt — Web3 & crypto news
    "https://blog.ethereum.org/feed.xml",                  # Ethereum Foundation — protocol updates
    "https://www.theblock.co/rss.xml",                     # The Block — institutional crypto
    "https://cryptoslate.com/feed/",                       # CryptoSlate — market analysis
    "https://bitcoinmagazine.com/.rss/full/",              # Bitcoin Magazine — Bitcoin ecosystem
]

QUANTUM_RSS_FEEDS = [
    "https://quantumcomputingreport.com/feed/",            # Quantum Computing Report — industry
    "https://thequantuminsider.com/feed/",                 # The Quantum Insider — ecosystem news
    "https://www.nature.com/npjqi.rss",                    # npj Quantum Information — research
    "https://www.sciencedaily.com/rss/computers_math/quantum_computers.xml",  # ScienceDaily
    "https://www.nextplatform.com/feed/",                  # The Next Platform — HPC & quantum
]

IOT_ROBOTICS_RSS_FEEDS = [
    "https://www.therobotreport.com/feed/",                # The Robot Report — robotics industry
    "https://spectrum.ieee.org/feeds/topic/robotics.rss",  # IEEE Spectrum — robotics research
    "https://hackaday.com/feed/",                          # Hackaday — hardware & embedded builds
    "https://www.raspberrypi.com/news/feed/",              # Raspberry Pi — SBC & maker projects
    "https://www.roboticsbusinessreview.com/feed/",        # Robotics Business Review
    "https://iot-analytics.com/feed/",                     # IoT Analytics — market research
    "https://spectrum.ieee.org/feeds/topic/consumer-electronics.rss",  # IEEE Spectrum — devices
]

MOBILE_RSS_FEEDS = [
    "https://android-developers.googleblog.com/feeds/posts/default",
    "https://reactnative.dev/blog/rss.xml",
    _gnews("mobile app development iOS Android"),
]

PRODUCT_MANAGEMENT_RSS_FEEDS = [
    "https://www.svpg.com/feed/",
    _gnews("product management SaaS"),
]

ENTREPRENEURSHIP_RSS_FEEDS = [
    "https://www.entrepreneur.com/latest.rss",
    _gnews("startups entrepreneurship funding"),
]

AR_VR_RSS_FEEDS = [
    "https://www.roadtovr.com/feed/",
    "https://uploadvr.com/feed/",
    _gnews("AR VR headset spatial computing"),
]

SPACE_RSS_FEEDS = [
    "https://spacenews.com/feed/",
    "https://www.nasa.gov/rss/dyn/breaking_news.rss",
    _gnews("space exploration satellite launch"),
]

QA_RSS_FEEDS = [
    _gnews("software testing quality assurance automation"),
]

DIGITAL_MARKETING_RSS_FEEDS = [
    "https://blog.hubspot.com/marketing/rss.xml",
    _gnews("digital marketing SEO social media"),
]

HR_RSS_FEEDS = [
    "https://www.hrdive.com/feeds/news/",
    _gnews("human resources workplace hiring"),
]

PROJECT_MANAGEMENT_RSS_FEEDS = [
    _gnews("project management agile delivery"),
]

STRATEGIC_LEADERSHIP_RSS_FEEDS = [
    _gnews("business leadership strategy management"),
]

CREATIVE_DESIGN_RSS_FEEDS = [
    "https://www.creativebloq.com/feeds/tag/design",
    "https://abduzeedo.com/rss.xml",
    _gnews("graphic design branding illustration"),
]

NO_CODE_RSS_FEEDS = [
    "https://zapier.com/blog/feeds/latest/",
    _gnews("no code low code automation"),
]

BECKN_RSS_FEEDS = [
    _gnews("beckn protocol ONDC open network"),
]

CIVIL_RSS_FEEDS = [
    "https://www.constructiondive.com/feeds/news/",
    _gnews("civil engineering infrastructure construction"),
]

COMICS_RSS_FEEDS = [
    "https://www.comicsbeat.com/feed/",
    _gnews("comics graphic novels manga"),
]

MUV_RSS_FEEDS = [
    _gnews("mulearn"),
]

GENERAL_TECH_RSS_FEEDS = [
    "https://feeds.arstechnica.com/arstechnica/index",
    _gnews("technology industry news"),
]

ALL_RSS_FEEDS = {
    "AI": AI_RSS_FEEDS,
    "Web Development": WEB_DEV_RSS_FEEDS,
    "UI/UX": UI_UX_RSS_FEEDS,
    "Cyber Security": CYBER_SEC_RSS_FEEDS,
    "Devops": DEVOPS_RSS_FEEDS,
    "Game Dev": GAME_DEV_RSS_FEEDS,
    "Data Analytics": DATA_ANALYTICS_RSS_FEEDS,
    "Data Structures and Algorithm": DSA_RSS_FEEDS,
    "Blockchain": BLOCKCHAIN_RSS_FEEDS,
    "Quantum Computing": QUANTUM_RSS_FEEDS,
    "Internet Of Things (IOT) And Robotics": IOT_ROBOTICS_RSS_FEEDS,
    "Mobile Development": MOBILE_RSS_FEEDS,
    "Product Management": PRODUCT_MANAGEMENT_RSS_FEEDS,
    "Entrepreneurship": ENTREPRENEURSHIP_RSS_FEEDS,
    "Ar Vr Mr": AR_VR_RSS_FEEDS,
    "Space": SPACE_RSS_FEEDS,
    "Quality Assurance": QA_RSS_FEEDS,
    "Digital Marketing": DIGITAL_MARKETING_RSS_FEEDS,
    "Human Resources": HR_RSS_FEEDS,
    "Project Management": PROJECT_MANAGEMENT_RSS_FEEDS,
    "Strategic Leadership": STRATEGIC_LEADERSHIP_RSS_FEEDS,
    "Creative Design": CREATIVE_DESIGN_RSS_FEEDS,
    "No Or Low Code": NO_CODE_RSS_FEEDS,
    "Beckn": BECKN_RSS_FEEDS,
    "Civil": CIVIL_RSS_FEEDS,
    "Comics": COMICS_RSS_FEEDS,
    "MuV": MUV_RSS_FEEDS,
    "General Tech": GENERAL_TECH_RSS_FEEDS,
}


def group_feeds_by_url(feeds_by_ig: dict) -> dict:
    """Group {ig: [feed urls]} into {feed url: [igs]} preserving order.

    Shared feed URLs are fetched once and attributed to every IG that lists
    them, instead of being requested repeatedly.
    """
    grouped: dict = {}
    for ig_name, urls in (feeds_by_ig or {}).items():
        for url in urls or []:
            if not url:
                continue
            owners = grouped.setdefault(url, [])
            if ig_name not in owners:
                owners.append(ig_name)
    return grouped

# Source priority boost for quality scoring.
# Added to the LLM quality_score (capped at 10) to prioritize trusted sources.
SOURCE_PRIORITY = {
    "RSS": 2,           # Curated RSS feeds — highest trust
    "Tavily": 0,        # Tavily search — moderate trust
    "DuckDuckGo": 0,    # DuckDuckGo search — no boost
    "API": 1,           # Hackathon APIs — direct source
    "Firecrawl": 1,     # Firecrawl scraped — direct source
}

# Model/product release sources that must not be missed by the daily
# classification cap, even when a same-day feed flush outnumbers them.
RELEASE_DOMAINS = [
    "openai.com",
    "deepmind.google",
    "anthropic.com",
    "huggingface.co",
    "blog.google",
    "blogs.nvidia.com",
    "ai.meta.com",
    "meta.ai",
]

# First-party domains that get an extra scoring boost.
# Items from these domains are more likely to be original announcements.
FIRST_PARTY_DOMAINS = [
    "openai.com",
    "deepmind.google",
    "blog.google",
    "blogs.nvidia.com",
    "huggingface.co",
    "anthropic.com",
    "meta.ai",
    "ai.meta.com",
    "github.blog",
    "devblogs.microsoft.com",
    "aws.amazon.com",
    "cloud.google.com",
    "figma.com",
    "cisa.gov",
]
