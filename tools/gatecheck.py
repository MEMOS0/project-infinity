"""Quick all-gate violence evaluation for the 15-coin universe."""
import sys, os, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

UNI = ['ETH','SOL','XRP','DOGE','ADA','NEAR','TAO','STRK','ZEC','PEPE','DOT','SUI','ALGO','LINK','AVAX']

def evaluate():
    out = []
    for s in UNI:
        try:
            c1h = candles(s, '1h', 50)
            comp = c1h[-2]
            r1 = (comp['c'] / comp['o'] - 1) * 100
            if len(c1h) >= 25:
                r24 = (comp['c'] / c1h[-25]['c'] - 1) * 100
            else:
                r24 = 0
            vols = [c.get('vol', 0) for c in c1h[:-2]]
            if len(vols) > 10:
                m = statistics.mean(vols)
                sd = statistics.stdev(vols)
                vz = (comp.get('vol', 0) - m) / sd if sd else 0
            else:
                vz = 0
            # live current hour too
            cur = c1h[-1]
            rc = (cur['c'] / cur['o'] - 1) * 100
            gates = {
                'violence': r1 <= -1.5,
                'deep24': r24 <= -4,
                'volume': vz >= 2.0,
            }
            score = sum(gates.values())
            if r1 <= -1.0 or rc <= -1.0 or score >= 1:
                out.append((s, round(r1, 2), round(rc, 2), round(r24, 2), round(vz, 1), gates, score))
        except Exception:
            pass
    return out

if __name__ == '__main__':
    rows = evaluate()
    if not rows:
        print('no near-violence candidates')
    for r in sorted(rows, key=lambda x: -x[-1]):
        print(r[0], 'r1h', r[1], 'cur', r[2], 'r24', r[3], 'vz', r[4], 'gates', r[5], 'score', r[6])
