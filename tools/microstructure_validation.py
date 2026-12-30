"""Periodic overlapping vs crude non-overlap microstructure validation."""
import json,sys,time,statistics,os
from datetime import datetime,timezone
from scipy.stats import pearsonr
BASE='03_MARKET_INTELLIGENCE/timeseries'
IN=f'{BASE}/feature-short-labels.jsonl'
OUT=f'{BASE}/microstructure-validation.json'
LOCK_PATH=f'{BASE}/microstructure-validation.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

def load():
 try:rows=[json.loads(l) for l in open(IN)]
 except:return []
 D={}
 for r in rows:D[(r['feature_ts'],r['sym'])]=r
 return list(D.values())
def corr(rows,horizon,var):
 bk='btc_ret_1h' if horizon=='fwd_1h' else 'btc_ret_4h';xs=[];ys=[]
 for r in rows:
  x=r['features'].get(var);y=r.get(horizon);b=r.get('btc',{}).get(bk)
  if x is not None and y is not None and b is not None:xs.append(x);ys.append((y-b)*100)
 if len(xs)<5:return {'n':len(xs)}
 c,p=pearsonr(xs,ys)
 return {'n':len(xs),'corr':round(c,4),'p':round(p,5),'mean_excess_pp':round(statistics.mean(ys),4)}
def nonoverlap(rows):
 sel=[]
 for sym in sorted(set(r['sym'] for r in rows)):
  arr=sorted([r for r in rows if r['sym']==sym],key=lambda x:x['feature_ts'])
  last=-10**18
  for r in arr:
   if r['feature_ts']-last>=4*3600:sel.append(r);last=r['feature_ts']
 return sel
def cycle():
 rows=load();no=nonoverlap(rows);res={'ts':datetime.now(timezone.utc).isoformat(),'overlap_n':len(rows),'nonoverlap_n':len(no),'overlap':{},'nonoverlap':{}}
 for label,rr in [('overlap',rows),('nonoverlap',no)]:
  for h in ['fwd_1h','fwd_4h']:
   for v in ['funding_bp_per8h','buy_share_100','depth50_multivenue_mean','depth10_multivenue_mean','rel_btc_1h']:
    res[label][h+'_'+v]=corr(rr,h,v)
 json.dump(res,open(OUT,'w'),indent=1)
 print('microstructure validation written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('microstructure validation err',repr(e),flush=True)
  time.sleep(900)
