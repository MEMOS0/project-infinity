"""Log ALL violence prints (|r1| >= 1.5% on completed hourly, both directions since Dec-31) with gate context,
for forward outcome measurement — whether they qualified for entry or not.
This measures whether entry conditions are protective or costly."""
import json, os, sys, time, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'violence-prints.jsonl')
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
            for comp in c1h[-8:-1]:  # recent completed candles
                r1 = (comp['c'] / comp['o'] - 1) * 100
                if abs(r1) < 1.5:
                    continue
                key = (s, comp['ts'])
                if key in done:
                    continue
                # context at that candle
                idx = c1h.index(comp)
                if idx >= 24:
                    r24 = (comp['c'] / c1h[idx - 24]['c'] - 1) * 100
                else:
                    r24 = None
                vols = [c.get('vol', 0) for c in c1h[max(0,idx-40):idx]]
                vz = None
                if len(vols) > 10:
                    m = statistics.mean(vols)
                    sd = statistics.stdev(vols)
                    vz = round((comp.get('vol', 0) - m) / sd, 2) if sd else 0
                qualifies_pt14 = (r24 is not None and r24 < -5 and vz and vz > 1 and r1 < -1 and r1<0)
                qualifies_pt15 = (r24 is not None and r24 <= -6 and r1 <= -2)
                funding_ctx = {}
                try:
                    deriv_path = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'derivatives.jsonl')
                    drows = [json.loads(x) for x in open(deriv_path, encoding='utf-8', errors='replace') if x.strip()]
                    if drows:
                        dd = drows[-1].get(s, {})
                        funding_ctx = {
                            'funding_bp8': dd.get('funding_bp_per8h'),
                            'premium_bp': dd.get('premium_bp'),
                            'oi_usd': dd.get('oi_usd'),
                        }
                except Exception:
                    funding_ctx = {}
                row = {
                    'ts': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
                    'sym': s, 'candle_ts': comp['ts'],
                    'candle_time': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(comp['ts'] // 1000)),
                    'r1': round(r1, 2), 'r24': round(r24, 2) if r24 is not None else None,
                    'vz': vz, 'close': comp['c'],
                    'direction': 'up' if r1>0 else 'down',
                    'qualifies_pt14': bool(qualifies_pt14), 'qualifies_pt15': bool(qualifies_pt15),
                    **funding_ctx,
                }
                with open(OUT, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(row) + '\n')
                wrote += 1
        except Exception:
            pass
    print('wrote', wrote, 'violence prints')

if __name__ == '__main__':
    run()
