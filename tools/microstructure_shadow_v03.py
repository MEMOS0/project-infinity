"""Shadow-only microstructure score v0.3 — within-asset abnormal funding + liquidity penalty.
Not executable. Designed after chronic-negative-funding assets polluted v0.2 high scores.
"""
import json,os,sys,time,statistics
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/microstructure-shadow-v03.jsonl';LOCK_PATH=f'{BASE}/microstructure-shadow-v03.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def clamp(x,lo=-2,hi=2):return max(lo,min(hi,x))
def funding_zmap():
 try:rows=[json.loads(l) for l in open(f'{BASE}/derivatives.jsonl')]
 except:return {}
 out={}
 syms=set()
 for r in rows[-300:]:
  for s,d in r.items():
   if isinstance(d,dict):syms.add(s)
 for s in syms:
  vals=[];cur=None
  for r in rows[-300:]:
   d=r.get(s)
   if isinstance(d,dict) and d.get('funding_bp_per8h') is not None:vals.append(d['funding_bp_per8h']);cur=d['funding_bp_per8h']
  if len(vals)>=10 and cur is not None:
   sd=statistics.pstdev(vals) or 1e-9;out[s]={'z':(cur-statistics.mean(vals))/sd,'cur':cur,'mean':statistics.mean(vals)}
 return out
def cycle():
 lines=open(f'{BASE}/features.jsonl').read().strip().splitlines()
 if not lines:return
 feat=json.loads(lines[-1]);zm=funding_zmap();rows={}
 for sym,x in feat.items():
  if not isinstance(x,dict) or not x.get('px'):continue
  funding=x.get('funding_bp_per8h') or 0;fz=zm.get(sym,{}).get('z',0)
  buy=x.get('buy_share_100') or 0.5;depth=x.get('depth10_significant_mean') or 0
  spread=x.get('spread_multivenue_median_bp') or 0;depthusd=x.get('depth10_total_usd') or 0
  funding_score=clamp(-fz/1.5)  # abnormal negative funding positive, chronic negative not enough
  buy_score=clamp((buy-0.5)*6)
  depth_score=clamp(depth)*0.5
  liquidity_penalty=clamp(spread/10)+(1.0 if depthusd<5000 else 0)
  score=0.40*funding_score+0.35*buy_score+0.20*depth_score-0.30*liquidity_penalty
  rows[sym]={'score_ms03':round(score,4),'funding_score':round(funding_score,3),'funding_z':round(fz,3),'buy_score':round(buy_score,3),'depth_score':round(depth_score,3),'liquidity_penalty':round(liquidity_penalty,3),'funding_bp_per8h':funding,'buy_share_100':buy,'depth10_significant_mean':depth,'depth10_total_usd':depthusd,'px':x.get('px')}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'feature_ts':feat.get('ts'),'model':'microstructure-shadow-v0.3-abnormal-funding-liquidity','scores':rows}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('microstructure v03 written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('microstructure v03 err',repr(e),flush=True)
  time.sleep(900)
