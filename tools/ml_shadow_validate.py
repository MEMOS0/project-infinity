"""Validate ML-001 forward shadow scores after 4h using stored feature prices and OKX minute candles."""
import json,sys,time,statistics,math,os
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
BASE='03_MARKET_INTELLIGENCE/timeseries';SCORES=f'{BASE}/ml001-shadow-scores.jsonl';FEAT=f'{BASE}/features.jsonl';OUT=f'{BASE}/ml001-validation.jsonl';LOCK=f'{BASE}/ml001-validation.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def price_map_at(feature_ts):
 best=None
 for l in open(FEATURE):
  try:r=json.loads(l)
  except:continue
  if best is None or abs(r.get('ts',0)-feature_ts)<abs(best.get('ts',0)-feature_ts):best=r
 if not best or abs(best.get('ts',0)-feature_ts)>600:return {}
 return {s:x.get('px') for s,x in best.items() if isinstance(x,dict) and x.get('px')}

def future_prices(syms,need_ms):
 out={}
 for s in list(syms)+['BTC']:
  try:
   cs=candles(s,'1m',300)
   exact=min(cs,key=lambda c:abs(c['ts']-need_ms)) if cs else None
   if exact and abs(exact['ts']-need_ms)<=120000:out[s]=exact['c']
  except:pass
 return out

def cycle():
 done=set()
 if os.path.exists(OUT):
  for l in open(OUT):
   try:done.add(json.loads(l)['feature_ts'])
   except:pass
 # consistent labels keyed by feature timestamp/symbol; these are the same labels ML trains on
 labels={}
 lf=f'{BASE}/feature-short-labels.jsonl'
 if os.path.exists(lf):
  for l in open(lf):
   try:
    x=json.loads(l);labels[(x.get('feature_ts'),x.get('sym'))]=x
   except:pass
 rows=[]
 if os.path.exists(SCORES):
  for l in open(SCORES):
   try:
    r=json.loads(l)
    # rows before 21:55 UTC used the incorrect trailing-BTC target; exclude them from validation
    if r.get('status')=='scored' and r.get('ts','')>='2026-12-27T21:55' and time.time()-r.get('feature_ts',0)>=4*3600 and r.get('feature_ts') not in done:rows.append(r)
   except:pass
 for r in rows:
  ft=r['feature_ts'];vals=[]
  for sym,sc in r['scores'].items():
   lab=labels.get((ft,sym))
   if not lab or lab.get('label_version')!='aligned-5m-v2':continue
   if not lab.get('btc_fwd') or lab['btc_fwd'].get('fwd_4h') is None:continue
   vals.append((sym,sc['pred_xs_rel_pp'],(lab['fwd_4h']-lab['btc_fwd']['fwd_4h'])*100))
  if len(vals)<6:continue
  mean=statistics.mean(v[2] for v in vals);vals=[(s,p,y-mean) for s,p,y in vals]
  sp=sorted(vals,key=lambda x:x[1]);ls=statistics.mean(x[2] for x in sp[-2:])-statistics.mean(x[2] for x in sp[:2])
  xs=[x[1] for x in vals];ys=[x[2] for x in vals]
  try:corr=statistics.correlation(xs,ys)
  except:corr=None
  rec={'ts':datetime.now(timezone.utc).isoformat(),'feature_ts':ft,'n':len(vals),'corr':corr,'top2_bottom2_pp':ls,'top':[x[0] for x in sp[-2:]],'bottom':[x[0] for x in sp[:2]],'mean_btcadj_pp':mean,'target':'aligned-5m-v2-btcadj-xs-demeaned-4h','overlap_note':'validation rows at 15min cadence overlap ~93.75% in 4h windows; effective independent rows = total/16; do not treat row counts as sample sizes'}
  with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
  print('ml001 validated',ft,round(ls,2),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('ml001 validation err',repr(e),flush=True)
  time.sleep(900)
