import time

from scan import get


def history(sym, bar='4H', pages=8):
    out = []
    after = ''
    for _ in range(pages):
        url = f'https://www.okx.com/api/v5/market/candles?instId={sym}-USDT&bar={bar}&limit=100'
        if after:
            url += '&after=' + after
        d = get(url)['data']
        if not d:
            break
        for c in d:
            out.append({
                'ts': int(c[0]), 'o': float(c[1]), 'h': float(c[2]), 'l': float(c[3]),
                'c': float(c[4]), 'vol': float(c[6]),
                'confirm': int(c[8]) if len(c) > 8 else 1,
            })
        after = str(min(x['ts'] for x in out) - 1)
        time.sleep(0.08)
    dd = {x['ts']: x for x in out}
    return [dd[k] for k in sorted(dd)]
