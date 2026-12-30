"""One-shot hourly close brief: stress test, gates, key states. Run at each UTC hour close."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

def hr1(s):
    c = candles(s, '1h', 3)
    closed = c[-2]  # last CLOSED hour
    return (closed['c']/closed['o']-1)*100, closed['c']

q = ['ZEC','ALGO','NEAR','TAO','STRK']
rest = ['ETH','SOL','XRP','DOGE','ADA','PEPE','DOT','SUI','LINK','AVAX']
qm = sum(hr1(s)[0] for s in q)/len(q)
rm = sum(hr1(s)[0] for s in rest)/len(rest)
print('CLOSED hour: quantum', round(qm,2), 'rest', round(rm,2), 'spread', round(qm-rm,2),'pp')
btc = candles('BTC','1m',2)[-1]['c']
eth = candles('ETH','1m',2)[-1]['c']
strk = candles('STRK','1m',2)[-1]['c']
print('BTC', round(btc), 'ETH', round(eth,1), 'STRK', strk)
e=candles('ETH','1h',2);b=candles('BTC','1h',2)
print('ETH/BTC ratio', round(e[-1]['c']/b[-1]['c'],5))
# distance markers
print('BTC dist to 47608 (P-034):', round((btc/47608-1)*100,2),'%')
near = candles('NEAR','1m',2)[-1]['c']
print('NEAR dist to 2.31 (P-006):', round((near/2.31-1)*100,2),'% cur', round(near,3))
