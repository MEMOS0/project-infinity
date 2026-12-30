"""Periodic intuition-shadow forward validation.
Measures BTC-adjusted forward correlations by model/version. Telemetry only; no inversion or execution.
"""
import json,os,sys,time,math,statistics
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
from scipy.stats import pearsonr
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/intuition-validation.json'
LOCK_PATH=f'{BASE}/intuition-validation.lock'
SYMS=['BTC','ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI','ALGO','STRK','VVV']
FILES=[('intuition-shadow-v02.jsonl','v02'),('intuition-shadow-v03.jsonl','v03'),('intuition-shadow-v04.jsonl','v04'),('intuition-shadow-v05.jsonl','v05'),('intuition-shadow-v06.jsonl','v06')]
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def getscore(sc):
 for k,v in sc.items():
  if k.startswith('score'):
   try:return float(v)
   except:return None
 return None

def load_cs():
 return {s:{c['ts']//1000:c for c in candles(s,'1H',90) if c.get('confirm',1)==1} for s in SYMS}
def close_at(m,ts):
 if ts in m:return m[ts]['c']
 z=[t for t in m if abs(t-ts)<=1800]
 return m[min(z,key=lambda x:abs(x-ts))]['c'] if z else None

def cycle():
 cs=load_cs();res={'ts':datetime.now(timezone.utc).isoformat(),'models':{}}
 for fn,model in FILES:
  try:rows=[json.loads(l) for l in open(f'{BASE}/{fn}') if l.strip()]
  except:rows=[]
  res['models'][model]={'rows':len(rows)}
  for h in [1,4]:
   xs=[];ys=[]
   for r in rows:
    ft=r.get('feature_ts')
    if not ft:continue
    for sym,sc in (r.get('scores') or {}).items():
     score=getscore(sc)
     if sym not in cs or score is None or not math.isfinite(score):continue
     start=close_at(cs[sym],ft);end=close_at(cs[sym],ft+h*3600);bs=close_at(cs['BTC'],ft);be=close_at(cs['BTC'],ft+h*3600)
     if start and end and bs and be:
      xs.append(score);ys.append((end/start-1)*100-(be/bs-1)*100)
   if len(xs)>=5:
    c,p=pearsonr(xs,ys)
    res['models'][model][f'fwd{h}h']={'n':len(xs),'corr_btcadj':round(float(c),4),'p':round(float(p),5),'mean_excess_pp':round(statistics.mean(ys),4)}
   else:res['models'][model][f'fwd{h}h']={'n':len(xs)}
 json.dump(res,open(OUT,'w'),indent=1)
 print('intuition validation written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('intuition validation err',repr(e),flush=True)
  time.sleep(900)
