"""Forward monitor for post-v603 K=3000 depth-ramp subnet rotation."""
import json,os,statistics,sys,time
from datetime import datetime,timezone
SRC='03_MARKET_INTELLIGENCE/timeseries/tao-subnets.jsonl';OUT='03_MARKET_INTELLIGENCE/timeseries/tao-k3000-impact.jsonl';LOCK='03_MARKET_INTELLIGENCE/timeseries/tao-k3000-impact.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
K=3000.0

def trimmed_mean(vals,frac=.1):
 vals=sorted(vals)
 if len(vals)<5:return statistics.mean(vals) if vals else None
 k=int(len(vals)*frac);core=vals[k:len(vals)-k] if len(vals)-2*k>=1 else vals
 return statistics.mean(core)

def bucket_stats(z):
 return {'n':len(z),'mean_ret_pct':statistics.mean(r['ret'] for r in z),'trimmed10_mean_ret_pct':trimmed_mean([r['ret'] for r in z]),'median_ret_pct':statistics.median(r['ret'] for r in z),'positive':sum(r['ret']>0 for r in z),'positive_share':sum(r['ret']>0 for r in z)/len(z),'emission_weighted_ret_pct':sum(r['ret']*r['emission'] for r in z)/(sum(r['emission'] for r in z) or 1e-12),'emission_share':sum(r['emission'] for r in z)}

def analyze():
 rows=[json.loads(l) for l in open(SRC)]
 if len(rows)<2:return None
 base,last=rows[0],rows[-1]
 bm={x['id']:x for x in last['subnets']};out=[]
 for x in base['subnets']:
  y=bm.get(x['id']);tau=x.get('root_in_pool') or 0
  if not y or tau<=0 or not x.get('price') or not y.get('price') or x['id']==0:continue
  fac=tau/(tau+K);ret=(y['price']/x['price']-1)*100;em=x.get('emission_percent') or 0
  out.append({'factor':fac,'ret':ret,'emission':em,'id':x['id'],'name':x['name'],'tau':tau,'volume':x.get('volume_24h_usd') or 0,'depth2':x.get('depth_up_2pct_usd') or 0})
 if not out:return None
 rec={'ts':datetime.now(timezone.utc).isoformat(),'base_ts':base['ts'],'last_ts':last['ts'],'n':len(out)}
 for key,lo,hi in [('penalized_lt50',0,.5),('mid50_80',.5,.8),('deep_gt80',.8,1.01)]:
  z=[r for r in out if lo<=r['factor']<hi]
  if z:
   rec[key]=bucket_stats(z)
 shallow=sorted([r for r in out if r['factor']<.55],key=lambda z:z['ret'])
 rec['worst_shallow']=[{k:r[k] for k in ['id','name','factor','ret','emission']} for r in shallow[:5]]
 rec['best_shallow']=[{k:r[k] for k in ['id','name','factor','ret','emission']} for r in shallow[-5:]]
 eligible=[r for r in out if r['emission']>=0.01 and r['volume']>=10000]
 if eligible:
  rec['eligible']=bucket_stats(eligible)
  for key,lo,hi in [('penalized_lt50',0,.5),('mid50_80',.5,.8),('deep_gt80',.8,1.01)]:
   z=[r for r in eligible if lo<=r['factor']<hi]
   if z:rec['eligible_'+key]=bucket_stats(z)
 return rec

def cycle():
 rec=analyze()
 if rec:
  old=open(OUT).read() if os.path.exists(OUT) else ''
  if rec['last_ts'] not in old:
   with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
   print('k3000 impact',rec['last_ts'],rec.get('penalized_lt50',{}).get('mean_ret_pct'),rec.get('deep_gt80',{}).get('mean_ret_pct'),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('k3000 impact err',repr(e),flush=True)
  time.sleep(300)
