"""Alert when logged severe-crash shadow events enter the R-016 delayed-entry window. No trading."""
import json,time,os,sys
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';IN=f'{BASE}/severe-crash-shadow.jsonl';OUT=f'{BASE}/r016-probe-alerts.jsonl';LOCK_PATH=f'{BASE}/r016-alerter.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def cycle():
 try:rows=[json.loads(l) for l in open(IN)]
 except:return
 try:old={json.loads(l)['key'] for l in open(OUT)}
 except:old=set()
 new=[];nowms=time.time()*1000
 for r in rows:
  if not r.get('r016_candidate'):continue
  event_close=(r.get('event_ts') or 0)+3600000
  age=(nowms-event_close)/3600000
  key=f"{r.get('sym')}:{r.get('event_ts')}"
  if 2<=age<=4.5 and key not in old:
   rec={'ts':datetime.now(timezone.utc).isoformat(),'key':key,'sym':r.get('sym'),'event_ts':r.get('event_ts'),'age_h':age,'close':r.get('close'),'prior24_pct':r.get('prior24_pct'),'btc28_pct':r.get('btc28_pct'),'status':'entry-window-open'}
   new.append(rec)
 if new:
  with open(OUT,'a') as f:
   for r in new:f.write(json.dumps(r)+'\n')
  print('R016 alerts',len(new),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('r016 alerter err',repr(e),flush=True)
  time.sleep(300)
