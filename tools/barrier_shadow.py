"""Forward-shadow alternative stop/target barrier geometries for funding probes.
No execution. Measures whether current or alternative barrier geometry would have performed better.
"""
import json,time,os,sys
from datetime import datetime,timezone
sys.path.insert(0,'tools')
import portfolios
LEDGER='09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
STATE='15_OPERATIONS/barrier-shadow-state.json'
OUT='15_OPERATIONS/barrier-shadow-outcomes.jsonl'
LOCK_PATH='15_OPERATIONS/barrier-shadow.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
GEOMS={
 'PEPE':{'current':(-2.58,4.79),'tight_small':(-1.5,2.0),'wide_small':(-4.0,3.0)},
 'SUI':{'current':(-1.84,3.89),'tight_small':(-1.2,2.0),'wide_small':(-4.0,2.5)},
 'TAO':{'generic':(-2.0,3.0),'wide_small':(-4.0,3.0)},
}

def nowiso():return datetime.now(timezone.utc).isoformat()
def load():return json.load(open(STATE)) if os.path.exists(STATE) else {}
def save(x):json.dump(x,open(STATE,'w'),indent=1)

def hit(px,entry,stop_pct,target_pct):
 if px<=entry*(1+stop_pct/100):return 'stop'
 if px>=entry*(1+target_pct/100):return 'target'
 return None

def seed_from_candles(sym,entry,opened_ms,stop_pct,target_pct):
 cs=portfolios.candles(sym,'1m',300)
 for c in cs:
  if c['ts']<opened_ms-60000:continue
  # conservative: low before high if both inside same minute
  if c['l']<=entry*(1+stop_pct/100):return 'stop',c['ts']
  if c['h']>=entry*(1+target_pct/100):return 'target',c['ts']
 return None,None

def cycle():
 led=json.load(open(LEDGER));st=load();changed=False;finished=[]
 opens=[p for p in led.get('positions',[]) if p.get('status')=='open']
 open_ids={p.get('id') for p in opens}
 for p in opens:
  sym=p['sym']
  if sym not in GEOMS:continue
  entry=float(p['entry']);px=portfolios.px(sym)
  opened_ms=int(datetime.fromisoformat(str(p.get('opened_utc')).replace('Z','+00:00')).timestamp()*1000)
  rec=st.setdefault(p['id'],{'sym':sym,'entry':entry,'opened_utc':p.get('opened_utc'),'geoms':{},'seeded':False})
  for name,(sp,tp) in GEOMS[sym].items():
   g=rec['geoms'].setdefault(name,{'stop_pct':sp,'target_pct':tp,'status':'open'})
   if g['status']!='open':continue
   if not rec.get('seeded'):
    res,tms=seed_from_candles(sym,entry,opened_ms,sp,tp)
    if res:g['status']=res;g['exit_ts']=tms;g['exit_reason']='seeded_1m_path'
   h=None
   try:
    for c in portfolios.candles(sym,'1m',3):
     if c['l']<=entry*(1+sp/100):h='stop';break
     if c['h']>=entry*(1+tp/100):h='target';break
   except Exception:pass
   if not h:h=hit(px,entry,sp,tp)
   if h and g['status']=='open':g['status']=h;g['exit_ts']=nowiso();g['exit_px']=px
   age_h=(time.time()*1000-opened_ms)/3600000
   if g['status']=='open' and age_h>=24:
    g['status']='timeout';g['exit_ts']=nowiso();g['exit_px']=px;g['timeout_ret_pct']=(px/entry-1)*100
   if g['status']!='open' and not g.get('written'):
    g['written']=True;finished.append({'ts':nowiso(),'position_id':p['id'],'sym':sym,'geometry':name,**g})
  rec['seeded']=True;rec['last_px']=px;changed=True
 # positions closed before all shadows finish still preserve state; archive completion if all non-open or position gone 24h
 if finished:
  with open(OUT,'a') as f:
   for x in finished:f.write(json.dumps(x)+'\n')
 if changed:save(st)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('barrier shadow err',repr(e),flush=True)
  time.sleep(60)
