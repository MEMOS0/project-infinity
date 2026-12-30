"""Track the opportunity cost/protection of PT1 being flat.
Flat is an active position decision; score BTC and liquid-alt basket forward outcomes.
"""
import json,os,sys,time,statistics
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/cash-posture-shadow.jsonl';LOCK_PATH=f'{BASE}/cash-posture.lock'
SYMS=['BTC','ETH','SOL','TAO','ZEC','SUI','NEAR','PEPE','UNI','ALGO','VVV','XRP','DOGE','ADA']
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def load():
 try:return [json.loads(l) for l in open(OUT)]
 except:return []
def cycle():
 rows=load();now=int(time.time());hour=now//3600
 if not rows or rows[-1].get('hour')!=hour:
  px={}
  for s in SYMS:
   try:px[s]=portfolios.px(s)
   except:pass
  if 'BTC' in px:
   alts=[px[s] for s in SYMS if s!='BTC' and s in px]
   rows.append({'hour':hour,'ts':datetime.now(timezone.utc).isoformat(),'px':px,'status':'open'})
 for r in rows:
  for h in [1,4,24]:
   key=f'fwd{h}h_btc_pct';altkey=f'fwd{h}h_altEW_pct'
   if key in r:continue
   if now>=r['hour']*3600+h*3600:
    np={}
    for s in SYMS:
     try:np[s]=portfolios.px(s)
     except:pass
    if 'BTC' in np:
     r[key]=(np['BTC']/r['px']['BTC']-1)*100
     vals=[(np[s]/r['px'][s]-1)*100 for s in SYMS if s!='BTC' and s in np and s in r['px']]
     if vals:r[altkey]=statistics.mean(vals)
 with open(OUT,'w') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('cash posture rows',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('cash posture err',repr(e),flush=True)
  time.sleep(300)
