"""R-015 shadow logger: high-volume dump events and forward bounce outcomes.
No execution. Collects non-overlapping candidate events plus context for later validation.
"""
import json, os, sys, time, statistics
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles
from candle_cache import hist as cached_hist

BASE='03_MARKET_INTELLIGENCE/timeseries'
OUT=f'{BASE}/highvol-dump-shadow.jsonl'
LOCK_PATH=f'{BASE}/highvol-dump-shadow.lock'
SYMS=['BTC','ETH','SOL','SUI','TAO','ZEC','NEAR','PEPE','STRK','ALGO','VVV','XRP','DOGE','ADA','BCH','DOT','UNI','LINK','LTC','AVAX']

try:
 import msvcrt
 try:
  _lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass

def load():
 try:return [json.loads(l) for l in open(OUT)]
 except Exception:return []

def cycle():
 rows=load();seen={(r.get('sym'),r.get('event_ts')) for r in rows};nowms=int(time.time()*1000)
 try:bcs=[c for c in candles('BTC','1H',60) if c.get('confirm',1)==1]
 except Exception:bcs=[]
 # update mature outcomes first
 for r in rows:
  sym=r.get('sym')
  try:cs=[c for c in candles(sym,'1H',60) if c.get('confirm',1)==1]
  except Exception:continue
  for h in [1,4,24]:
   key=f'f{h}h'
   if key in r:continue
   target=r['event_ts']+h*3600000
   exact=[c for c in cs if c['ts']==target]
   base=[c for c in cs if c['ts']==r['event_ts']]
   if exact and base:
    r[key]=(exact[0]['c']/base[0]['c']-1)*100
    bexact=[c for c in bcs if c['ts']==target];bbase=[c for c in bcs if c['ts']==r['event_ts']]
    if bexact and bbase:r[key+'_btc_adj']=r[key]-((bexact[0]['c']/bbase[0]['c']-1)*100)
 # scan latest confirmed candle; pre-fetch enough history to classify systemic breadth/regime
 allcs={}
 for ss in SYMS:
  try:allcs[ss]=[c for c in candles(ss,'1H',30) if c.get('confirm',1)==1]
  except Exception:allcs[ss]=[]
 for sym in SYMS:
  cs=allcs.get(sym,[])
  if len(cs)<25:continue
  c=cs[-1]
  if (sym,c['ts']) in seen:continue
  if len(cs)>=5:
   ret4=c['c']/cs[-5]['c']-1
   vols=[x['vol'] for x in cs[-25:-1]]
   vz=(c['vol']-statistics.mean(vols))/(statistics.pstdev(vols) or 1e-12)
   if ret4<=-0.004 and vz>=0.5:
    priors=[]
    for other,ocs in allcs.items():
     if other==sym:continue
     om={x['ts']:x for x in ocs}
     if c['ts'] in om and c['ts']-24*3600000 in om:priors.append((om[c['ts']]['c']/om[c['ts']-24*3600000]['c']-1)*100)
    stress5=sum(p<=-5 for p in priors);stress3=sum(p<=-3 for p in priors)
    try:bm={x['ts']:x for x in cached_hist('BTC','1H',pages=1) if x.get('confirm',1)==1}
    except Exception:bm={x['ts']:x for x in allcs.get('BTC',[])}
    btc28=(bm[c['ts']]['c']/bm[c['ts']-672*3600000]['c']-1)*100 if c['ts'] in bm and c['ts']-672*3600000 in bm else None
    rows.append({'ts':datetime.now(timezone.utc).isoformat(),'sym':sym,'event_ts':c['ts'],'close':c['c'],'ret4_pct':ret4*100,'volz':vz,'candle_body_pct':(c['c']/c['o']-1)*100,'candle_range_pct':(c['h']/c['l']-1)*100,'close_location':(c['c']-c['l'])/max(c['h']-c['l'],1e-12),'dump_class':'mild' if ret4*100>=-1.5 else 'deep','body_class':'capitulation' if c['c']<c['o'] else 'already_rebounding','stress5_breadth':stress5,'stress3_breadth':stress3,'btc28_pct':btc28,'systemic_capitulation_candidate':bool(ret4*100<-1.5 and c['c']<c['o'] and stress5>=8 and btc28 is not None and btc28<0),'r015_candidate':bool(ret4*100>=-1.5 and c['c']<c['o']),'r015_high_quality':bool(ret4*100>=-1.5 and c['c']<c['o'] and ((c['c']-c['l'])/max(c['h']-c['l'],1e-12))<0.33),'status':'open-shadow'})
 with open(OUT,'w') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('highvol dump shadow rows',len(rows),flush=True)

if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('highvol dump shadow err',repr(e),flush=True)
  time.sleep(600)
