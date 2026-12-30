"""Automatic resolver for mechanical price predictions.
Only scores explicitly mechanical open predictions; narrative/event predictions stay open for manual review.
"""
import json,os,sys,time
from datetime import datetime,timezone,timedelta
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist
from scan import candles
P='12_PREDICTIONS/Active_Predictions/predictions.jsonl'
LOCK='03_MARKET_INTELLIGENCE/timeseries/prediction-auto-scorer.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def minute_map(sym,limit=300):
 try:
  return {c['ts']:c for c in candles(sym,'1m',limit) if c.get('confirm',1)==1}
 except Exception:
  return {}

def parse(ts):return datetime.fromisoformat(ts.replace('Z','+00:00'))
def hm(dt):return int(dt.timestamp()//3600)*3600000
def rows_after(cm,start,end=None,bar_ms=3600000):
 now_ms=int(time.time()*1000)
 return [(t,cm[t]) for t in sorted(cm) if t>start and (end is None or t<=end) and t+bar_ms<=now_ms]
def barrier(sym,ts,up,down,hours=None,start_offset_h=0):
 dt=parse(ts);start=hm(dt)+start_offset_h*3600000;end=None if hours is None else hm(dt)+hours*3600000
 cm=hist(sym,'1H',pages=1)
 for t,c in rows_after(cm,start,end):
  hitup=c['h']>=up;hitdn=c['l']<=down
  if hitup and hitdn:return 'ambiguous','both sides touched in same hourly candle',t,c['c']
  if hitup:return 'hit',f'upside barrier {up} touched before downside {down}',t,c['c']
  if hitdn:return 'miss',f'downside barrier {down} touched before upside {up}',t,c['c']
 if end is not None and int(time.time()*1000)>end:
  last=cm[max(t for t in cm if t<=end)]['c']
  return 'miss',f'horizon expired without upside barrier {up}; last close {last}',end,last
 return None,None,None,None
def close_compare(sym,ts,hours):
 dt=parse(ts);t0=hm(dt);t1=t0+hours*3600000
 if int(time.time()*1000)<t1+120000:return None
 cm=hist(sym,'1H',pages=1)
 if t0 not in cm or t1 not in cm:return None
 return (cm[t0]['c'],cm[t1]['c'],t1)
def resolve(r):
 pid=r.get('id');ts=r.get('ts');now=datetime.now(timezone.utc)
 try:dt=parse(ts)
 except Exception:return None
 if pid=='P-001':
  st,why,t,px=barrier('TAO',ts,200,175)
  return (st,why,t,px) if st else None
 if pid=='P-002':
  end=dt+timedelta(hours=72);cm=hist('BTC','4H',pages=1);start=hm(dt)
  for t,c in rows_after(cm,start,int(end.timestamp()*1000),bar_ms=4*3600000):
   if c['c']>51000:return ('miss',f'BTC 4h close {c["c"]} exceeded 51000',t,c['c'])
  if now>end:
   return ('hit','no 4h close above 51000 during 72h window',int(end.timestamp()*1000),None)
 if pid=='P-003':
  end=dt+timedelta(days=7)
  if now>end:
   cmz=hist('ZEC','1H',pages=1);cmb=hist('BTC','1H',pages=1);t0=hm(dt);t1=hm(end)
   if t0 in cmz and t1 in cmz and t0 in cmb and t1 in cmb:
    zr=(cmz[t1]['c']/cmz[t0]['c']-1)*100;br=(cmb[t1]['c']/cmb[t0]['c']-1)*100
    return ('hit' if zr>br else 'miss',f'ZEC {zr:.2f}% vs BTC {br:.2f}%',t1,cmz[t1]['c'])
 if pid=='P-005':
  start=datetime(2026,12,28,0,tzinfo=timezone.utc);end=datetime(2026,12,28,8,tzinfo=timezone.utc)
  if now>end:
   cm=hist('TAO','1H',pages=1);vals=rows_after(cm,hm(start)-3600000,hm(end))
   low=min((c['l'] for t,c in vals),default=None)
   if low is not None:return ('hit' if low<=182.3 else 'miss',f'Monday Asia low {low}',hm(end),low)
 if pid=='P-006':
  end=datetime(2026,12,31,0,tzinfo=timezone.utc);cm=hist('NEAR','4H',pages=1);start=hm(dt)
  for t,c in rows_after(cm,start,int(end.timestamp()*1000),bar_ms=4*3600000):
   if c['c']>2.31:return ('hit',f'NEAR 4h close {c["c"]} above pivot 2.31',t,c['c'])
  if now>end:return ('miss','no 4h close above 2.31 before Wednesday deadline',int(end.timestamp()*1000),None)
 if pid=='P-008':
  end=datetime(2027,1,5,0,tzinfo=timezone.utc);cm=hist('ALGO','1H',pages=1);start=hm(dt)
  for t,c in rows_after(cm,start,int(end.timestamp()*1000)):
   if c['h']>0.115:return ('hit',f'ALGO high {c["h"]} broke 0.115',t,c['c'])
  if now>end:return ('miss','no break above 0.115 before Jan5',int(end.timestamp()*1000),None)
 if pid=='P-011':
  end=dt+timedelta(hours=24)
  if now>end:
   cm=hist('NEAR','1H',pages=1);vals=rows_after(cm,hm(dt),hm(end));low=min((c['l'] for t,c in vals),default=None)
   if low is not None:return ('hit' if low>=2.14 else 'miss',f'24h minimum low {low}',hm(end),low)
 if pid=='P-012':
  x=close_compare('NEAR',ts,24)
  if x:
   a,b,t=x;return ('hit' if b>a else 'miss',f'NEAR close {a} -> {b}',t,b)
 if pid=='P-013':
  end=dt+timedelta(hours=24)
  if now>end:
   z=hist('ZEC','1H',pages=1);ta=hist('TAO','1H',pages=1);t0=hm(dt);t1=hm(end)
   if all(t0 in cm and t1 in cm for cm in [z,ta]):
    zr=(z[t1]['c']/z[t0]['c']-1)*100;tr=(ta[t1]['c']/ta[t0]['c']-1)*100;spread=zr-tr
    return ('hit' if spread>2 else 'miss',f'ZEC {zr:.2f}% vs TAO {tr:.2f}%, spread {spread:.2f}pp',t1,z[t1]['c'])
 if pid=='P-015':
  st,why,t,px=barrier('ZEC',ts,837,793,hours=72)
  return (st,why,t,px) if st else None
 if pid=='P-019':
  st,why,t,px=barrier('SUI',ts,0.598,0.565,hours=72)
  return (st,why,t,px) if st else None
 if pid=='P-021':
  st,why,t,px=barrier('PEPE',ts,3.98e-6,3.70e-6,hours=72)
  return (st,why,t,px) if st else None
 if pid=='P-024':
  end=datetime(2026,12,27,21,tzinfo=timezone.utc);cm=hist('BTC','1H',pages=1);start=hm(dt)
  for t,c in rows_after(cm,start,int(end.timestamp()*1000)):
   if c['h']>=50625:return ('miss',f'BTC high {c["h"]} traded above 50625 before deadline',t,c['h'])
  if now>end:return ('hit','BTC did not trade above 50625 before 21:00 UTC',int(end.timestamp()*1000),None)
 if pid=='P-027':
  end=datetime(2026,12,28,0,6,tzinfo=timezone.utc)
  if now>end:
   tb=minute_map('BTC');tt=minute_map('TAO')
   t1=int(datetime(2026,12,28,0,5,tzinfo=timezone.utc).timestamp()*1000)
   if t1 in tb and t1 in tt:
    br=(tb[t1]['c']/50062.7-1)*100;tr=(tt[t1]['c']/186.81-1)*100
    return ('hit' if tr<br else 'miss',f'TAO {tr:.2f}% vs BTC {br:.2f}% from 20:05 post-v603 baseline',t1,tt[t1]['c'])
 if pid=='P-025':
  # exact minute-candle comparison: close of 17:57 candle vs close of 21:57 candle;
  # both open timestamps differ by exactly4h, so close-to-close horizon is consistent.
  end=datetime(2026,12,27,21,58,2,tzinfo=timezone.utc)
  if now>end:
   tb=minute_map('BTC');tt=minute_map('TAO')
   t1=int(datetime(2026,12,27,21,57,tzinfo=timezone.utc).timestamp()*1000)
   if t1 in tb and t1 in tt:
    br=(tb[t1]['c']/50015.0-1)*100;tr=(tt[t1]['c']/185.19-1)*100
    return ('hit' if tr<br else 'miss',f'TAO {tr:.2f}% vs BTC {br:.2f}% from 17:57 pre-impulse close',t1,tt[t1]['c'])
 return None

def cycle():
 lines=open(P).read().splitlines();rows=[json.loads(x) for x in lines if x.strip()];changed=[]
 for r in rows:
  if r.get('status') not in ('open',None):continue
  try:res=resolve(r)
  except Exception as e:
   print('resolver err',r.get('id'),repr(e),flush=True);continue
  if res:
   st,why,t,px=res
   r['status']=st;r['resolution']=why;r['resolved_ts']=datetime.now(timezone.utc).isoformat();r['resolution_market_ts']=t;r['resolution_px']=px
   changed.append((r.get('id'),st,why))
 if changed:
  # atomic write (phase-11): most critical evidence store in the system
  import tempfile as _tf, os as _os
  _fd,_tmp=_tf.mkstemp(dir=_os.path.dirname(P) or '.',suffix='.tmp')
  with _os.fdopen(_fd,'w') as f:
   for r in rows:f.write(json.dumps(r)+'\n')
  _os.replace(_tmp,P)
 print('prediction auto scorer changed',len(changed),changed,flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('prediction scorer err',repr(e),flush=True)
  time.sleep(900)
