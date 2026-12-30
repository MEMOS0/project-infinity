"""P-028 scorer — compare pool-weighted alpha basket vs TAO spot at 22:50 UTC Dec-28."""
import json,sys
sys.path.insert(0,'tools')
from candle_cache import hist

def score():
 base=json.load(open('12_PREDICTIONS/Active_Predictions/p028-baseline-snapshot.json'))
 rows=open('03_MARKET_INTELLIGENCE/timeseries/tao-alpha-index.jsonl').read().strip().splitlines()
 cur=json.loads(rows[-1])
 bc=base['constituents'];cc=cur['constituents']
 # weighted return using baseline pool weights
 num=0;den=0;used=0
 for n,b in bc.items():
  if n in cc and b['price'] and cc[n]['price']:
   r=(cc[n]['price']/b['price']-1)
   num+=r*b['pool'];den+=b['pool'];used+=1
 alpha_ret=num/den*100 if den else None
 # TAO spot return from 181.76 baseline
 cm=hist('TAO','1m',pages=2,max_age_sec=300)
 tcur=cm[sorted(cm)[-1]]['c']
 tao_ret=(tcur/181.76-1)*100
 return {'alpha_weighted_ret_pct':alpha_ret,'tao_ret_pct':tao_ret,'used':used,'n_base':len(bc),'alpha_wins':alpha_ret>tao_ret if alpha_ret is not None else None,'cur_ts':cur['ts'],'tao_now':tcur}

if __name__=='__main__':
 print(json.dumps(score(),indent=1))
