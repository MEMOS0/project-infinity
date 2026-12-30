# NEAR Intents throughput spike shadow tracker: tests whether usage surges precede NEAR outperformance or merely follow volatility
import json,os,sys,time,statistics
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist
import portfolios
BASE='03_MARKET_INTELLIGENCE/timeseries';IN=f'{BASE}/intents-health.jsonl';OUT=f'{BASE}/intents-spike-shadow.jsonl';LOCK=f'{BASE}/intents-spike.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def rows():
 try:return [json.loads(x) for x in open(IN) if x.strip()]
 except Exception:return []
def load():
 try:return [json.loads(x) for x in open(OUT) if x.strip()]
 except Exception:return []
def nearest(cm,t):
 ks=[k for k in cm if k<=t]
 return max(ks) if ks else None
def cycle():
 health=rows();events=load();changed=False
 if len(health)>=8:
  latest=health[-1];histvals=[r.get('recent1000_usd_per_hour',0) for r in health[-21:-1] if r.get('recent1000_usd_per_hour')]
  if len(histvals)>=6:
   med=statistics.median(histvals);ratio=latest.get('recent1000_usd_per_hour',0)/(med or 1)
   recent=any(latest['ts']-e.get('event_ts',0)<6*3600 for e in events)
   if ratio>=2 and not recent:
    try:px=portfolios.px('NEAR')
    except Exception:px=None
    events.append({'event_ts':latest['ts'],'ts':datetime.now(timezone.utc).isoformat(),'ratio_vs_med20':ratio,'throughput_usd_h':latest.get('recent1000_usd_per_hour'),'median20_usd_h':med,'success_pct':latest.get('recent1000_success_pct'),'stuck_count':latest.get('stuck_count'),'near_px':px,'status':'open-shadow'})
    changed=True
 # mature outcomes
 cm=hist('NEAR','1H',pages=2);bm=hist('BTC','1H',pages=2)
 for e in events:
  start=e['event_ts']*1000
  for h in [1,4,24]:
   key=f'f{h}h'
   if key in e:continue
   target=start+h*3600000+120000
   if time.time()*1000<target:continue
   k0=nearest(cm,start);k1=nearest(cm,start+h*3600000);b0=nearest(bm,start);b1=nearest(bm,start+h*3600000)
   if k0 and k1 and b0 and b1:
    ar=(cm[k1]['c']/cm[k0]['c']-1)*100;br=(bm[b1]['c']/bm[b0]['c']-1)*100
    e[key]=ar;e[key+'_btc_adj']=ar-br;changed=True
 if changed:
  with open(OUT,'w') as f:
   for e in events:f.write(json.dumps(e)+'\n')
 print('intents spike events',len(events),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('intents spike err',repr(e),flush=True)
  time.sleep(600)
