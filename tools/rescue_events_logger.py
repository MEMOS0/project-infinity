"""Log rescue-events: hourly candles where intrahour violence (low excursion >= 1.5% below open)
FAILED to complete as a down-print (close recovered above -1.5%), in strong assets (r24 > 0).
Forward outcome measurement validates the rescue-pool edge candidate (Dec-31 discovery:
backward n=7 mean +4.85 fwd4h, 7/7 positive — needs forward confirmation)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'rescue-events.jsonl')
UNI = ['ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI','FIL','ATOM','XLM','LTC']

def load_done():
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8', errors='replace'):
            try:
                d = json.loads(l)
                done.add((d['sym'], d['candle_ts']))
            except Exception:
                pass
    return done

def run():
    done = load_done()
    wrote = 0
    for s in UNI:
        try:
            c1h = candles(s, '1h', 50)
            for comp in c1h[-8:-1]:
                key = (s, comp['ts'])
                if key in done:
                    continue
                idx = c1h.index(comp)
                rng_lo = (1 - comp['l'] / comp['o']) * 100
                close_r = (comp['c'] / comp['o'] - 1) * 100
                if idx >= 24:
                    r24 = (comp['c'] / c1h[idx - 24]['c'] - 1) * 100
                else:
                    continue
                # rescue definition: violent dip excursion, failed to close violent, asset in strength
                if rng_lo >= 1.5 and close_r > -1.5 and r24 > 0:
                    row = {
                        'ts': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
                        'sym': s, 'candle_ts': comp['ts'],
                        'candle_time': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(comp['ts'] // 1000)),
                        'excursion': round(rng_lo, 2), 'close_r': round(close_r, 2),
                        'r24': round(r24, 2), 'close': comp['c'],
                    }
                    with open(OUT, 'a', encoding='utf-8') as f:
                        f.write(json.dumps(row) + '\n')
                    wrote += 1
        except Exception:
            pass
    print('wrote', wrote, 'rescue events')

if __name__ == '__main__':
    run()
