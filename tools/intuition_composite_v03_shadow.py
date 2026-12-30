"""Composite v0.3 shadow scorer — pre-registered parallel scoring, NO deployment.
cap_depth 1.0 + violence_r1 0.9 + vol_aligned 0.2 + regime_bonus 0.5 (BTC28d<-8).
Scores hourly alongside v0.2; outputs to intuition-composite-v03.jsonl for future arbitration."""
import json,os,sys,time,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
from candle_cache import hist
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','intuition-composite-v03.jsonl')
UNI=['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
def regime_bonus():
 try:
  b=hist('BTC','1h',pages=5,max_age_sec=1800)
  ks=sorted(b)
  if len(ks)<674:return 0
  r=(b[ks[-1]]['c']/b[ks[-673]]['c']-1)*100
  return 0.5 if r<-8 else (0.25 if r<0 else 0)
 except:return 0
def cycle():
 ts=datetime.datetime.now(datetime.timezone.utc).isoformat()
 scores={}
 rb=regime_bonus()
 for s in UNI:
  try:
   c=candles(s,'1h',30)
   if len(c)<26:continue
   cl=c[-2]
   c_now=c[-2]['c'];c_1=c[-3]['c'];c_24=c[-26]['c']
   r1=(c_now/c_1-1)*100;r24=(c_now/c_24-1)*100
   vs=[x['vol'] for x in c[-22:-2]];mv=sum(vs)/len(vs) if vs else 0
   vz=(cl['vol']-mv)/mv if mv>0 else 0
   cap_depth=max(0,min(-r24/8,1.5))
   violence=max(0,min(-r1/3,1.2)) if r1<0 else 0
   vol_al=(min(vz,2)/2) if r1<0 else -0.3*min(max(vz,0),2)/2
   sc=1.0*cap_depth+0.9*violence+0.2*vol_al+rb
   scores[s]={'score':round(sc,3),'r24':round(r24,2),'r1':round(r1,2),'vz':round(vz,2)}
  except:pass
 row={'ts':ts,'regime_bonus':rb,'scores':scores}
 open(OUT,'a',encoding='utf-8').write(json.dumps(row)+'\n')
 print('v03 scored',ts[:19],'n',len(scores))
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('err',e)
  time.sleep(300)
