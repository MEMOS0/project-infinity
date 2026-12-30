"""Score whether high-signal news was already priced in.
For each relevant news row, measure pre-news asset returns and post-news BTC-adjusted outcomes.
"""
import json,os,sys,time,re
from datetime import datetime,timezone
from email.utils import parsedate_to_datetime
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist as cached_hist
BASE='03_MARKET_INTELLIGENCE/timeseries'
IN=f'{BASE}/news.jsonl';OUT=f'{BASE}/news-priced-in.jsonl'
LOCK_PATH=f'{BASE}/news-priced-in.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
SYMKEYS=[('ZEC',['ZEC','zcash']),('STRK',['STRK','starknet']),('TAO',['TAO','bittensor']),('VVV',['VVV','venice']),('NEAR',['NEAR']),('SUI',['SUI']),('ALGO',['ALGO','algorand']),('PEPE',['PEPE']),('SOL',['SOL','solana']),('ETH',['ETH','ethereum','ether']),('XRP',['XRP','ripple']),('DOGE',['DOGE','dogecoin']),('ADA',['ADA','cardano']),('BCH',['BCH','bitcoin cash']),('DOT',['DOT','polkadot']),('UNI',['UNI','uniswap']),('BTC',['BTC','bitcoin'])]
def parse_pub(s):
 if not s:return None
 try:return int(parsedate_to_datetime(s).timestamp()*1000)
 except Exception:pass
 try:return int(datetime.fromisoformat(str(s).replace('Z','+00:00')).timestamp()*1000)
 except Exception:return None
def asset(row):
 text=(row.get('title','')+' '+row.get('desc','')).lower();best=None;score=0
 for sym,keys in SYMKEYS:
  sc=sum(1 for k in keys if re.search(r'(?<![a-z0-9])'+re.escape(k.lower())+r'(?![a-z0-9])',text))
  if sc>score:best=sym;score=sc
 return best
def ret(cm,a,b):
 a=(a//3600000)*3600000;b=(b//3600000)*3600000
 if a in cm and b in cm:return (cm[b]['c']/cm[a]['c']-1)*100
 return None
def loadout():
 try:return {json.loads(l)['key']:json.loads(l) for l in open(OUT)}
 except Exception:return {}
def cycle():
 rows=[]
 try:rows=[json.loads(l) for l in open(IN)]
 except Exception:return
 out=loadout();btc=cached_hist('BTC','1H',pages=1);now=int(time.time()*1000)
 for row in rows:
  key=row.get('link') or row.get('title')
  if not key or row.get('score',0)<3:continue
  pub=parse_pub(row.get('published')) or parse_pub(row.get('ts'))
  sym=asset(row)
  if not pub or not sym:
   if key in out and not sym: del out[key]
   continue
  rec=out.get(key,{'key':key,'news_ts':row.get('ts'),'published':pub,'sym':sym,'title':row.get('title'),'score':row.get('score'),'hits':row.get('hits')})
  rec['sym']=sym;rec['score']=row.get('score');rec['hits']=row.get('hits')
  cm=cached_hist(sym,'1H',pages=1)
  for lab,h in [('pre1h',1),('pre4h',4),('pre24h',24)]:
   rec[lab]=ret(cm,pub-h*3600000,pub)
   b=ret(btc,pub-h*3600000,pub)
   rec[lab+'_btc_adj']=None if rec[lab] is None or b is None else rec[lab]-b
  for lab,h in [('post1h',1),('post4h',4),('post24h',24)]:
   if now>=pub+h*3600000+120000:
    rec[lab]=ret(cm,pub,pub+h*3600000)
    b=ret(btc,pub,pub+h*3600000)
    rec[lab+'_btc_adj']=None if rec[lab] is None or b is None else rec[lab]-b
  out[key]=rec
 with open(OUT,'w') as f:
  for r in out.values():f.write(json.dumps(r)+'\n')
 json.dump({'ts':datetime.now(timezone.utc).isoformat(),'rows':len(out)},open(f'{BASE}/news-priced-in-heartbeat.json','w'))
 print('priced-in rows',len(out),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('priced-in scorer err',repr(e),flush=True)
  time.sleep(900)
