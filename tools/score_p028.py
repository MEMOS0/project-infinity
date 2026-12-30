# P-028 mechanical scoring — run after 22:52 UTC Dec-28
import sys,json,datetime
sys.path.insert(0,'tools')
from scan import candles
base=json.load(open('12_PREDICTIONS/Active_Predictions/p028-baseline-snapshot.json'))
ls=open('03_MARKET_INTELLIGENCE/timeseries/tao-alpha-index.jsonl').readlines()
last=json.loads(ls[-1])
idx_ret=(last['index_price_weighted']/base['index_price_weighted']-1)*100
tao_now=candles('TAO','1m',2)[-1]['c']
# TAO baseline: use first jsonl row's tao reference if recorded else 184.94
tao_ref=base.get('tao_spot') or 184.94
tao_ret=(tao_now/tao_ref-1)*100
hit=idx_ret>tao_ret
print('idx',round(idx_ret,2),'tao',round(tao_ret,2),'HIT' if hit else 'MISS')
sc={"id":"P-028","scored_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"hit":hit,
    "idx_pct":round(idx_ret,2),"tao_pct":round(tao_ret,2),"divergence_pp":round(idx_ret-tao_ret,2),
    "note":"pool-weighted subnet alpha index vs TAO spot over 24h post-v603-FlowK activation"}
json.dump(sc,open('12_PREDICTIONS/Scored_Predictions/P-028.json','w'),indent=1)
print('saved')
