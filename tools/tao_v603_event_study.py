"""One-shot v603 event-study compiler — run after 00:05 UTC Dec-28."""
import json,sys,datetime
sys.path.insert(0,'tools')
from candle_cache import hist

def ret(cm,t0,t1):
 if t0 in cm and t1 in cm:return (cm[t1]['c']/cm[t0]['c']-1)*100
 return None

def run():
 t_act=int(datetime.datetime(2026,12,27,20,5,tzinfo=datetime.timezone.utc).timestamp()*1000)
 t_end=int(datetime.datetime(2026,12,28,0,5,tzinfo=datetime.timezone.utc).timestamp()*1000)
 out={'compiled_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 for s in ('TAO','BTC','ETH','ZEC','NEAR','ALGO','SUI'):
  cm=hist(s,'1m',pages=2,max_age_sec=300)
  # minute keys: find nearest within 2min
  def nearest(tm):
   ks=[k for k in cm if abs(k-tm)<=120000]
   return min(ks,key=lambda k:abs(k-tm)) if ks else None
  k0,k1=nearest(t_act),nearest(t_end)
  if k0 and k1:out[s]={'activation_px':cm[k0]['c'],'end_px':cm[k1]['c'],'ret_pct':round((cm[k1]['c']/cm[k0]['c']-1)*100,3)}
 if 'TAO' in out and 'BTC' in out:
  out['tao_minus_btc_pp']=round(out['TAO']['ret_pct']-out['BTC']['ret_pct'],3)
 # attach latest flow regime measurements
 try:
  fl=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/tao-credited-flow.jsonl')]
  out['credited_flow_latest']={'ts':fl[-1]['ts'],'agg':fl[-1]['agg_credited_tao'],'n_positive':fl[-1]['n_positive']}
 except Exception as e:out['credited_flow_latest']='err '+repr(e)
 try:
  fs=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/tao-flow-state.jsonl')]
  out['emission_per_day_latest']=fs[-1]['total_tao_in_emission_per_day']
  out['emission_per_day_first']=fs[0]['total_tao_in_emission_per_day']
 except Exception as e:out['emission']='err '+repr(e)
 json.dump(out,open('02_RESEARCH/tao-v603-event-study-4h.json','w'),indent=1)
 print(json.dumps(out,indent=1))

if __name__=='__main__':run()
