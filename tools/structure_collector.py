"""Hourly swing-structure collector — persistent support/resistance features for measured learning."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from structure_levels import levels

BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/structure-levels.jsonl'
LOCK_PATH=f'{BASE}/structure-collector.lock'
SYMS=['BTC','TAO','NEAR','ZEC','ALGO','STRK','VVV','SUI','SOL','XRP','DOGE','ADA','BCH','DOT','UNI']
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b')
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def dist(x,levels):
 if not levels:return None
 nearest=min(levels,key=lambda v:abs(v-x))
 return (nearest/x-1)*100 if x else None

def cycle():
 row={'ts':int(time.time())}
 for s in SYMS:
  try:
   d=levels(s)
   h=d['1H']
   row[s]={
    'px':h['px'],
    'nearest_resistance_dist_pct':dist(h['px'],h['resistance_above']),
    'nearest_support_dist_pct':dist(h['px'],h['support_below']),
    'resistance_above':h['resistance_above'][:3],
    'support_below':h['support_below'][:3],
    'daily_resistance':d['1D']['resistance_above'][:3],
    'daily_support':d['1D']['support_below'][:3],
   }
  except Exception as e:row[s]={'error':repr(e)}
 with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
 print('structure snapshot',row['ts'],flush=True)

if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('structure collector err',repr(e),flush=True)
  time.sleep(3600)
