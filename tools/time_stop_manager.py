"""Time-based risk manager — executes pre-registered deadline exits so they are not forgotten."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
import exec_close
import portfolios

LOCK_PATH='15_OPERATIONS/time-stop.lock'
STATE='15_OPERATIONS/time-stops.json'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

# machine-readable precommitments; do not edit without logging reason
STOPS=[
 {'id':'STRK-dec29-vote-timestop','sym':'STRK','deadline_utc':'2026-12-28T20:00:00+00:00','override_price':0.06847,'reason':'pre-registered Dec-29 vote sell-the-news time stop; close runner before deadline unless clear acceptance above 0.06847 resistance'},
 {'id':'SUI-setup17-24h-probe-window','sym':'SUI','deadline_utc':'2026-12-28T09:03:00+00:00','override_price':0.640,'reason':'SETUP-17 is a 24h negative-funding/PQ measurement probe under owner holding-period mandate; close residual after 24h unless already at/above t2'},
 {'id':'PEPE-setup22-24h-funding-window','sym':'PEPE','deadline_utc':'2026-12-28T11:39:00+00:00','override_price':0.00000420,'reason':'SETUP-22 measured edge is a forward-24h negative-funding effect; close any residual after 24h unless already at/above t2 because owner mandate normal maximum holding period is 24h'}
]

def load_state():
 try:return json.load(open(STATE))
 except Exception:return {}

def save_state(x):json.dump(x,open(STATE,'w'),indent=1)

def load_dynamic():
 try:return json.load(open('15_OPERATIONS/time-stops-dynamic.json'))
 except Exception:return []

def cycle():
 now=datetime.now(timezone.utc)
 st=load_state();changed=False
 try:led=json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
 except Exception:return
 for rule in STOPS+load_dynamic():
  if st.get(rule['id'])=='done':continue
  if now < datetime.fromisoformat(rule['deadline_utc']):continue
  pos=next((p for p in led.get('positions',[]) if p['sym']==rule['sym']),None)
  if not pos:
   st[rule['id']]='done-no-position';changed=True;continue
  px=portfolios.px(rule['sym'])
  if px >= rule['override_price']:
   st[rule['id']]=f'deferred-price-above-override-{px}';changed=True;continue
  exec_close.close(rule['sym'],1.0,rule['reason'])
  st[rule['id']]=f'executed-at-{px}';changed=True
 if changed:save_state(st)

if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('time stop err',repr(e),flush=True)
  time.sleep(300)
