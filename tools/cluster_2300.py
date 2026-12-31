import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
now=datetime.datetime.now(datetime.UTC).isoformat()
out={'ts':now}
# STRK print2 h1: print close 0.07108 (21:00-22:00 candle close)
s=candles('STRK','1m',2)[-1]['c']
out['strk_print2_h1']=round((s/0.07108-1)*100,2)
# ALGO print2 h1: print close 0.11491
a=candles('ALGO','1m',2)[-1]['c']
out['algo_print2_h1']=round((a/0.11491-1)*100,2)
# NEAR upviolence h4: print close ref — 19:00 candle close. fetch
nh=candles('NEAR','1h',8)
# candle labeled 19:00 close
ref19=None
for c in nh:
    import datetime as dt
    if dt.datetime.utcfromtimestamp(c['ts']/1000).hour==19:
        ref19=c['c']
n=candles('NEAR','1m',2)[-1]['c']
out['near_upviol_h4_vs_printclose']=round((n/ref19-1)*100,2) if ref19 else None
out['near_ref19close']=ref19
# TAO post-exit +4h: exit 152.87
t=candles('TAO','1m',2)[-1]['c']
out['tao_post_exit_4h']=round((t/152.87-1)*100,2)
out['tao_now']=t
# BTC context
out['btc']=candles('BTC','1m',2)[-1]['c']
print(json.dumps(out))
with open('03_MARKET_INTELLIGENCE/timeseries/cluster-2300.jsonl','a') as f:
    f.write(json.dumps(out)+'\n')
