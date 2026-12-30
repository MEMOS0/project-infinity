"""Track post-Google-safeguards PQ relative strength vs BTC/control basket."""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from candle_cache import hist
BASE=json.load(open('03_MARKET_INTELLIGENCE/pq-relative-baselines.json'))
OUT='03_MARKET_INTELLIGENCE/timeseries/pq-relative-tracker.jsonl';LOCK='03_MARKET_INTELLIGENCE/timeseries/pq-relative-tracker.lock'
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
CORE=['TAO','ZEC','NEAR'];EXT=['TAO','ZEC','NEAR','ALGO','SUI','STRK'];CONTROL=['SOL','DOGE','ADA','XRP','PEPE','AVAX','LINK','UNI','DOT']
def current(sym):
 cm=hist(sym,'1m',pages=1,max_age_sec=30);return cm[max(cm)]['c']
def cycle():
 px={s:current(s) for s in sorted(set(CORE+EXT+CONTROL+['BTC']))}
 rec={'ts':datetime.now(timezone.utc).isoformat(),'px':px}
 for label in ['google_pub','post_v603']:
  rets={s:(px[s]/BASE[label][s]-1)*100 for s in px if s in BASE[label]}
  b=rets['BTC'];control=sum(rets[s] for s in CONTROL)/len(CONTROL)
  rec[label]={'asset_rets_pct':rets,'btc_ret_pct':b,'core_pq_ret_pct':sum(rets[s] for s in CORE)/len(CORE),'ext_pq_ret_pct':sum(rets[s] for s in EXT)/len(EXT),'control_ret_pct':control}
  rec[label]['core_vs_btc_pp']=rec[label]['core_pq_ret_pct']-b;rec[label]['ext_vs_btc_pp']=rec[label]['ext_pq_ret_pct']-b;rec[label]['core_vs_control_pp']=rec[label]['core_pq_ret_pct']-control;rec[label]['ext_vs_control_pp']=rec[label]['ext_pq_ret_pct']-control
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('pq rel',round(rec['google_pub']['core_vs_btc_pp'],2),round(rec['google_pub']['core_vs_control_pp'],2),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('pq relative err',repr(e),flush=True)
  time.sleep(900)
