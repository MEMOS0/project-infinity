"""Forward measurement for H-CATSQZ catalyst-squeeze hypothesis.
Registry-driven: scheduled catalysts listed in catalyst-registry.json.
Every hour: for each catalyst within T-72h..T+72h, record funding/bleed/expectation triple + xs outcome marks.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

BASE = '03_MARKET_INTELLIGENCE/timeseries'
REG = '08_EXPERIMENTS/catalyst-registry.json'
OUT = f'{BASE}/catalyst-squeeze-measurements.jsonl'
os.makedirs(BASE, exist_ok=True)

def now():
    return time.time()

def load_reg():
    if not os.path.exists(REG):
        return {'catalysts': []}
    return json.load(open(REG))

def funding_bp8(sym):
    try:
        lines = open(f'{BASE}/derivatives.jsonl', encoding='utf-8', errors='replace').readlines()
        for l in reversed(lines[-20:]):
            try:
                row = json.loads(l)
                if sym in row and isinstance(row[sym], dict):
                    return row[sym].get('funding_bp_per8h', row[sym].get('funding_bp'))
            except Exception:
                pass
    except Exception:
        pass
    return None

def measure(cat):
    sym = cat['symbol']
    tev = cat['event_unix']
    t = now()
    rel_h = (t - tev) / 3600.0
    try:
        cur = candles(sym, '1m', 2)[-1]['c']
    except Exception:
        return None
    # bleed: 72h return pre-event
    try:
        c4 = candles(sym, '4h', 24)
        ref = None
        for c in reversed(c4):
            if c['ts'] / 1000 <= tev - 72 * 3600 + 4 * 3600:
                ref = c['c']
        c_pre = None
        for c in c4:
            if c['ts'] / 1000 <= tev:
                c_pre = c['c']
        bleed72 = (c_pre / ref - 1) * 100 if ref and c_pre else None
    except Exception:
        bleed72 = None
    # xs vs btc since event (if post)
    xs = None
    if rel_h > 0:
        try:
            bev = None
            bcur = candles('BTC', '1m', 2)[-1]['c']
            b4 = candles('BTC', '4h', 24)
            sev = None
            s4 = candles(sym, '4h', 24)
            for c in reversed(b4):
                if c['ts'] / 1000 <= tev:
                    bev = c['c']; break
            for c in reversed(s4):
                if c['ts'] / 1000 <= tev:
                    sev = c['c']; break
            if bev and sev:
                xs = ((cur / sev - 1) - (bcur / bev - 1)) * 100
        except Exception:
            pass
    return {
        'ts': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
        'unix': t, 'id': cat['id'], 'symbol': sym,
        'rel_h': round(rel_h, 2), 'price': cur,
        'bleed72_pre': bleed72,
        'funding_bp8': funding_bp8(sym),
        'xs_since_event': xs,
        'expectation': cat.get('expectation')
    }

def main():
    reg = load_reg()
    rows = []
    t = now()
    for cat in reg.get('catalysts', []):
        tev = cat['event_unix']
        if -72 * 3600 <= t - tev <= 72 * 3600 or t < tev:
            m = measure(cat)
            if m:
                rows.append(m)
    if rows:
        with open(OUT, 'a', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')
        print('measured', len(rows))
    else:
        print('no active catalysts')

if __name__ == '__main__':
    main()
