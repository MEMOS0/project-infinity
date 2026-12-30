"""Capture precise state snapshots around FOMC minutes. Run with arg label."""
import sys, json, datetime
sys.path.insert(0,'tools')
from scan import candles

label = sys.argv[1] if len(sys.argv)>1 else 'snap'
now = datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%d %H:%M:%S')
snap = {'ts': now, 'label': label, 'prices': {}, 'hour_marks': {}}
for s in ['BTC','ETH','SOL','TAO','STRK','ZEC','NEAR','ALGO','ADA','DOT']:
    try:
        snap['prices'][s] = candles(s,'1m',2)[-1]['c']
    except Exception as e:
        snap['prices'][s] = None
# derivatives
try:
    rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/derivatives.jsonl')]
    r=rows[-1]
    snap['derivatives_ts']=r.get('ts')
    snap['funding']={s: r.get(s,{}).get('funding_bp_per8h') for s in ['BTC','TAO','STRK','ZEC','SOL']}
    snap['premium']={s: r.get(s,{}).get('premium_bp') for s in ['BTC','TAO','STRK','ZEC','SOL']}
except Exception as e:
    snap['derivatives_error']=str(e)[:100]
with open('03_MARKET_INTELLIGENCE/event-snapshots.jsonl','a') as f:
    f.write(json.dumps(snap)+'\n')
print(label, 'captured at', now, '| BTC', snap['prices'].get('BTC'), 'TAO', snap['prices'].get('TAO'))
