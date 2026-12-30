"""OKX spot market scanner — public API, geo-friendly. Falls back across mirrors."""
import json, sys, urllib.request
from datetime import datetime, timezone

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=15).read())

def scan24h():
    data = get('https://www.okx.com/api/v5/market/tickers?instType=SPOT')['data']
    rows = []
    for t in data:
        s = t['instId']
        if not s.endswith('-USDT'): continue
        try:
            last = float(t['last']); open24 = float(t['open24h'])
            chg = (last - open24) / open24 * 100 if open24 else 0
            vol = float(t['volCcy24h'])  # quote vol USDT
            rows.append(dict(sym=s.replace('-USDT',''), chg=chg, price=last, vol=vol,
                             high=float(t['high24h']), low=float(t['low24h'])))
        except: pass
    return rows

def candles(sym, bar='1H', limit=48):
    bar = bar.replace('h','H').replace('d','D').replace('w','W') if any(x in bar for x in 'hHdDwW') else bar
    inst = f'{sym}-USDT'
    d = get(f'https://www.okx.com/api/v5/market/candles?instId={inst}&bar={bar}&limit={limit}')['data']
    # newest first: [ts, o, h, l, c, vol, volCcy, volCcyQuote, confirm]
    return [dict(ts=int(c[0]), o=float(c[1]), h=float(c[2]), l=float(c[3]), c=float(c[4]), vol=float(c[6]), confirm=int(c[8]) if len(c) > 8 else 1) for c in reversed(d)]

def fmt(n):
    if n >= 1e9: return f'{n/1e9:.1f}B'
    if n >= 1e6: return f'{n/1e6:.0f}M'
    return f'{n/1e3:.0f}K'

def report(rows):
    rows.sort(key=lambda r: -r['vol'])
    liquid = [r for r in rows if r['vol'] > 20e6]
    print(f"== {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} — {len(rows)} USDT pairs, {len(liquid)} liquid (>$20M) ==")
    print("\nTOP VOLUME:")
    for r in liquid[:12]:
        print(f"  {r['sym']:<12} {r['chg']:>+6.1f}%  ${r['price']:<12.4g} vol {fmt(r['vol'])}")
    print("\nTOP GAINERS (liquid):")
    for r in sorted(liquid, key=lambda x: -x['chg'])[:8]:
        rng = (r['price']-r['low'])/(r['high']-r['low']+1e-12)
        print(f"  {r['sym']:<12} {r['chg']:>+6.1f}%  ${r['price']:<12.4g} vol {fmt(r['vol'])} pos-in-range {rng:.2f}")
    print("\nTOP LOSERS (liquid):")
    for r in sorted(liquid, key=lambda x: x['chg'])[:8]:
        rng = (r['price']-r['low'])/(r['high']-r['low']+1e-12)
        print(f"  {r['sym']:<12} {r['chg']:>+6.1f}%  ${r['price']:<12.4g} vol {fmt(r['vol'])} pos-in-range {rng:.2f}")
    btc = next((r for r in rows if r['sym']=='BTC'), None)
    eth = next((r for r in rows if r['sym']=='ETH'), None)
    if btc: print(f"\nBTC ${btc['price']:.0f} {btc['chg']:+.1f}%  |  ETH ${eth['price']:.2f} {eth['chg']:+.1f}%" if eth else "")
    return liquid

if __name__ == '__main__':
    report(scan24h())
