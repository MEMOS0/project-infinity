"""Forward validation for Lookonchain smart-money publications.
Measures whether asset-mentioned feed items move after publication versus BTC. This tests media amplification/price-in, not underlying transaction causality.
"""
import json,os,sys,time,re
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist as cached_hist
BASE='03_MARKET_INTELLIGENCE/timeseries';IN=f'{BASE}/lookonchain-feeds.jsonl';OUT=f'{BASE}/lookonchain-outcomes.jsonl';LOCK=f'{BASE}/lookonchain-outcomes.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
NAMES={'BTC':['bitcoin'],'ETH':['ethereum','ether'],'SOL':['solana'],'TAO':['bittensor'],'ZEC':['zcash'],'NEAR':['near'],'SUI':['sui'],'ALGO':['algorand'],'XRP':['ripple'],'DOGE':['dogecoin'],'ADA':['cardano'],'UNI':['uniswap'],'HYPE':['hyperliquid'],'VVV':['venice'],'ENA':['ethena'],'XTZ':['tezos']}
SYMS=list(NAMES)
def parse_pub(s):
 if not s:return None
 try:return int(datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()*1000)
 except Exception:return None
def asset_scores(row):
 text=(row.get('title','')+' '+row.get('summary','')).lower();out={}
 for sym in SYMS:
  sc=len(re.findall(r'\$'+sym.lower()+r'\b',text))+len(re.findall(r'(?<![a-z0-9])'+sym.lower()+r'(?![a-z0-9])',text))
  sc+=sum(len(re.findall(r'(?<![a-z0-9])'+re.escape(n)+r'(?![a-z0-9])',text)) for n in NAMES[sym])
  if sc:out[sym]=sc
 return out
def asset(row):
 sc=asset_scores(row)
 return max(sc,key=sc.get) if sc else None
def nearest(cm,t):
 ks=[k for k in cm if k<=t]
 return max(ks) if ks else None
def ret(cm,a,b):
 ka=nearest(cm,a);kb=nearest(cm,b)
 if ka and kb:return (cm[kb]['c']/cm[ka]['c']-1)*100
 return None
def loadout():
 try:return {json.loads(l)['key']:json.loads(l) for l in open(OUT) if l.strip()}
 except Exception:return {}
def cycle():
 try:rows=[json.loads(l) for l in open(IN) if l.strip()]
 except Exception:return
 out=loadout();now=int(time.time()*1000);btc=cached_hist('BTC','1H',pages=2)
 dets=[parse_pub(r.get('detected_utc')) for r in rows if parse_pub(r.get('detected_utc'))]
 mindet=min(dets) if dets else None
 for row in rows:
  pub=parse_pub(row.get('published_at'))
  if not pub:continue
  for sym in asset_scores(row):
   key=str(row['id'])+':'+sym
   rec=out.get(key,{'key':key,'id':row['id'],'published_at':row.get('published_at'),'published_ms':pub,'sym':sym,'title':row.get('title'),'summary':row.get('summary'),'url':row.get('url')})
   rec['sym']=sym
   rec['detected_utc']=row.get('detected_utc')
   try:
    det=parse_pub(row.get('detected_utc'))
    rec['detection_delay_h']=(det-pub)/3600000 if det and pub else None
   except Exception:det=None;rec['detection_delay_h']=None
   rec['initial_backfill']=bool(det and mindet and det-mindet<600000 and (rec.get('detection_delay_h') or 0)>1)
   cm=cached_hist(sym,'1H',pages=2)
   for lab,h in [('pre1h',1),('pre4h',4),('pre24h',24)]:
    ar=ret(cm,pub-h*3600000,pub);br=ret(btc,pub-h*3600000,pub)
    rec[lab]=ar;rec[lab+'_btc_adj']=None if ar is None or br is None or sym=='BTC' else ar-br
   for lab,h in [('post1h',1),('post4h',4),('post24h',24),('post72h',72)]:
    if now>=pub+h*3600000+120000:
     ar=ret(cm,pub,pub+h*3600000);br=ret(btc,pub,pub+h*3600000)
     rec[lab]=ar;rec[lab+'_btc_adj']=None if ar is None or br is None or sym=='BTC' else ar-br
   if det:
    for lab,h in [('postdetect1h',1),('postdetect4h',4),('postdetect24h',24)]:
     if now>=det+h*3600000+120000:
      ar=ret(cm,det,det+h*3600000);br=ret(btc,det,det+h*3600000)
      rec[lab]=ar;rec[lab+'_btc_adj']=None if ar is None or br is None or sym=='BTC' else ar-br
   out[key]=rec
 with open(OUT,'w') as f:
  for r in out.values():f.write(json.dumps(r)+'\n')
 print('lookonchain outcomes',len(out),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('lookonchain outcome err',repr(e),flush=True)
  time.sleep(1800)
