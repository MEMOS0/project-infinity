"""Regime detection daemon — labels market state every 30min.
Dimensions: BTC trend (28d/7d), volatility state, cross-asset dispersion, breadth, leadership concentration."""
import json,os,sys,time,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scan import candles
from candle_cache import hist
DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(DIR,'03_MARKET_INTELLIGENCE','timeseries','regime-state.jsonl')
UNI=['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI']
def now():return datetime.datetime.now(datetime.timezone.utc)
def cycle():
 row={'ts':now().isoformat()}
 try:
  btch=hist('BTC','1h',pages=5,max_age_sec=1800);_ks=sorted(btch);btc=[btch[k]['c'] for k in _ks]
  if len(btc)>=170:
   c=btc[-1]
   row['btc_px']=c
   row['btc_ret7d']=round((c/btc[-169]-1)*100,2)
   row['btc_ret28d']=round((c/btc[-673]-1)*100,2) if len(btc)>674 else None
   row['factor_regime_favorable']=(row['btc_ret28d'] is not None and row['btc_ret28d']<0)
   row['btc_ret24h']=round((c/btc[-25]-1)*100,2)
   # realized vol 24h vs 7d
   import statistics as st
   r24=[(btc[i]/btc[i-1]-1)*100 for i in range(len(btc)-24,len(btc))]
   r7=[(btc[i]/btc[i-1]-1)*100 for i in range(len(btc)-168,len(btc))]
   row['btc_vol24h']=round(st.stdev(r24),3)
   row['btc_vol7d']=round(st.stdev(r7),3)
   row['vol_state']='high' if row['btc_vol24h']>1.5*row['btc_vol7d'] else 'low' if row['btc_vol24h']<0.6*row['btc_vol7d'] else 'normal'
   row['btc_trend']='up' if row['btc_ret7d']>3 else 'down' if row['btc_ret7d']<-3 else 'chop'
  alts=[]
  for s in UNI:
   try:
    cc=candles(s,'1h',26)
    if len(cc)>=25:alts.append((s,(cc[-1]['c']/cc[-25]['c']-1)*100))
   except:pass
  if alts:
   import statistics as st
   mr=st.mean([x[1] for x in alts])
   row['alt_mean_r24']=round(mr,2)
   row['dispersion_pp']=round(mr-row.get('btc_ret24h',0),2)
   row['breadth_pos']=round(100*sum(1 for x in alts if x[1]>0)/len(alts))
   ranked=sorted(alts,key=lambda x:-x[1])
   row['leader']=ranked[0][0];row['leader_r24']=round(ranked[0][1],2)
   row['laggard']=ranked[-1][0];row['laggard_r24']=round(ranked[-1][1],2)
   row['dispersion_state']='alt-isolated-bleed' if row['dispersion_pp']<-2 and row.get('btc_ret24h',0)>-1 else 'systemic-stress' if row.get('btc_ret24h',0)<-2 and mr<-2 else 'alt-strong' if row['dispersion_pp']>2 else 'mixed'
  with open(OUT,'a') as f:f.write(json.dumps(row)+'\n')
 except Exception as e:print('err',e)
if __name__=='__main__':
 print('regime detector start',now().isoformat())
 while True:
  try:cycle()
  except Exception as e:print('err',e)
  time.sleep(1800)
