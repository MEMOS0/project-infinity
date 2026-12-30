"""Generic catalyst outcome tracker.
Scores pre/post returns around calendar events using cached candles. Measures sell-the-news vs continuation instead of trusting narratives.
"""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist as cached_hist
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/catalyst-outcomes.jsonl';LOCK=f'{BASE}/catalyst-outcomes.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def parse_event(e):
 try:
  timestr=e.get('time_utc') or '12:00'
  if not timestr or timestr=='unknown':timestr='12:00'
  dt=datetime.fromisoformat(e['date']+'T'+timestr+':00+00:00')
  return int(dt.timestamp()*1000)
 except Exception:return None
def nearest(cm,t):
 keys=[k for k in cm if k<=t]
 return max(keys) if keys else None
def cycle():
 try:events=json.load(open('03_MARKET_INTELLIGENCE/catalyst-calendar.json')).get('events',[])
 except Exception:return
 seen=set()
 try:
  for l in open(OUT):seen.add((json.loads(l).get('event_key'),json.loads(l).get('horizon')))
 except Exception:pass
 rows=[];nowms=int(time.time()*1000)
 for e in events:
  sym=e.get('sym');t0=parse_event(e)
  if not sym or not t0:continue
  cm=cached_hist(sym,'1H',pages=10);bm=cached_hist('BTC','1H',pages=10)
  k0=nearest(cm,t0);b0=nearest(bm,t0)
  if not k0 or not b0:continue
  ekey=f"{sym}|{e.get('date')}|{e.get('type')}"
  for label,hrs in [('post1h',1),('post4h',4),('post24h',24),('post72h',72),('post7d',168)]:
   if (ekey,label) in seen:continue
   target=t0+hrs*3600000
   if nowms<target+3600000:continue
   k1=nearest(cm,target);b1=nearest(bm,target)
   if not k1 or not b1:continue
   asset_ret=(cm[k1]['c']/cm[k0]['c']-1)*100;btc_ret=(bm[b1]['c']/bm[b0]['c']-1)*100
   rec={'ts':datetime.now(timezone.utc).isoformat(),'event_key':ekey,'sym':sym,'type':e.get('type'),'event_ts':t0,'horizon':label,'asset_ret_pct':asset_ret,'btc_ret_pct':btc_ret,'excess_vs_btc_pp':asset_ret-btc_ret,'note':e.get('note')}
   # pre context when scoring post24 or later
   for prelab,ph in [('pre24h',24),('pre7d',168)]:
    kp=nearest(cm,t0-ph*3600000);bp=nearest(bm,t0-ph*3600000)
    if kp and bp:
     ar=(cm[k0]['c']/cm[kp]['c']-1)*100;br=(bm[b0]['c']/bm[bp]['c']-1)*100
     rec[prelab+'_asset_pct']=ar;rec[prelab+'_excess_pp']=ar-br
   rows.append(rec)
 if rows:
  with open(OUT,'a') as f:
   for r in rows:f.write(json.dumps(r)+'\n')
 print('catalyst outcomes added',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('catalyst outcome err',repr(e),flush=True)
  time.sleep(1800)
