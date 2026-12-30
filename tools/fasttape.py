"""Fast real-time tape read via ticker endpoint (0.3s lag vs minutes for candle closes)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import get

def tape(syms=('BTC','ZEC','STRK','NEAR','TAO','ALGO')):
    out = {}
    for s in syms:
        try:
            d = get(f'https://www.okx.com/api/v5/market/ticker?instId={s}-USDT')['data'][0]
            out[s] = float(d['last'])
        except Exception:
            out[s] = None
    return out

if __name__ == '__main__':
    t = tape()
    print(' '.join(f'{k} {v}' for k, v in t.items()))
