"""20:00 UTC close measurement batch."""
import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
now=datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
print(now, '=== 20:00 close batch ===')
print('--- 19-20h candle violence scan ---')
for s in ['BTC','ETH','SOL','TAO','STRK','ZEC','NEAR','ALGO','ADA','DOT']:
    h=candles(s,'1h',3)
    c=h[-2] if len(h)>1 else h[-1]
    r=(c['c']/c['o']-1)*100
    flag=''
    if r<-1.5: flag='VIOLENCE'
    elif r>1.5: flag='UPVIOLENCE'
    print(' ', s, round(r,2),'%', flag)
print('--- TAO post-exit +1h ---')
tao=candles('TAO','1m',2)[-1]['c']
print(' TAO', tao, 'since exit 152.87:', round((tao/152.87-1)*100,2),'%')
print('--- tape state ---')
print(' BTC', candles('BTC','1m',2)[-1]['c'], '| STRK print h3.9:', round((candles('STRK','1m',2)[-1]['c']/0.07123-1)*100,2),'%')
