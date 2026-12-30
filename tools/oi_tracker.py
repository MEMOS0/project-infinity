"""OI/funding tracker — snapshots derivatives positioning over time for reset detection."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import get
from datetime import datetime, timezone

def snapshot():
    out = dict(ts=datetime.now(timezone.utc).isoformat())
    for sym in ['BTC','TAO','ZEC','NEAR']:
        try:
            fr = get(f'https://www.okx.com/api/v5/public/funding-rate?instId={sym}-USDT-SWAP')['data'][0]
            oi = get(f'https://www.okx.com/api/v5/public/open-interest?instId={sym}-USDT-SWAP')['data'][0]
            out[sym] = dict(funding=float(fr['fundingRate'])*100, oi_ccy=float(oi['oiCcy']))
        except Exception as e: out[sym] = dict(error=str(e)[:40])
    os.makedirs('03_MARKET_INTELLIGENCE/derivatives', exist_ok=True)
    with open('03_MARKET_INTELLIGENCE/derivatives/oi_snapshots.jsonl', 'a') as f:
        f.write(json.dumps(out) + '\n')
    for sym in ['TAO','ZEC','NEAR']:
        if sym in out and 'funding' in out[sym]:
            print(f"{sym}: funding {out[sym]['funding']:+.4f}% oi {out[sym]['oi_ccy']:,.0f}")

if __name__ == '__main__':
    snapshot()
