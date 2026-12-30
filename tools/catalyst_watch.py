"""Primary-source and high-signal media catalyst detector.
Scans RSS/Atom sources, records every seen item, but surfaces only keyword-relevant catalysts.
"""
import urllib.request, json, os, sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

SOURCES = [
    ('delvingbitcoin', 'https://delvingbitcoin.org/latest.rss'),
    ('ct-quantum', 'https://cointelegraph.com/rss/tag/quantum-computing'),
    ('openai-news', 'https://openai.com/news/rss.xml'),
    ('theblock', 'https://www.theblock.co/rss.xml'),
    ('decrypt', 'https://decrypt.co/feed'),
    ('ethereum-blog', 'https://blog.ethereum.org/feed.xml'),
    ('ethereum-research', 'https://ethresear.ch/latest.rss'),
    ('zcash-forum', 'https://forum.zcashcommunity.com/latest.rss'),
    ('near-gov', 'https://gov.near.org/latest.rss'),
    ('go-algorand-releases', 'https://github.com/algorand/go-algorand/releases.atom'),
    ('algorand-blog', 'https://algorand.co/blog/rss.xml'),
    ('deepmind-blog', 'https://deepmind.google/blog/rss.xml'),
    ('nearcore-releases', 'https://github.com/near/nearcore/releases.atom'),
    ('sui-releases', 'https://github.com/MystenLabs/sui/releases.atom'),
    ('subtensor-releases', 'https://github.com/opentensor/subtensor/releases.atom'),
]
STATE = '12_PREDICTIONS/catalyst_seen.json'
KEYWORDS = [
    'quantum','post-quantum','pq','cryptograph','xmss','ml-dsa','dilithium','leanxmss',
    'zcash',' zec','near','intents','x402','machine payments','stripe','tempo',
    'bittensor',' tao','anthropic','openai','cryptanalysis','shor','elliptic curve',
    'stealth account','bitcoin improvement','vault','qsecp','migration','hegot','izar','glamsterdam','waystone','hashstone','shrincs','p2mr','algorand','algo','sui','starknet','strk'
]


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=15).read()


def text_of(node, name):
    x = node.find(name)
    return x.text.strip() if x is not None and x.text else ''


def parse_items(raw):
    root = ET.fromstring(raw)
    rows = []
    for item in list(root.iter('item'))[:12]:
        rows.append({
            'title': text_of(item,'title'),
            'link': text_of(item,'link'),
            'date': text_of(item,'pubDate') or text_of(item,'published') or text_of(item,'updated'),
        })
    # Atom fallback
    if not rows:
        ns = {'a':'http://www.w3.org/2005/Atom'}
        for item in list(root.findall('a:entry', ns))[:12]:
            link = ''
            le = item.find('a:link', ns)
            if le is not None: link = le.attrib.get('href','')
            rows.append({'title': text_of(item,'{http://www.w3.org/2005/Atom}title'), 'link': link, 'date': text_of(item,'{http://www.w3.org/2005/Atom}updated')})
    return rows


RELEASE_SOURCES = {'go-algorand-releases','nearcore-releases','sui-releases','subtensor-releases'}

def relevant(title, source=None):
    if source in RELEASE_SOURCES:
        return True
    tl = title.lower()
    return any(k in tl for k in KEYWORDS)


def scan():
    os.makedirs('12_PREDICTIONS', exist_ok=True)
    seen = json.load(open(STATE)) if os.path.exists(STATE) else {}
    new_items = []
    health = {'ts': datetime.now(timezone.utc).isoformat(), 'sources': {}}
    for name, url in SOURCES:
        try:
            items = parse_items(fetch(url))
            health['sources'][name] = {'ok': True, 'items': len(items)}
            for it in items:
                title = it['title']
                if not title: continue
                key = f"{name}:{title[:90]}"
                if key not in seen:
                    seen[key] = datetime.now(timezone.utc).isoformat()
                    if relevant(title, name):
                        new_items.append((name, title, it.get('link',''), it.get('date','')))
        except Exception as e:
            health['sources'][name] = {'ok': False, 'error': repr(e)}
    json.dump(seen, open(STATE, 'w'))
    try:
        json.dump(health, open('03_MARKET_INTELLIGENCE/timeseries/catalyst-health.json', 'w'), indent=1)
    except Exception:
        pass
    return new_items

def write_items(items):
    os.makedirs('03_MARKET_INTELLIGENCE/timeseries', exist_ok=True)
    with open('03_MARKET_INTELLIGENCE/timeseries/catalyst-watch.jsonl','a') as f:
        for src,t,link,dt in items:
            f.write(json.dumps({'detected_utc':datetime.now(timezone.utc).isoformat(),'source':src,'title':t,'link':link,'published':dt})+'\n')

if __name__ == '__main__':
    import time
    while True:
        try:
            items = scan()
            if items:
                write_items(items)
                print(f"NEW RELEVANT ITEMS: {len(items)}", flush=True)
                for src, t, link, dt in items:
                    print(f"  [{src}] {t[:100]} | {dt} | {link}", flush=True)
            else:
                print("no new catalyst items", flush=True)
        except Exception as e:
            print('catalyst scan err',repr(e),flush=True)
        time.sleep(300)
