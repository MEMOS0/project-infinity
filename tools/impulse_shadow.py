"""Sudden 1m impulse shadow detector.
Logs high-return/high-volume impulses and scores 15m/1h/4h/24h forward outcomes. Hypothesis validation only; no execution.
"""
import json,os,sys,time,statistics
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/impulse-shadow.jsonl';LOCK=f'{BASE}/impulse-shadow.lock'
SYMS=['BTC','ETH','SOL','TAO','ZEC','SUI','NEAR','VVV','ALGO','XRP','DOGE','ADA']
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def load():
 try:return [json.loads(l) for l in open(OUT)]
 except Exception:return []
def latest_features():
 try:
  return json.loads(open(f'{BASE}/features.jsonl').read().strip().splitlines()[-1])
 except Exception:return {}

def scan_one(sym):
 rows=[];cs=[c for c in candles(sym,'1m',90) if c.get('confirm',1)==1]
 feats=latest_features()
 for i in range(30,len(cs)-1):
  c=cs[i];p=cs[i-1];ret=(c['c']/p['c']-1)*100
  vols=[x['vol'] for x in cs[i-30:i]]
  mu=statistics.mean(vols);sd=statistics.pstdev(vols) or 1e-12;vz=(c['vol']-mu)/sd
  if ret>=0.45 and vz>=4:
   fx=feats.get(sym,{}) if isinstance(feats,dict) else {}
   rows.append({'sym':sym,'event_ts':c['ts'],'close':c['c'],'ret1m_pct':ret,'volz30':vz,'ts':datetime.now(timezone.utc).isoformat(),'status':'open-shadow','funding_bp8h':fx.get('funding_bp_per8h'),'oi_chg_1h_pct':fx.get('oi_chg_1h_pct'),'depth10_significant_mean':fx.get('depth10_significant_mean'),'buy_share_100_latest':fx.get('buy_share_100_latest'),'volume_z_24h':fx.get('volume_z_24h'),'spread_bp':fx.get('spread_bp')})
 return rows
def score(rows):
 now=int(time.time()*1000)
 for r in rows:
  try:cs=[c for c in candles(r['sym'],'1m',1500) if c.get('confirm',1)==1]
  except Exception:continue
  for label,mins in [('f15m',15),('f1h',60),('f4h',240),('f24h',1440)]:
   if label in r:continue
   target=r['event_ts']+mins*60000
   if now<target+60000:continue
   past=[c for c in cs if c['ts']<=target]
   if past:r[label]=(past[-1]['c']/r['close']-1)*100
 return rows
def cycle():
 rows=load();seen={(r['sym'],r['event_ts']) for r in rows}
 added=0
 for sym in SYMS:
  try:
   for r in scan_one(sym):
    if (r['sym'],r['event_ts']) not in seen:
     if rows and any(rr['sym']==r['sym'] and abs(rr['event_ts']-r['event_ts'])<30*60000 for rr in rows):continue
     rows.append(r);seen.add((r['sym'],r['event_ts']));added+=1
  except Exception:pass
 rows=score(rows)
 with open(OUT,'w') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('impulse rows',len(rows),'added',added,flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('impulse err',repr(e),flush=True)
  time.sleep(60)
