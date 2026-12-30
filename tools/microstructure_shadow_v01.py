"""Shadow-only microstructure score v0.1 — pre-registered after first exploratory labels.
Not executable. Tests whether negative funding + aggressive buying + depth interaction predicts forward excess returns.
"""
import json, os, sys, time
from datetime import datetime, timezone
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/microstructure-shadow-v02.jsonl'
LOCK_PATH=f'{BASE}/microstructure-shadow-v01.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

def clamp(x,lo=-2,hi=2):return max(lo,min(hi,x))

def cycle():
 lines=open(f'{BASE}/features.jsonl').read().strip().splitlines()
 if not lines:return
 feat=json.loads(lines[-1]);rows={}
 for sym,x in feat.items():
  if not isinstance(x,dict) or not x.get('px'):continue
  funding=x.get('funding_bp_per8h') or 0
  buy=x.get('buy_share_100') or 0.5
  depth=x.get('depth10_significant_mean') or 0
  spread=x.get('spread_multivenue_median_bp') or 0
  funding_score=clamp(-funding/1.0)  # negative funding positive
  buy_score=clamp((buy-0.5)*6)
  depth_score=clamp(depth)*0.5
  liquidity_penalty=clamp(spread/10)
  score=0.45*funding_score+0.35*buy_score+0.20*depth_score-0.15*liquidity_penalty
  rows[sym]={'score_ms01':round(score,4),'funding_score':round(funding_score,3),'buy_score':round(buy_score,3),'depth_score':round(depth_score,3),'funding_bp_per8h':funding,'buy_share_100':buy,'depth10_significant_mean':depth,'px':x.get('px')}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'feature_ts':feat.get('ts'),'model':'microstructure-shadow-v0.2-normalized-funding-preregistered','scores':rows}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('microstructure shadow written',flush=True)

if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('microstructure shadow err',repr(e),flush=True)
  time.sleep(900)
