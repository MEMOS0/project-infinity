# momentum-persistence forward validation — snapshot top/bottom quintile by momentum composite every 4h
# scoring: compare quintile forward returns vs each other, BTC-adjusted. Pre-registered in H-momentum-persistence-forward.md
import json,os,time,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','mompersist-quintiles.jsonl')
UNI=['ETH','SOL','XRP','DOGE','ADA','NEAR','TAO','STRK','ZEC','PEPE','DOT','SUI','ALGO','LINK','AVAX','LTC','ATOM','UNI','XLM','FIL']
def snapshot():
 rows=[]
 btc=candles('BTC','1h',26)
 btc24=(btc[-1]['c']/btc[0]['c']-1)
 for s in UNI:
  try:
   c=candles(s,'1h',26)
   r24=(c[-1]['c']/c[0]['c']-1)
   hi=max(x['h'] for x in c[:-1]);lo=min(x['l'] for x in c[:-1])
   px=c[-1]['c']
   rows.append({'sym':s,'rel24':r24-btc24,'hi_dist':px/hi-1,'lo_dist':px/lo-1,'px':px})
  except:pass
 for r in rows:
  r['mom']=r['rel24']*0.5+r['lo_dist']*0.3+r['hi_dist']*0.2  # composite per registered families
 rows.sort(key=lambda x:-x['mom'])
 n=len(rows);q=max(1,n//5)
 row={'ts':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
  'top':[r['sym'] for r in rows[:q]],'bottom':[r['sym'] for r in rows[-q:]],
  'pxmap':{r['sym']:r['px'] for r in rows},'btc':candles('BTC','1m',2)[-1]['c']}
 with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
 print('snapshot top',row['top'],'bottom',row['bottom'])
if __name__=='__main__':snapshot()
