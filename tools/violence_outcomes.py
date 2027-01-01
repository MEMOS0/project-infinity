"""Reconstruct forward outcomes of logged violence prints at +4h/+12h/+24h.
Answers: are entry conditions protective or costly?
Compare qualifying (would-have-entered) vs non-qualifying prints."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'violence-prints.jsonl')
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'violence-print-outcomes.jsonl')

def price_at(sym, unix_ts):
    cs = candles(sym, '1h', 400)
    best = None; bd = 1e18
    for c in cs:
        d = abs(c['ts'] // 1000 - unix_ts)
        if d < bd: bd = d; best = c
    return best['c'] if bd < 5400 else None

def run():
    if not os.path.exists(SRC):
        print('no prints'); return
    def norm_key(sym, candle_ts, candle_time, mark):
        ct = str(candle_time or '').replace(' UTC', '').strip()
        return (sym, ct if ct else candle_ts, mark)

    done = set()
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8', errors='replace'):
            try:
                d = json.loads(l)
                done.add(norm_key(d.get('sym'), d.get('candle_ts'), d.get('candle_time'), d.get('mark_h')))
            except Exception:
                pass
    wrote = 0
    for l in open(SRC, encoding='utf-8', errors='replace'):
        try:
            p = json.loads(l)
        except Exception:
            continue
        ct = p['candle_ts'] // 1000
        for m in [1, 2, 4, 8, 12, 24, 48]:
            if time.time() - ct < m * 3600:
                continue
            key = norm_key(p['sym'], p.get('candle_ts'), p.get('candle_time'), m)
            if key in done:
                continue
            px = price_at(p['sym'], ct + m * 3600)
            b0 = price_at('BTC', ct)
            b1 = price_at('BTC', ct + m * 3600)
            if px is None or not b0 or not b1:
                continue
            raw = (px / p['close'] - 1) * 100
            xs = raw - ((b1 / b0 - 1) * 100)
            row = dict(p)
            row.update({'mark_h': m, 'mark_price': px, 'fwd_raw': round(raw, 2), 'fwd_xs': round(xs, 2),
                        'measured_at': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})
            with open(OUT, 'a', encoding='utf-8') as f:
                f.write(json.dumps(row) + '\n')
            wrote += 1
    print('wrote', wrote, 'outcomes')

if __name__ == '__main__':
    run()
