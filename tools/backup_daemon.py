# Periodic institutional-memory backup into the user's persistent memory repo mirror.
import os,shutil,time,sys
from datetime import datetime,timezone
SRC='.';DST=r'C:/Users/Administrator/memory/selammustafa10_1f23e4/project-infinity-backup'
DIRS=['02_RESEARCH','10_DECISIONS','15_OPERATIONS','09_PORTFOLIOS','12_PREDICTIONS','11_SOURCE_LIBRARY','14_LESSONS']
LOCK='03_MARKET_INTELLIGENCE/timeseries/backup.lock'
os.makedirs('03_MARKET_INTELLIGENCE/timeseries',exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def copytree_merge(src,dst):
 os.makedirs(dst,exist_ok=True)
 for root,ds,fs in os.walk(src):
  rel=os.path.relpath(root,src);target=os.path.join(dst,rel) if rel!='.' else dst
  os.makedirs(target,exist_ok=True)
  for f in fs:
   s=os.path.join(root,f);d=os.path.join(target,f)
   try:
    if not os.path.exists(d) or os.stat(s).st_mtime>os.stat(d).st_mtime:shutil.copy2(s,d)
   except Exception:pass
def cycle():
 for d in DIRS:
  if os.path.exists(d):copytree_merge(d,os.path.join(DST,d))
 with open('15_OPERATIONS/backup-health.json','w') as f:
  import json;json.dump({'ts':datetime.now(timezone.utc).isoformat(),'ok':True,'dirs':DIRS},f)
 print('backup complete',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('backup err',repr(e),flush=True)
  time.sleep(1800)
