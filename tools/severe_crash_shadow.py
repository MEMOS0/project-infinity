"""R-016 shadow logger: severe <=-10% 24h crashes and BTC-adjusted forward outcomes.
No execution. Tests whether asset-specific crash mean reversion survives forward validation.
"""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
import exec_open
from candle_cache import hist as cached_hist
BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/severe-crash-shadow.jsonl'
LOCK_PATH=f'{BASE}/severe-crash-shadow.lock'
# preferred by backward evidence; ALGO intentionally excluded, STRK tagged unstable rather than preferred
SYMS=['ETH','SOL','XRP','DOGE','ADA','LINK','LTC','BCH','AVAX','DOT','SUI','NEAR','TAO','ZEC','VVV','ALGO','STRK','PEPE','UNI']
try:
 import msvcrt
 try:
  _lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def load():
 try:return [json.loads(l) for l in open(OUT)]
 except Exception:return []

def candles_map(sym):
 try:return {c['ts']:c for c in candles(sym,'1H',80) if c.get('confirm',1)==1}
 except Exception:return {}

def cycle():
 rows=load();seen={(r.get('sym'),r.get('event_ts')) for r in rows}
 btc=candles_map('BTC')
 # mature existing rows at +4h/+24h, raw and BTC-adjusted
 for r in rows:
  cm=candles_map(r.get('sym'))
  for h in [1,2,4,8,12,24]:
   key=f'f{h}h';xkey=f'btc_adj_f{h}h'
   target=r['event_ts']+h*3600000
   if key not in r and r['event_ts'] in cm and target in cm:
    r[key]=(cm[target]['c']/cm[r['event_ts']]['c']-1)*100
   if xkey not in r and key in r and r['event_ts'] in btc and target in btc:
    bf=(btc[target]['c']/btc[r['event_ts']]['c']-1)*100
    r[xkey]=r[key]-bf
  # delayed-entry forward validation: enter at event+2h/+4h, measure to event+24h
  for d in [2,4]:
   et=r['event_ts']+d*3600000;end=r['event_ts']+24*3600000
   ekey=f'delay{d}_entry';rkey=f'delay{d}_raw_to_24h';xkey2=f'delay{d}_btc_adj_to_24h'
   if ekey not in r and et in cm:r[ekey]=cm[et]['c']
   if rkey not in r and et in cm and end in cm:
    r[rkey]=(cm[end]['c']/cm[et]['c']-1)*100
   if xkey2 not in r and rkey in r and et in btc and end in btc:
    bf=(btc[end]['c']/btc[et]['c']-1)*100
    r[xkey2]=r[rkey]-bf
  # MFE/MAE path telemetry for validating whether management rules match true excursion geometry
  if r['event_ts'] in cm:
   entry=cm[r['event_ts']]['c']
   highs=[];lows=[]
   for hh in range(1,25):
    cc=cm.get(r['event_ts']+hh*3600000)
    if cc:
     highs.append((cc['h']/entry-1)*100);lows.append((cc['l']/entry-1)*100)
   if highs and 'mfe24_pct' not in r:r['mfe24_pct']=max(highs)
   if lows and 'mae24_pct' not in r:r['mae24_pct']=min(lows)
 # scan latest confirmed candle
 allcm={ss:candles_map(ss) for ss in SYMS}
 for sym in SYMS:
  cm=allcm.get(sym,{});ts=sorted(cm)
  if len(ts)<25:continue
  latest=ts[-1]
  if (sym,latest) in seen:continue
  prev=latest-24*3600000
  if prev not in cm:continue
  prior=(cm[latest]['c']/cm[prev]['c']-1)*100
  if prior<=-8:
   btc_hist=cached_hist('BTC','1H',pages=10,limit=300)
   btc28=None
   if latest in btc_hist and latest-28*24*3600000 in btc_hist:
    btc28=(btc_hist[latest]['c']/btc_hist[latest-28*24*3600000]['c']-1)*100
   regime_ok=btc28 is not None and btc28<0
   hist=cached_hist(sym,'1H',pages=1)
   prior7=None
   if latest in hist and latest-168*3600000 in hist:
    prior7=(hist[latest]['c']/hist[latest-168*3600000]['c']-1)*100
   dt=datetime.fromtimestamp(latest/1000,timezone.utc)
   priors=[]
   for other,om in allcm.items():
    if other==sym or latest not in om or latest-24*3600000 not in om:continue
    priors.append((om[latest]['c']/om[latest-24*3600000]['c']-1)*100)
   stress3=sum(p<=-3 for p in priors);stress5=sum(p<=-5 for p in priors);calm5=sum(p>-5 for p in priors)
   systemic=stress5>=max(8,int(len(priors)*0.4))
   rows.append({'ts':datetime.now(timezone.utc).isoformat(),'sym':sym,'event_ts':latest,'close':cm[latest]['c'],'prior24_pct':prior,'prior7d_pct':prior7,'utc_hour':dt.hour,'utc_weekday':dt.weekday(),'is_weekend':dt.weekday()>=5,'btc28_pct':btc28,'stress3_breadth':stress3,'stress5_breadth':stress5,'calm5_breadth':calm5,'breadth_n':len(priors),'systemic_crash':systemic,'regime':'structural_bear' if regime_ok else 'not_structural_bear','asset_class':'right_tail_unstable' if sym=='STRK' else 'preferred_backward','status':'open-shadow','microstructure':exec_open.microstructure(sym),'threshold_class':'severe' if prior<=-10 else 'watch','r016_candidate':prior<=-10 and sym not in {'STRK','ALGO','LTC'} and regime_ok and systemic})
 with open(OUT,'w') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('severe crash shadow rows',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('severe crash shadow err',repr(e),flush=True)
  time.sleep(600)
