"""Priced-in catalyst check.
Usage: python tools/priced_in_check.py SYM [days_before_event]
Compares pre-event relative performance vs BTC, volume/funding proxies, and outputs a required label. This is a gate, not proof of edge.
"""
import sys, json, requests
sys.path.insert(0, 'tools')
from scan import candles


def ret(sym, hours):
    cs = [c for c in candles(sym, '1H', min(300, hours + 8)) if c.get('confirm', 1) == 1]
    if len(cs) < hours + 1:
        return None
    return cs[-1]['c'] / cs[-1 - hours]['c'] - 1


def funding(sym):
    try:
        d = requests.get(f'https://www.okx.com/api/v5/public/funding-rate?instId={sym}-USDT-SWAP', timeout=10).json().get('data', [])
        return float(d[0]['fundingRate']) * 1e4 if d else None
    except Exception:
        return None


def check(sym):
    out = {'sym': sym}
    for h, key in [(24, '1d'), (72, '3d'), (168, '7d')]:
        a = ret(sym, h)
        b = ret('BTC', h)
        out[f'rel_vs_btc_{key}_pct'] = round((a - b) * 100, 3) if a is not None and b is not None else None
        out[f'asset_{key}_pct'] = round(a * 100, 3) if a is not None else None
    out['funding_bp'] = funding(sym)
    rel7 = out.get('rel_vs_btc_7d_pct') or 0
    rel3 = out.get('rel_vs_btc_3d_pct') or 0
    fund = out.get('funding_bp') or 0
    if rel7 >= 15 or rel3 >= 8 or (rel7 >= 8 and fund > 0.5):
        label = 'largely priced'
    elif rel7 >= 5 or rel3 >= 2.5:
        label = 'partially priced'
    elif rel7 <= -5:
        label = 'unpriced-or-contrarian'
    else:
        label = 'uncertain / weakly priced'
    out['priced_in_label'] = label
    out['manual_required'] = 'check media coverage, event certainty, volume expansion, and whether positive news stopped moving price'
    return out


if __name__ == '__main__':
    print(json.dumps(check(sys.argv[1]), indent=1))
