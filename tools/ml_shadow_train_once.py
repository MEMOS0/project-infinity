"""ML-001 shadow baseline: ridge regression for cross-sectional 4h BTC-adjusted asset selection.
Strict time ordering + 4h embargo; no execution, no inverse use.
"""
import json,math,statistics,os
import numpy as np
P='03_MARKET_INTELLIGENCE/timeseries/feature-short-labels.jsonl';OUT='02_RESEARCH/ml001-shadow-validation.json'

def finite(x):
 try:return math.isfinite(float(x))
 except:return False

def load():
 rows=[]
 for l in open(P):
  try:r=json.loads(l)
  except:continue
  if r.get('fwd_4h') is None or not r.get('btc_fwd') or r['btc_fwd'].get('fwd_4h') is None:continue
  rows.append(r)
 return rows

def build(rows):
 keys=sorted(set(k for r in rows for k in r.get('features',{}).keys()))
 # retain keys numeric in almost all rows
 good=[]
 for k in keys:
  vals=[r['features'].get(k) for r in rows]
  if sum(finite(v) for v in vals)/len(vals)>.95:good.append(k)
 data=[]
 for r in rows:
  x=[]
  ok=True
  for k in good:
   v=r['features'].get(k)
   if not finite(v):ok=False;break
   x.append(float(v))
  if not ok or not finite(r['fwd_4h']) or not finite(r['btc']['btc_ret_4h']):continue
  data.append({'ts':r['feature_ts'],'sym':r['sym'],'x':x,'y':(r['fwd_4h']-r['btc_fwd']['fwd_4h'])*100,'fwd':r['fwd_4h']*100,'feat':dict(zip(good,x))})
 return data,good

def evaluate(data,keys):
 # cross-sectionally demean target within timestamp: asset-selection target
 by={}
 for r in data:by.setdefault(r['ts'],[]).append(r)
 for ts,z in by.items():
  m=statistics.mean(r['y'] for r in z)
  for r in z:r['yc']=r['y']-m
 tss=sorted(by)
 # last25% timestamps test, with 6h purge before test start
 test_start=tss[int(len(tss)*.75)]
 train_ts=[t for t in tss if t < test_start-6*3600]  # 4h labels can close up to ~5h after feature time; use 6h purge
 test_ts=[t for t in tss if t>=test_start]
 tr=[r for t in train_ts for r in by[t]];te=[r for t in test_ts for r in by[t]]
 if len(tr)<100 or len(te)<20:return {'error':'insufficient rows','train_rows':len(tr),'test_rows':len(te),'train_groups':len(train_ts),'test_groups':len(test_ts)}
 X=np.array([r['x'] for r in tr],dtype=float);y=np.array([r['yc'] for r in tr],dtype=float)
 mu=X.mean(0);sd=X.std(0);sd[sd==0]=1
 Xs=(X-mu)/sd
 Xb=np.c_[np.ones(len(Xs)),Xs]
 lam=10.0
 w=np.linalg.solve(Xb.T@Xb+lam*np.eye(Xb.shape[1]),Xb.T@y)
 def pred(rows):
  X=np.array([r['x'] for r in rows],dtype=float);Xs=(X-mu)/sd;return np.c_[np.ones(len(Xs)),Xs]@w
 te_pred=pred(te)
 for r,p in zip(te,te_pred):r['pred']=float(p)
 # row metrics
 cors=[];spreads=[];details=[]
 for t in test_ts:
  z=[r for r in te if r['ts']==t]
  if len(z)<5:continue
  yv=np.array([r['yc'] for r in z]);pv=np.array([r['pred'] for r in z])
  if np.std(pv)>1e-12 and np.std(yv)>1e-12:c=float(np.corrcoef(pv,yv)[0,1]);cors.append(c)
  else:c=None
  order=sorted(z,key=lambda r:r['pred']);ls=statistics.mean(r['yc'] for r in order[-2:])-statistics.mean(r['yc'] for r in order[:2]);spreads.append(ls)
  details.append({'ts':t,'corr':None if c is None else round(c,3),'top2_bottom2_pp':round(ls,3),'top':[r['sym'] for r in order[-2:]],'bottom':[r['sym'] for r in order[:2]]})
 return {'model':'ML-001-ridge-crosssectional-4h','train_rows':len(tr),'test_rows':len(te),'train_groups':len(train_ts),'test_groups':len(test_ts),'test_span_h':round((max(test_ts)-min(test_ts))/3600,2),'feature_n':len(keys),'mean_row_corr':round(statistics.mean(cors),3) if cors else None,'median_row_corr':round(statistics.median(cors),3) if cors else None,'positive_corr_rows':sum(c>0 for c in cors),'mean_top2_bottom2_pp':round(statistics.mean(spreads),3),'positive_spread_rows':sum(s>0 for s in spreads),'details':details,'intercept':float(w[0]),'top_abs_coeffs':sorted([(keys[i],round(float(w[i+1]),4)) for i in range(len(keys))],key=lambda z:abs(z[1]),reverse=True)[:10]}

def main():
 rows=load();data,keys=build(rows);res=evaluate(data,keys);res['input_rows']=len(rows);res['usable_rows']=len(data)
 json.dump(res,open(OUT,'w'),indent=2);print(json.dumps({k:v for k,v in res.items() if k!='details'},indent=2))
if __name__=='__main__':main()
