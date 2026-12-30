"""Funding-decay monitor: logs when a funding-probe thesis has decayed. Does not auto-close unless the setup explicitly says so."""
import json,time,requests,sys,os
from datetime import datetime,timezone
sys.path.insert(0,'tools')
import portfolios
LEDGER='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
OUT='15_OPERATIONS/funding-decay-events.jsonl'
STATE='15_OPERATIONS/funding-decay-state.json'
LOCK_PATH='15_OPERATIONS/funding-decay.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
RULES={'PEPE':{'threshold_bp_per8h':-1.0,'active_below':-2.0},'SUI':{'threshold_bp_per8h':-0.25,'active_below':-0.25}}

def interval_hours(sym):
 try:
  h=requests.get(f'https://www.okx.com/api/v5/public/funding-rate-history?instId={sym}-USDT-SWAP&limit=2',timeout=8).json().get('data',[])
  if len(h)>=2:return max(1,round((int(h[0]['fundingTime'])-int(h[1]['fundingTime']))/3600000))
 except Exception:pass
 return 8

def funding_per8(sym):
 try:
  f=requests.get(f'https://www.okx.com/api/v5/public/funding-rate?instId={sym}-USDT-SWAP',timeout=8).json()['data'][0]
  raw=float(f['fundingRate'])*1e4
  return raw*8/interval_hours(sym)
 except Exception:return None

def log(row):
 with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
 print(row,flush=True)

def cycle():
 led=json.load(open(LEDGER));st=json.load(open(STATE)) if os.path.exists(STATE) else {}
 for p in led.get('positions',[]):
  if p.get('status')!='open' or p['sym'] not in RULES:continue
  sym=p['sym'];fp=funding_per8(sym)
  if fp is None:continue
  px=portfolios.px(sym);rule=RULES[sym]
  key=f"{p.get('id')}-decay"
  decayed=fp>rule['threshold_bp_per8h'] and px<float(p.get('t1',10**9))
  if decayed and not st.get(key):
   st[key]=True;log({'ts':datetime.now(timezone.utc).isoformat(),'event':'FUNDING_DECAY_REVIEW','sym':sym,'position_id':p.get('id'),'funding_bp_per8h':fp,'px':px,'t1':p.get('t1'),'rule':'manual exit review required; do not silently convert funding probe into generic hold'})
  if not decayed:st[key]=False
 json.dump(st,open(STATE,'w'),indent=1)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('funding decay err',repr(e),flush=True)
  time.sleep(300)
