"""ML-001 forward shadow scorer.
Ridge baseline trained only on matured labeled rows, then scores the latest feature row.
No execution; purpose is genuine out-of-sample accumulation.
"""
import json,math,os,sys,time
from datetime import datetime,timezone
import numpy as np
BASE='03_MARKET_INTELLIGENCE/timeseries';LABELS=f'{BASE}/feature-short-labels.jsonl';FEATURES=f'{BASE}/features.jsonl';OUT=f'{BASE}/ml001-shadow-scores.jsonl';LOCK=f'{BASE}/ml001-shadow.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def finite(x):
 try:return math.isfinite(float(x))
 except:return False

def load_rows():
 rows=[]
 for l in open(LABELS):
  try:r=json.loads(l)
  except:continue
  if r.get('fwd_4h') is None or not r.get('btc_fwd') or r['btc_fwd'].get('fwd_4h') is None:continue
  rows.append(r)
 return rows

def train(rows):
 # use only labels matured before latest possible feature time; cross-sectionally demean target per timestamp
 data=[]
 keys=sorted(set(k for r in rows for k in r.get('features',{}).keys())) if rows else []
 good=[]
 for k in keys:
  vals=[r['features'].get(k) for r in rows]
  if vals and sum(finite(v) for v in vals)/len(vals)>.95:good.append(k)
 by={}
 for r in rows:
  if not all(finite(r['features'].get(k)) for k in good):continue
  x=[float(r['features'][k]) for k in good];y=(r['fwd_4h']-r['btc_fwd']['fwd_4h'])*100
  by.setdefault(r['feature_ts'],[]).append((r,x,y))
 if len(by)<30:return None,good,'insufficient_groups'
 for ts,z in by.items():
  m=sum(q[2] for q in z)/len(z)
  for r,x,y in z:data.append((x,y-m))
 X=np.array([x for x,y in data],float);y=np.array([y for x,y in data],float)
 mu=X.mean(0);sd=X.std(0);sd[sd==0]=1
 Xs=(X-mu)/sd;Xb=np.c_[np.ones(len(Xs)),Xs]
 w=np.linalg.solve(Xb.T@Xb+10*np.eye(Xb.shape[1]),Xb.T@y)
 return {'w':w.tolist(),'mu':mu.tolist(),'sd':sd.tolist(),'train_rows':len(data),'train_groups':len(by),'trained_through':max(by)},good,None

def score():
 rows=load_rows()
 if not rows:return
 model,keys,err=train(rows)
 flines=open(FEATURES).read().strip().splitlines();fr=json.loads(flines[-1])
 try:
  prior=[json.loads(l) for l in open(OUT) if l.strip()]
  if prior and prior[-1].get('feature_ts')==fr.get('ts') and prior[-1].get('status')=='scored':return
 except Exception:pass
 if not model:
  rec={'ts':datetime.now(timezone.utc).isoformat(),'model':'ML-001-ridge-crosssectional-4h','status':'not-trained','reason':err,'feature_ts':fr.get('ts')}
  with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n');print('ml001 not trained',err,flush=True);return
 w=np.array(model['w']);mu=np.array(model['mu']);sd=np.array(model['sd'])
 train_syms=set(r.get('sym') for r in rows)
 scores={}
 for sym,feat in fr.items():
  if not isinstance(feat,dict) or sym in ['BTC'] or sym not in train_syms:continue
  if not all(finite(feat.get(k)) for k in keys):continue
  x=np.array([float(feat[k]) for k in keys]);xs=(x-mu)/sd;pred=float(np.r_[1,xs]@w)
  scores[sym]={'pred_xs_rel_pp':pred}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'model':'ML-001-ridge-crosssectional-4h','status':'scored','feature_ts':fr.get('ts'),'train_rows':model['train_rows'],'train_groups':model['train_groups'],'trained_through':model['trained_through'],'feature_keys':keys,'scores':scores}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('ml001 scored',len(scores),flush=True)
if __name__=='__main__':
 while True:
  try:score()
  except Exception as e:print('ml001 err',repr(e),flush=True)
  time.sleep(900)
