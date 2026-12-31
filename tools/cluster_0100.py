import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
out={'ts':datetime.datetime.now(datetime.UTC).isoformat()}
s=candles('STRK','1m',2)[-1]['c']
out['strk_p1_h8'] = round((s/0.07123-1)*100,2)   # print1 close 16-17h
out['strk_p2_h3'] = round((s/0.07108-1)*100,2)   # print2 close 21-22h
a=candles('ALGO','1m',2)[-1]['c']
out['algo_p1_h6'] = round((a/0.11638-1)*100,2)   # 19-20h print close
out['algo_p2_h3'] = round((a/0.11491-1)*100,2)   # 21-22h print close
n=candles('NEAR','1m',2)[-1]['c']
out['near_upviol_h6'] = round((n/2.537-1)*100,2) # print close 2.537
t=candles('TAO','1m',2)[-1]['c']
out['tao_postexit_6h'] = round((t/152.87-1)*100,2)
out['tao_now']=t
out['btc']=candles('BTC','1m',2)[-1]['c']
print(json.dumps(out))
with open('03_MARKET_INTELLIGENCE/timeseries/cluster-0100.jsonl','a') as f:
    f.write(json.dumps(out)+'\n')
