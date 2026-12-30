"""Shadow-test MFE-50 profit protection rule without executing it."""
import json,sys,time,os
from datetime import datetime,timezone
sys.path.insert(0,'tools')
import portfolios
from scan import candles
BASE='03_MARKET_INTELLIGENCE/timeseries'
STATE=f'{BASE}/mfe-shadow-state.json'
OUT=f'{BASE}/mfe-shadow-events.jsonl'
CLOSED_OUT=f'{BASE}/mfe-shadow-closed.jsonl'
LOCK_PATH=f'{BASE}/mfe-shadow.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

def load():
 try:return json.load(open(STATE))
 except:return {}
def save(x):json.dump(x,open(STATE,'w'),indent=1)
def cycle():
 led=json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
 st=load();events=[];closed=[]
 open_positions=[p for p in led.get('positions',[]) if p.get('status')=='open']
 open_ids={p.get('id') for p in open_positions}
 for p in open_positions:
  pid=p['id'];sym=p['sym'];entry=float(p['entry']);px=portfolios.px(sym)
  if not px:continue
  rec=st.setdefault(pid,{'sym':sym,'entry':entry,'mfe_px':entry,'triggered':False,'seeded':False})
  if not rec.get('seeded'):
   try:
    opened=datetime.fromisoformat(str(p.get('opened_utc')).replace('Z','+00:00')).timestamp()*1000
    hist=candles(sym,'5m',100)
    highs=[c['h'] for c in hist if c['ts']>=opened]
    if highs:rec['mfe_px']=max(entry,max(highs))
   except Exception:pass
   rec['seeded']=True
  if px>rec.get('mfe_px',entry):rec['mfe_px']=px
  mfe_pct=(rec['mfe_px']/entry-1)*100
  retrace_level=entry+(rec['mfe_px']-entry)*0.5
  unreal=(px/entry-1)*100
  if (not rec.get('triggered')) and mfe_pct>=2.0 and px<=retrace_level and px<float(p.get('t1',10**9)):
   rec['triggered']=True
   rec['trigger_ts']=datetime.now(timezone.utc).isoformat();rec['trigger_px']=px;rec['post_trigger_max_px']=px;rec['post_trigger_min_px']=px
   ev={'ts':datetime.now(timezone.utc).isoformat(),'position_id':pid,'sym':sym,'rule':'R-007-MFE50-shadow','entry':entry,'mfe_px':rec['mfe_px'],'trigger_px':px,'mfe_pct':mfe_pct,'hypothetical_action':'partial or trail near breakeven; no real execution','actual_invalidation':p.get('invalidation'),'t1':p.get('t1'),'t2':p.get('t2')}
   events.append(ev)
  if rec.get('triggered'):
   rec['post_trigger_max_px']=max(rec.get('post_trigger_max_px',px),px)
   rec['post_trigger_min_px']=min(rec.get('post_trigger_min_px',px),px)
   rec['post_trigger_ret_pct']=(px/rec.get('trigger_px',px)-1)*100
  rec['last_px']=px;rec['last_unreal_pct']=unreal
 # archive state for positions that closed, preserving trigger outcome comparison
 for pid,rec in list(st.items()):
  if pid not in open_ids and rec.get('last_px') is not None:
   closes=[t for t in led.get('trades',[]) if t.get('sym')==rec.get('sym') and str(t.get('action','')).startswith('close')]
   out=dict(rec);out['closed_detected_utc']=datetime.now(timezone.utc).isoformat();out['position_id']=pid
   if closes:out['actual_final_close']=closes[-1]
   closed.append(out);st.pop(pid,None)
 save(st)
 if events:
  with open(OUT,'a') as f:
   for e in events:f.write(json.dumps(e)+'\n')
  print('mfe shadow events',len(events),flush=True)
 if closed:
  with open(CLOSED_OUT,'a') as f:
   for e in closed:f.write(json.dumps(e)+'\n')
  print('mfe shadow closed archived',len(closed),flush=True)


if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('mfe shadow err',repr(e),flush=True)
  time.sleep(60)
