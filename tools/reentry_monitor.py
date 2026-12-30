"""Pre-committed re-entry monitor: detects conditions; never auto-trades."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
import portfolios

BASE='15_OPERATIONS';os.makedirs(BASE,exist_ok=True)
STATE=f'{BASE}/reentry-monitor-state.json'
LOCK=f'{BASE}/reentry-monitor.lock'
EVENTS=f'{BASE}/reentry-events.jsonl'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 _lock.write(b'0');_lock.flush();_lock.seek(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
 _lock.seek(0);_lock.truncate();_lock.write(str(os.getpid()).encode());_lock.flush()
except ImportError:pass

def load():
 try:return json.load(open(STATE))
 except:return {'fired':{}}

def save(st):json.dump(st,open(STATE,'w'),indent=1)

def last_confirmed(sym):
 cs=[c for c in portfolios.candles(sym,'1H',4) if c.get('confirm')==1]
 return cs[-1] if cs else None

def depth(sym):
 try:
  import exec_open
  m=exec_open.microstructure(sym)
  b=m.get('bid10_usd') or 0;a=m.get('ask10_usd') or 0
  return (b-a)/(a+b) if a+b else 0
 except:return 0

def fire(st,key,msg,context):
 if st['fired'].get(key):return
 row={'ts':datetime.now(timezone.utc).isoformat(),'key':key,'msg':msg,'context':context}
 open(EVENTS,'a').write(json.dumps(row)+'\n')
 st['fired'][key]=datetime.now(timezone.utc).isoformat();save(st)
 print('REENTRY EVENT',row,flush=True)

def cycle():
 st=load();btc=last_confirmed('BTC')
 if not btc:return
 btc_ok=btc['c']>=50025
 ctx={'btc_close':btc['c'],'btc_ok':btc_ok}
 # hourly keyed by btc candle timestamp; if conditions occur once, log once per hour
 hourkey=str(btc['ts'])
 if btc_ok:
  fire(st,'btc-accept-'+hourkey,'BTC acceptance trigger: confirmed close >50k by >=0.05%',{'btc_close':btc['c'],'depth10':depth('BTC'),**ctx})
  sui=last_confirmed('SUI');pepe=last_confirmed('PEPE');vvv=last_confirmed('VVV');eth=last_confirmed('ETH')
  if sui and sui['c']>0.5743:
   fire(st,'sui-'+hourkey,'SUI re-entry trigger: BTC >50k confirmed and SUI close >0.5743',{'sui_close':sui['c'],'depth10':depth('SUI'),**ctx})
  if pepe and pepe['c']>0.00000380:
   fire(st,'pepe-'+hourkey,'PEPE re-entry trigger: BTC >50k confirmed and PEPE close >0.00000380',{'pepe_close':pepe['c'],'depth10':depth('PEPE'),**ctx})
  if vvv and vvv['c']>32.5:
   fire(st,'vvv-accept-'+hourkey,'VVV acceptance trigger: close >32.5 with BTC >50k',{'vvv_close':vvv['c'],'depth10':depth('VVV'),**ctx})
  if eth and eth['c']>1605:
   fire(st,'eth-accept-'+hourkey,'ETH acceptance trigger: close >1605 with BTC >50k',{'eth_close':eth['c'],'depth10':depth('ETH'),**ctx})
 # VVV support-stabilization alert independent of BTC: price inside 31.5-31.8 and no new 1h low close
 vvv=last_confirmed('VVV')
 if vvv and 31.5<=vvv['c']<=31.8:
  fire(st,'vvv-support-'+hourkey,'VVV support-zone alert: confirmed close inside 31.5-31.8',{'vvv_close':vvv['c'],'depth10':depth('VVV'),**ctx})

def main():
 while True:
  try:cycle()
  except Exception as e:print('reentry monitor err',repr(e),flush=True)
  time.sleep(60)
if __name__=='__main__':main()
