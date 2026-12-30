"""Exploratory BTC flash-dump recovery base rates using OKX 1m/1h history.
Events: one-minute BTC low drops sharply from open and candle closes off the low.
Question: after leverage-flush style wicks, do BTC/alts recover or continue falling?
"""
import sys,json,statistics,math
sys.path.insert(0,'tools')
from validate_funding_stats import hist_candles

def rows1m(sym,pages=12):
 return hist_candles(sym,bar='1m',pages=pages,limit=300)

def stats(vals):
 if not vals:return {'n':0}
 return {'n':len(vals),'mean':round(statistics.mean(vals),3),'median':round(statistics.median(vals),3),'win':round(sum(x>0 for x in vals)/len(vals),3)}

def analyze(btc_pages=12):
 btc=rows1m('BTC',btc_pages)
 syms={s:rows1m(s,btc_pages) for s in ['BTC','SUI','PEPE','ALGO','STRK','TAO']}
 keys=sorted(btc)
 events=[]
 for t in keys:
  c=btc[t];o=c['o'];lo=c['l'];cl=c['c']
  drop=(lo/o-1)*100
  rec=(cl-lo)/(o-lo) if o>lo else 0
  if drop<=-0.6 and rec>=0.35:
   events.append({'ts':t,'drop':drop,'recovery':rec,'open':o,'low':lo,'close':cl})
 # nonoverlap 30m
 sel=[];last=0
 for e in events:
  if e['ts']-last>=1800000:sel.append(e);last=e['ts']
 out={'events_raw':len(events),'events_nonoverlap30m':len(sel),'rows':[]}
 for e in sel:
  row={'ts':e['ts'],'drop':round(e['drop'],2),'recovery':round(e['recovery'],2)}
  for sym,d in syms.items():
   for h in [15,30,60,240]:
    end=e['ts']+h*60000
    a=d.get(e['ts']);b=d.get(end)
    if a and b:row[f'{sym}_fwd{h}m']=round((b['c']/a['c']-1)*100,3)
  out['rows'].append(row)
 for sym in syms:
  for h in [15,30,60,240]:
   vals=[r.get(f'{sym}_fwd{h}m') for r in out['rows'] if r.get(f'{sym}_fwd{h}m') is not None]
   out[f'{sym}_fwd{h}m']=stats(vals)
 return out

if __name__=='__main__':
 print(json.dumps(analyze(),indent=1))
