"""Feature-outcome analyzer — converts labeled rows into measured feature usefulness.
Does not claim learning until sample size and out-of-sample stability exist."""
import json, math, os, sys, time
from datetime import datetime, timezone

BASE = '03_MARKET_INTELLIGENCE/timeseries'
INP = f'{BASE}/feature-labels.jsonl'
OUT = '03_MARKET_INTELLIGENCE/feature-analysis-latest.md'
LOCK_PATH = f'{BASE}/feature-analyzer.lock'

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.write(b'0')
    _lock.flush()
    _lock.seek(0)
    try:
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass


def corr(xs, ys):
    n = len(xs)
    if n < 4: return None
    mx, my = sum(xs)/n, sum(ys)/n
    vx = sum((x-mx)**2 for x in xs); vy = sum((y-my)**2 for y in ys)
    if vx == 0 or vy == 0: return None
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys)) / math.sqrt(vx*vy)


def analyze():
    try:
        rows = [json.loads(l) for l in open(INP) if l.strip()]
    except Exception:
        rows = []
    ts = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    if len(rows) < 10:
        txt = f'# FEATURE ANALYSIS — {ts}\n\nOnly {len(rows)} labeled rows. No inference yet; collecting outcome-labeled data.\n'
        open(OUT,'w',encoding='utf-8').write(txt)
        print('feature analysis insufficient rows', len(rows), flush=True)
        return
    keys = sorted({k for r in rows for k,v in r.get('features',{}).items() if isinstance(v,(int,float))})
    lines = [f'# FEATURE ANALYSIS — {ts}', f'labeled rows: {len(rows)}', '']
    for horizon in ['fwd_1h','fwd_4h','fwd_24h']:
        scored = []
        for k in keys:
            pairs = [(r['features'].get(k), r.get(horizon)) for r in rows if isinstance(r.get('features',{}).get(k),(int,float)) and isinstance(r.get(horizon),(int,float))]
            xs=[a for a,b in pairs]; ys=[b for a,b in pairs]
            c=corr(xs,ys)
            if c is not None: scored.append((abs(c),c,k,len(xs)))
        lines.append(f'## {horizon} univariate correlations')
        for a,c,k,n in sorted(scored, reverse=True)[:20]:
            lines.append(f'- {k}: r={c:+.3f} n={n}')
        lines.append('')
    open(OUT,'w',encoding='utf-8').write('\n'.join(lines))
    print('feature analysis rows', len(rows), flush=True)


def main():
    while True:
        try: analyze()
        except Exception as e: print('feature analyzer err', repr(e), flush=True)
        time.sleep(3600)


if __name__ == '__main__':
    main()
