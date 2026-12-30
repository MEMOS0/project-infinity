"""Forward monitor for FlowPriceLiquidityK regime segments.
Segments pre/K3000/K1000 separately because governance changed K intraday.
"""
import json,os,statistics,sys,time
from datetime import datetime,timezone
SRC='03_MARKET_INTELLIGENCE/timeseries/tao-subnets.jsonl';OUT='03_MARKET_INTELLIGENCE/timeseries/tao-flowk-regime-impact.jsonl';LOCK='03_MARKET_INTELLIGENCE/timeseries/tao-flowk-regime-impact.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
K3000_END=datetime.fromisoformat('2026-12-27T21:56:48+00:00').timestamp()
def ts(row):return datetime.fromisoformat(row['ts']).timestamp()
def trimmed_mean(vals,frac=.1):
 vals=sorted(vals)
 if len(vals)<5:return statistics.mean(vals) if vals else None
 k=int(len(vals)*frac);core=vals[k:len(vals)-k] if len(vals)-2*k>=1 else vals
 return statistics.mean(core)
def bucket_stats(z):
 return {'n':len(z),'mean_ret_pct':statistics.mean(r['ret'] for r in z),'trimmed10_mean_ret_pct':trimmed_mean([r['ret'] for r in z]),'median_ret_pct':statistics.median(r['ret'] for r in z),'positive':sum(r['ret']>0 for r in z),'positive_share':sum(r['ret']>0 for r in z)/len(z),'emission_weighted_ret_pct':sum(r['ret']*r['emission'] for r in z)/(sum(r['emission'] for r in z) or 1e-12),'emission_share':sum(r['emission'] for r in z)}
def analyze_window(base,last,K):
 bm={x['id']:x for x in last['subnets']};out=[]
 for x in base['subnets']:
  y=bm.get(x['id']);tau=x.get('root_in_pool') or 0
  if not y or tau<=0 or not x.get('price') or not y.get('price') or x['id']==0:continue
  fac=tau/(tau+K);ret=(y['price']/x['price']-1)*100;em=x.get('emission_percent') or 0
  out.append({'factor':fac,'ret':ret,'emission':em,'id':x['id'],'name':x['name'],'tau':tau,'volume':x.get('volume_24h_usd') or 0,'depth2':x.get('depth_up_2pct_usd') or 0})
 if not out:return None
 rec={'base_ts':base['ts'],'last_ts':last['ts'],'k':K,'n':len(out)}
 for key,lo,hi in [('penalized_lt50',0,.5),('mid50_80',.5,.8),('deep_gt80',.8,1.01)]:
  z=[r for r in out if lo<=r['factor']<hi]
  if z:rec[key]=bucket_stats(z)
 eligible=[r for r in out if r['emission']>=0.01 and r['volume']>=10000]
 if eligible:
  rec['eligible']=bucket_stats(eligible)
  for key,lo,hi in [('eligible_penalized_lt50',0,.5),('eligible_mid50_80',.5,.8),('eligible_deep_gt80',.8,1.01)]:
   z=[r for r in eligible if lo<=r['factor']<hi]
   if z:rec[key]=bucket_stats(z)
 shallow=sorted([r for r in out if r['factor']<.55],key=lambda z:z['ret'])
 rec['worst_shallow']=[{k:r[k] for k in ['id','name','factor','ret','emission']} for r in shallow[:5]]
 rec['best_shallow']=[{k:r[k] for k in ['id','name','factor','ret','emission']} for r in shallow[-5:]]
 return rec
def cycle():
 rows=[json.loads(l) for l in open(SRC)]
 if len(rows)<2:return
 base=rows[0];last=rows[-1]
 end=max([r for r in rows if ts(r)<=K3000_END],key=ts,default=None)
 start=min([r for r in rows if ts(r)>=K3000_END],key=ts,default=None)
 rec={'ts':datetime.now(timezone.utc).isoformat(),'regime_model_version':'v2-segmented','input_last_ts':last['ts']}
 if end:rec['k3000_window']=analyze_window(base,end,3000.0)
 if start and ts(last)>ts(start):rec['k1000_live']=analyze_window(start,last,1000.0)
 old=open(OUT).read() if os.path.exists(OUT) else ''
 if rec['input_last_ts'] not in old:
  with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
  print('flowk regimes',rec['input_last_ts'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('flowk regime err',repr(e),flush=True)
  time.sleep(300)
