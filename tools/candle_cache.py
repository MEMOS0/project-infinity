"""Simple local candle cache for research validations.
Avoids repeated multi-page OKX fetches. Cache files are research data, not execution truth.
"""
import json,os,time
from scan import get
CACHE='03_MARKET_INTELLIGENCE/candle-cache'
os.makedirs(CACHE,exist_ok=True)

def path(sym,bar):return os.path.join(CACHE,f'{sym}-{bar}.json')
def load(sym,bar):
 try:return {int(k):v for k,v in json.load(open(path(sym,bar))).items()}
 except Exception:return {}
def save(sym,bar,data):
 json.dump({str(k):v for k,v in data.items()},open(path(sym,bar),'w'))
def meta_path(sym,bar):return os.path.join(CACHE,f'{sym}-{bar}.meta.json')
def load_meta(sym,bar):
 try:return json.load(open(meta_path(sym,bar)))
 except Exception:return {}
def save_meta(sym,bar):
 json.dump({'fetched_ms':int(time.time()*1000)},open(meta_path(sym,bar),'w'))
def bar_ms(bar):
 try:
  if bar.endswith('H'):return int(bar[:-1])*3600000
  if bar.endswith('m'):return int(bar[:-1])*60000
  if bar.endswith('D'):return int(bar[:-1])*86400000
 except Exception:pass
 return 3600000
def hist(sym,bar='1H',pages=10,limit=300,max_age_sec=900):
 bar=bar.replace('h','H').replace('d','D').replace('w','W') if any(x in bar for x in 'hHdDwW') else bar
 data=load(sym,bar)
 now=int(time.time()*1000)
 if data:
  newest=max(data);bm=bar_ms(bar);incomplete=newest+bm>now
  fetched=load_meta(sym,bar).get('fetched_ms',0)
  # incomplete candles go stale within the normal max_age window; completed candles only need refresh once a newer bar should exist
  if incomplete and now-fetched < max_age_sec*1000:
   return data
  if not incomplete and now-newest < max_age_sec*1000+2*bm:
   return data
 out=[];after=None
 for _ in range(pages):
  url=f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar={bar}&limit={limit}'
  if after:url+='&after='+str(after)
  try:d=get(url).get('data',[])
  except Exception:break
  if not d:break
  out.extend(d);after=min(int(x[0]) for x in d)
 for c in out:
  data[int(c[0])]={'o':float(c[1]),'h':float(c[2]),'l':float(c[3]),'c':float(c[4]),'vol':float(c[5]) if len(c)>5 else 0}
 save(sym,bar,data)
 save_meta(sym,bar)
 return data
