"""Funding-signal excursion validation: measures forward 24h MFE/MAE after negative funding events.
Purpose: test whether profit targets/stops are realistically placed, not just endpoint direction.
"""
import sys,statistics,math,json
sys.path.insert(0,'tools')
from validate_funding_stats import hist_candles,funding_events,stats

def q(vals,p):
 if not vals:return None
 vals=sorted(vals);idx=(len(vals)-1)*p;lo=int(idx);hi=min(len(vals)-1,lo+1);frac=idx-lo
 return round(vals[lo]*(1-frac)+vals[hi]*frac,3)

def analyze_excursions(sym):
 px=hist_candles(sym);ev=funding_events(sym);H=3600000;rows=[]
 for e in ev:
  base=e['ts']-H
  entry=px.get(base,{}).get('c')
  if entry is None:continue
  path=[]
  for k in range(1,25):
   c=px.get(base+k*H)
   if c:path.append((base+k*H,c))
  if len(path)<20:continue
  hi=max(path,key=lambda x:x[1]['h']);lo=min(path,key=lambda x:x[1]['l'])
  rows.append({'ts':e['ts'],'rate_bp':e['rate_bp'],'entry':entry,'mfe_pct':(hi[1]['h']/entry-1)*100,'mae_pct':(lo[1]['l']/entry-1)*100,'mfe_hour':(hi[0]-base)//H,'mae_hour':(lo[0]-base)//H,'fwd24_pct':(path[-1][1]['c']/entry-1)*100,'hour':(e['ts']//H)%24})
 return rows

def summarize(rows):
 out={}
 for label,fn in {'negative':lambda r:r['rate_bp']<0,'extreme_negative':lambda r:r['rate_bp']<-0.5,'deep_negative':lambda r:r['rate_bp']<-2,'positive':lambda r:r['rate_bp']>0,'all':lambda r:True}.items():
  sub=[r for r in rows if fn(r)]
  if len(sub)<3:continue
  mf=[r['mfe_pct'] for r in sub];ma=[r['mae_pct'] for r in sub];fw=[r['fwd24_pct'] for r in sub]
  out[label]={'n':len(sub),'mfe_mean':round(statistics.mean(mf),3),'mfe_median':round(statistics.median(mf),3),'mfe_p25':q(mf,.25),'mfe_p75':q(mf,.75),'mae_mean':round(statistics.mean(ma),3),'mae_median':round(statistics.median(ma),3),'mae_p25':q(ma,.25),'mae_p75':q(ma,.75),'fwd24_mean':round(statistics.mean(fw),3),'fwd24_median':round(statistics.median(fw),3),'prob_mfe_gt_2':round(sum(x>=2 for x in mf)/len(mf),3),'prob_mfe_gt_4':round(sum(x>=4 for x in mf)/len(mf),3),'prob_mae_lt_minus1':round(sum(x<=-1 for x in ma)/len(ma),3),'prob_mae_lt_minus2':round(sum(x<=-2 for x in ma)/len(ma),3),'median_mfe_hour':statistics.median([r['mfe_hour'] for r in sub]),'median_mae_hour':statistics.median([r['mae_hour'] for r in sub])}
 return out

if __name__=='__main__':
 res={}
 for sym in sys.argv[1:] or ['PEPE','SUI','TAO','ALGO','STRK']:
  rows=analyze_excursions(sym);res[sym]={'events':len(rows),'summary':summarize(rows)}
 print(json.dumps(res,indent=1))
