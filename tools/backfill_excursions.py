"""Backfill high-resolution MFE/MAE for closed trades whose exact open time exists in the ledger."""
import json,sys,os
from datetime import datetime,timezone
sys.path.insert(0,'tools')
from validate_funding_stats import hist_candles

LEDGER='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
ARCHIVE='15_OPERATIONS/position-excursion-archive.jsonl'

def ts(x):return datetime.fromisoformat(str(x).replace('Z','+00:00')).timestamp()*1000

def existing_keys():
 out=set()
 if os.path.exists(ARCHIVE):
  for l in open(ARCHIVE):
   try:
    x=json.loads(l);out.add((x.get('sym'),x.get('opened_utc'),x.get('close_utc')))
   except:pass
 return out

def cycle():
 led=json.load(open(LEDGER))
 trades=led.get('trades',[])
 opens=[t for t in trades if t.get('action')=='open']
 keys=existing_keys();new=[]
 for op in opens:
  sym=op['sym'];open_ms=ts(op.get('ts') or op.get('opened_utc'))
  closes=[t for t in trades if t.get('sym')==sym and str(t.get('action','')).startswith('close') and ts(t.get('ts'))>open_ms]
  for cl in closes:
   close_ms=ts(cl.get('ts'))
   key=(sym,op.get('ts') or op.get('opened_utc'),cl.get('ts'))
   if key in keys:continue
   d=hist_candles(sym,bar='1m',pages=5,limit=300)
   path=[{**v,'ts':t} for t,v in sorted(d.items()) if open_ms-60000<=t<=close_ms+60000]
   if not path:continue
   entry=float(op.get('entry') or op.get('px'))
   maxc=max(path,key=lambda c:c['h']);minc=min(path,key=lambda c:c['l'])
   inv=op.get('invalidation');t1=op.get('t1');t2=op.get('t2')
   hit={}
   for name,level,kind in [('inv',inv,'low'),('t1',t1,'high'),('t2',t2,'high')]:
    if level:
     hit[name]=next((c['ts'] for c in path if (c['l']<=level if kind=='low' else c['h']>=level)),None)
   rec={'source':'backfill_1m','position_id':op.get('id'),'sym':sym,'entry':entry,'opened_utc':op.get('ts') or op.get('opened_utc'),'close_utc':cl.get('ts'),'close_action':cl.get('action'),'exit_px':cl.get('px'),'max_px':maxc['h'],'min_px':minc['l'],'max_ts':maxc['ts'],'min_ts':minc['ts'],'mfe_pct':(maxc['h']/entry-1)*100,'mae_pct':(minc['l']/entry-1)*100,'invalidation':inv,'t1':t1,'t2':t2,'first_hit_ts':hit,'exit_reason':cl.get('reason')}
   new.append(rec)
 if new:
  with open(ARCHIVE,'a') as f:
   for r in new:f.write(json.dumps(r)+'\n')
 print('backfilled',len(new))
if __name__=='__main__':cycle()
