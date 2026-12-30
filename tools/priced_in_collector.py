"""Collect priced-in labels over time for catalyst assets."""
import json,sys,time,os
from datetime import datetime,timezone
sys.path.insert(0,'tools')
from priced_in_check import check
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/priced-in-labels.jsonl'
LOCK_PATH=f'{BASE}/priced-in.lock'
SYMS=['ETH','STRK','SUI','VVV','TAO','ZEC','ALGO','PEPE']
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

def cycle():
 rec={'ts':datetime.now(timezone.utc).isoformat(),'assets':{}}
 for s in SYMS:
  try:rec['assets'][s]=check(s)
  except Exception as e:rec['assets'][s]={'error':repr(e)}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('priced-in labels written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('priced-in collector err',repr(e),flush=True)
  time.sleep(1800)
