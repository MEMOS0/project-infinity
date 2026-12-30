"""Immediate post-minutes reaction measurement."""
import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles
pre=json.load(open('03_MARKET_INTELLIGENCE/fomc-preevent-refs.json'))['refs']
label=sys.argv[1] if len(sys.argv)>1 else 'reaction'
now=datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
out={'ts':now,'label':label,'moves':{}}
for s in pre:
    cur=candles(s,'1m',2)[-1]['c']
    out['moves'][s]=round((cur/pre[s]-1)*100,2)
# volume on BTC last 3 minutes
m=candles('BTC','1m',4)
out['btc_1m_vols']=[round(c['vol'],0) for c in m[-3:]]
avg=sum(c['vol'] for c in candles('BTC','1m',30)[:-5])/25
out['vol_multiple']=round(max(out['btc_1m_vols'])/max(avg,1),1)
print(now,label,'BTC',out['moves']['BTC'],'% vol x'+str(out['vol_multiple']))
print('moves:',out['moves'])
with open('03_MARKET_INTELLIGENCE/timeseries/fomc-reaction.jsonl','a') as f:
    f.write(json.dumps(out)+'\n')
