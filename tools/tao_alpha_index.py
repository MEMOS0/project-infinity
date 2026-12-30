"""Pool-weighted subnet-alpha index tracker — needed for P-028 scoring and ecosystem monitoring."""
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-alpha-index.jsonl';LOCK=f'{BASE}/tao-alpha-index.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def fetch():
 req=urllib.request.Request('https://api.taoswap.org/subnets',headers={'User-Agent':'Mozilla/5.0'})
 return json.load(urllib.request.urlopen(req,timeout=20))
def cycle():
 d=fetch()
 subs=d if isinstance(d,list) else d.get('results') or d.get('subnets') or []
 rows=[];wsum=0;wtot=0
 for x in subs:
  try:
   pool=x.get('root_in_pool') or 0
   px=x.get('price')
   if pool and pool>1000 and px:
    rows.append({'netuid':x.get('id'),'price':px,'pool':pool})
    wsum+=px*pool;wtot+=pool
  except:pass
 idx=wsum/wtot if wtot else None
 rec={'ts':datetime.now(timezone.utc).isoformat(),'index_price_weighted':idx,'n':len(rows),
      'constituents':{str(r['netuid']):{'price':r['price'],'pool':r['pool']} for r in rows}}
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('alpha index',idx,'n',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('alpha index err',repr(e),flush=True)
  time.sleep(300)
