"""Forward shadow for R-011: does early drawdown predict funding-probe failure?"""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
BASE='15_OPERATIONS';os.makedirs(BASE,exist_ok=True)
STATE=f'{BASE}/early-drawdown-shadow.json'
OUT=f'{BASE}/early-drawdown-shadow.jsonl'
LOCK=f'{BASE}/early-drawdown-shadow.lock'
LED='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 _lock.write(b'0');_lock.flush();_lock.seek(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except ImportError:pass

def parse(s):
 try:return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
 except:return time.time()

def load():
 try:return json.load(open(STATE))
 except:return {}

def save(x):json.dump(x,open(STATE,'w'),indent=1)

def cycle():
 try:led=json.load(open(LED))
 except:return
 st=load();changed=False
 opens=led.get('positions',[])
 byid={p.get('id') or p.get('position_id'):p for p in opens}
 # initialize/open updates
 for p in opens:
  pid=p.get('id') or p.get('position_id') or p.get('sym')
  sym=p['sym'];entry=p['entry']
  rec=st.setdefault(pid,{'sym':sym,'entry':entry,'opened':p.get('opened_utc') or p.get('opened'), 'marks':{}})
  opened=parse(rec['opened']) if isinstance(rec.get('opened'),str) else float(rec.get('opened') or time.time())
  px=portfolios.px(sym);ret=(px/entry-1)*100 if px else None
  for h in [2,4]:
   if time.time()>=opened+h*3600 and str(h) not in rec['marks'] and ret is not None:
    btc=portfolios.px('BTC')
    rec['marks'][str(h)]={'ts':datetime.now(timezone.utc).isoformat(),'ret_pct':ret,'btc_px':btc,'down1':ret<=-1}
    changed=True
 # close detection: state rows whose position vanished
 closed_ids=set(st)-set(byid)
 closes=[t for t in led.get('trades',[]) if t.get('action','').startswith('close')]
 for pid in list(closed_ids):
  rec=st.pop(pid)
  # use latest close for sym as approximation; ledger positions do not consistently store pid in close rows
  sym=rec['sym'];match=[t for t in closes if t.get('sym')==sym]
  if match:
   rec['final_close']=match[-1]
  rec['closed_detected_utc']=datetime.now(timezone.utc).isoformat()
  open(OUT,'a').write(json.dumps(rec)+'\n');changed=True
 if changed:save(st)

def main():
 while True:
  try:cycle()
  except Exception as e:print('early dd shadow err',repr(e),flush=True)
  time.sleep(60)
if __name__=='__main__':main()
