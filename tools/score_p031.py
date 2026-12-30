"""P-031 scorer: |BTC 19:00->21:00 UTC move| vs 1.133% threshold."""
import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
pre=json.load(open('03_MARKET_INTELLIGENCE/fomc-preevent-refs.json'))['refs']
btc_pre=pre['BTC']  # 48402.6 measured 18:53 — close to 19:00 ref
# better: use exact 19:00 candle open
h=candles('BTC','1h',4)
c19=[c for c in h if datetime.datetime.utcfromtimestamp(c['ts']/1000).strftime('%H:%M')=='19:00']
now=candles('BTC','1m',2)[-1]['c']
ref=c19[0]['o'] if c19 else btc_pre
move=(now/ref-1)*100
# also max excursion
m=candles('BTC','1m',130)
post=[c for c in m if c['ts']>=c19[0]['ts']] if c19 else m
maxup=(max(c['h'] for c in post)/ref-1)*100
maxdn=(min(c['l'] for c in post)/ref-1)*100
print('P-031 scoring at', datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S'))
print('ref 19:00 open:', ref, '| now:', now, '| move:', round(move,3),'%')
print('max up excursion:', round(maxup,3),'% | max down:', round(maxdn,3),'%')
print('threshold 1.133% | verdict:', 'HIT' if abs(move)>1.133 else 'MISS', '(by close-move spec)')
res={'ts':datetime.datetime.now(datetime.UTC).isoformat(),'ref':ref,'final':now,'move_pct':round(move,4),'maxup':round(maxup,3),'maxdn':round(maxdn,3),'threshold':1.133,'verdict':'HIT' if abs(move)>1.133 else 'MISS'}
json.dump(res, open('12_PREDICTIONS/p031-score.json','w'))
print('saved to 12_PREDICTIONS/p031-score.json')
