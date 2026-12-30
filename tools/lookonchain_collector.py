"""Lookonchain smart-money/on-chain intelligence collector.
Scrapes the SEO static feed list every 5 minutes, stores new feed items, and enriches relevant items with detail timestamps/links. This is a high-signal source for whale flow, exchange withdrawals, staking, insider selling, and narrative catalysts.
"""
import json,os,re,time,html as htmlmod,urllib.request,sys
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/lookonchain-feeds.jsonl';LOCK=f'{BASE}/lookonchain.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
HOME='https://www.lookonchain.com/'
ASSET_RE=re.compile(r'\$([A-Z0-9]{2,12})')
RELEVANT=set('BTC ETH SOL TAO ZEC SUI NEAR VVV ALGO XRP DOGE ADA UNI HYPE ENA TEZOS XTZ'.split())|set(['whale','stake','staked','withdraw','withdraws','dump','dumps','sold','bought','accumulate','quantum','privacy'])

def fetch(url,timeout=20):
 return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=timeout).read().decode('utf8','ignore')
def strip(s):
 return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',s or '')).strip()
def parse_home(text):
 items=[]
 pat=re.compile(r'<div class="item"><a href="/feeds/(\d+)"[^>]*><p class="title[^"]*">(.*?)</p><p class="des[^"]*">(.*?)</p></a></div>',re.S)
 for fid,title,des in pat.findall(text):
  title=htmlmod.unescape(strip(title));des=htmlmod.unescape(strip(des))
  assets=sorted(set(ASSET_RE.findall(title+' '+des)))
  low=(title+' '+des).lower()
  relevance=sorted(set(assets)&RELEVANT|{w for w in RELEVANT if w in low})
  items.append({'id':int(fid),'title':title,'summary':des,'assets':assets,'relevance':relevance,'url':f'https://www.lookonchain.com/feeds/{fid}'})
 return items
def enrich(item):
 try:
  text=fetch(item['url'])
  tx=htmlmod.unescape(strip(re.sub('<script.*?</script>',' ',re.sub('<style.*?</style>',' ',text,flags=re.S),flags=re.S)))
  m=re.search(r'(\d+\s+(?:minutes?|hours?|days?)\s+ago)',tx,re.I)
  if m:item['age_text']=m.group(1)
  pm=re.search(r'"datePublished"\s*:\s*"([^"]+)"',text)
  if pm:item['published_at']=pm.group(1)
  item['links']=sorted(set(re.findall(r'https?://[^\s"<>]+',text)))[:10]
  item['addresses']=sorted(set(re.findall(r'0x[a-fA-F0-9]{40}|bc1[a-z0-9]{20,80}',text)))[:10]
 except Exception as e:item['enrich_error']=repr(e)
 return item
def load_seen():
 try:return {json.loads(x)['id'] for x in open(OUT) if x.strip()}
 except Exception:return set()
def cycle():
 seen=load_seen();items=parse_home(fetch(HOME));new=[]
 for it in items:
  if it['id'] in seen:continue
  if it['relevance']:it=enrich(it)
  it['detected_utc']=datetime.now(timezone.utc).isoformat()
  new.append(it)
 if new:
  with open(OUT,'a') as f:
   for it in new:f.write(json.dumps(it)+'\n')
 json.dump({'ts':datetime.now(timezone.utc).isoformat(),'items':len(items),'new':len(new),'ok':True},open(f'{BASE}/lookonchain-health.json','w'))
 print('lookonchain items',len(items),'new',len(new),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('lookonchain err',repr(e),flush=True)
  time.sleep(300)
