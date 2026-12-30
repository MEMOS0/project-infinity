"""Barrier simulation after funding signals using hourly candles.
Conservative intrahour rule: if stop and target both occur in same candle, count stop first.
Exploratory geometry check only; not a promoted rule.
"""
import sys,json,statistics
sys.path.insert(0,'tools')
from validate_funding_stats import hist_candles,funding_events

def events_with_path(sym):
 px=hist_candles(sym);ev=funding_events(sym);H=3600000;out=[]
 for e in ev:
  base=e['ts']-H;entry=px.get(base,{}).get('c')
  if entry is None:continue
  path=[]
  for k in range(1,25):
   c=px.get(base+k*H)
   if c:path.append((base+k*H,c))
  if len(path)>=20:out.append({'ts':e['ts'],'rate_bp':e['rate_bp'],'entry':entry,'path':path,'fwd24_pct':(path[-1][1]['c']/entry-1)*100})
 return out

def sim(row,stop_pct,target_pct):
 entry=row['entry'];stop=entry*(1+stop_pct/100);target=entry*(1+target_pct/100)
 for ts,c in row['path']:
  hit_stop=c['l']<=stop;hit_target=c['h']>=target
  if hit_stop and hit_target:return stop_pct,'both_conservative_stop'
  if hit_stop:return stop_pct,'stop'
  if hit_target:return target_pct,'target'
 return row['fwd24_pct'],'timeout'

def summarize(rows,buckets,geoms):
 out={}
 for bname,fn in buckets.items():
  sub=[r for r in rows if fn(r)]
  if len(sub)<5:continue
  out[bname]={'n':len(sub),'hold24_mean':round(statistics.mean([r['fwd24_pct'] for r in sub]),3),'geometries':{}}
  for gname,(st,tg) in geoms.items():
   sims=[sim(r,st,tg) for r in sub];rets=[x[0] for x in sims];outcomes=[x[1] for x in sims]
   out[bname]['geometries'][gname]={'stop_pct':st,'target_pct':tg,'mean_ret':round(statistics.mean(rets),3),'median_ret':round(statistics.median(rets),3),'winrate':round(sum(x>0 for x in rets)/len(rets),3),'target_rate':round(sum(o=='target' for o in outcomes)/len(outcomes),3),'stop_rate':round(sum(o in ('stop','both_conservative_stop') for o in outcomes)/len(outcomes),3),'timeout_rate':round(sum(o=='timeout' for o in outcomes)/len(outcomes),3)}
 return out

if __name__=='__main__':
 buckets={'negative':lambda r:r['rate_bp']<0,'extreme_negative':lambda r:r['rate_bp']<-0.5,'deep_negative':lambda r:r['rate_bp']<-2,'positive':lambda r:r['rate_bp']>0}
 res={}
 for sym in sys.argv[1:] or ['PEPE','SUI']:
  rows=events_with_path(sym)
  if sym=='PEPE':geoms={'current':(-2.58,4.79),'tight_small':(-1.5,2.0),'wide_small':(-4.0,3.0)}
  elif sym=='SUI':geoms={'current':(-1.84,3.89),'tight_small':(-1.2,2.0),'wide_small':(-4.0,2.5)}
  else:geoms={'generic':(-2.0,3.0),'wide_small':(-4.0,3.0)}
  res[sym]=summarize(rows,buckets,geoms)
 print(json.dumps(res,indent=1))
