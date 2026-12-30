"""Crypto/macro RSS collector — continuous news scanning with keyword/symbol relevance scoring."""
import json, os, re, sys, time, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

BASE = '03_MARKET_INTELLIGENCE/timeseries'
os.makedirs(BASE, exist_ok=True)
OUT = f'{BASE}/news.jsonl'
SEEN = f'{BASE}/news-seen.json'
LOCK_PATH = f'{BASE}/news.lock'
FEEDS = {
    'coindesk': 'https://www.coindesk.com/arc/outboundfeeds/rss/',
    'cointelegraph': 'https://cointelegraph.com/rss',
    'decrypt': 'https://decrypt.co/feed',
    'theblock': 'https://www.theblock.co/rss.xml',
    'cryptonews': 'https://crypto.news/feed/',
    'cryptoslate': 'https://cryptoslate.com/feed/',
    'newsbtc': 'https://www.newsbtc.com/feed/',
    'utoday': 'https://u.today/rss',
    'blockchainreporter': 'https://blockchainreporter.net/feed/',
    'maxbit': 'https://maxbit.cc/feed/',
    'google-pq': 'https://news.google.com/rss/search?q=%28zcash%20OR%20bittensor%20OR%20starknet%20OR%20algorand%20OR%20quantum%20bitcoin%20OR%20post-quantum%20crypto%29%20when%3A2d&hl=en-US&gl=US&ceid=US%3Aen',
    'google-ai-crypto': 'https://news.google.com/rss/search?q=%28venice%20token%20OR%20near%20protocol%20OR%20sui%20crypto%20OR%20ethereum%20post-quantum%29%20when%3A2d&hl=en-US&gl=US&ceid=US%3Aen',
}
KEYWORDS = {
    'BTC': 3, 'bitcoin': 3, 'ZEC': 4, 'zcash': 4, 'STRK': 4, 'starknet': 4,
    'NEAR': 4, 'TAO': 4, 'bittensor': 4, 'VVV': 4, 'venice': 4, 'SUI': 3,
    'quantum': 4, 'post-quantum': 5, 'cryptography': 3, 'NSA': 4, 'ETF': 2,
    'hack': 3, 'exploit': 3, 'Fed': 2, 'rate': 1, 'liquidation': 2, 'regulation': 2,
}
try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
except Exception:
    pass


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 PROJECT_INFINITY research bot'})
    return urllib.request.urlopen(req, timeout=20).read()


def parse_dt(x):
    if not x:
        return None
    try:
        return parsedate_to_datetime(x).astimezone(timezone.utc).isoformat()
    except Exception:
        return x[:80]


def relevance(text):
    low = text.lower()
    score = 0; hits=[]
    for k,w in KEYWORDS.items():
        if k.lower() in low:
            score += w; hits.append(k)
    return score, hits


def cycle():
    try:
        seen = set(json.load(open(SEEN)))
    except Exception:
        seen = set()
    new=[]
    for source,url in FEEDS.items():
        try:
            root = ET.fromstring(fetch(url))
        except Exception as e:
            print('feed err',source,repr(e),flush=True);continue
        for item in root.findall('.//item')[:30]:
            title = ''.join(item.findtext('title') or '').strip()
            link = (item.findtext('link') or '').strip()
            desc = re.sub('<[^<]+?>',' ',item.findtext('description') or '')[:500]
            pub = parse_dt(item.findtext('pubDate') or item.findtext('date'))
            key = link or title
            if not title or key in seen:
                continue
            score,hits = relevance(title+' '+desc)
            rec={'ts':datetime.now(timezone.utc).isoformat(),'source':source,'title':title,'link':link,'published':pub,'score':score,'hits':hits,'desc':desc}
            new.append(rec);seen.add(key)
    if new:
        with open(OUT,'a') as f:
            for r in new:f.write(json.dumps(r)+'\n')
        json.dump(sorted(seen)[-5000:],open(SEEN,'w'))
    json.dump({'ts':datetime.now(timezone.utc).isoformat(),'new':len(new)},open(f'{BASE}/news-heartbeat.json','w'))
    print('news cycle new',len(new),flush=True)


if __name__ == '__main__':
    while True:
        try:cycle()
        except Exception as e:print('news collector err',repr(e),flush=True)
        time.sleep(900)
