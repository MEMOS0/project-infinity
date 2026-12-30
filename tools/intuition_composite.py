"""Intuition composite score daemon — proto-intuition backbone.
Computes per-asset composite hourly from validated factor inputs, logs continuously.
This is the seed of the emergent intuition system: composite state → forward outcomes → learned weights.
Weights initialized from measured effect sizes, to be updated ONLY by forward-validation evidence."""
import json,os,sys,time,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','intuition-composite.jsonl')
UNI=['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI','VVV']
def now():return datetime.datetime.now(datetime.timezone.utc)
def clamp(x,a,b):return max(a,min(b,x))
def cycle():
 row={'ts':now().isoformat(),'scores':{}}
 for s in UNI:
  try:
   c=candles(s,'1h',30)
   if len(c)<26:continue
   cur=c[-2]  # last confirmed
   c_now=cur['c'];c1=c[-3]['c'];c24=c[-26]['c']
   r1=(c_now/c1-1)*100;r24=(c_now/c24-1)*100
   vs=[x['vol'] for x in c[-22:-2]];mv=sum(vs)/len(vs) if vs else 1
   vz=(cur['vol']-mv)/mv if mv>0 else 0
   # composite v0.2: capitulation depth score + volume climax + momentum alignment
   cap_depth=clamp((-r24-2)/5,-1,2)  # r24 -2% → 0, -7% → +1, -12% → +2
   vol_climax=clamp(vz/2,-1,2)
   still_falling=clamp(-r1,-1,2)
   # weights from measured effect sizes (placeholder v0.1 — forward validation will adjust)
   # v0.2 structure fix: volume climax only counts when aligned with price decline (validated factor is conjunctive, not additive)
   vol_aligned=vol_climax if r1<0 else -0.3*vol_climax
   score=1.0*cap_depth+0.8*vol_aligned+0.6*still_falling
   row['scores'][s]={'score':round(score,2),'r24':round(r24,2),'vz':round(vz,2),'r1':round(r1,2),'px':c_now}
  except Exception as e:pass
 if row['scores']:
  ranked=sorted(row['scores'].items(),key=lambda x:-x[1]['score'])
  row['top']=ranked[0][0];row['top_score']=ranked[0][1]['score']
  with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
if __name__=='__main__':
 print('intuition composite start',now().isoformat())
 while True:
  try:cycle()
  except Exception as e:print('err',e)
  time.sleep(600)
