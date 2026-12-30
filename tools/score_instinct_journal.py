"""Score instinct journal entries at +24h. Semi-automated: resolution spec written manually per call at scoring time (free-form text), mechanical price checks via candles. Output feeds calibration curve: conf bucket vs hit rate."""
import sys, json
sys.path.insert(0, 'tools')
from scan import candles

J = '03_MARKET_INTELLIGENCE/timeseries/instinct-journal.jsonl'
SCORES = '03_MARKET_INTELLIGENCE/timeseries/instinct-scores.jsonl'

def check(spec):
    """spec: dict(symbol, direction('touch_above'|'touch_below'|'close_above'|'close_below'), threshold, hours)"""
    cs = candles(spec['symbol'], '1h', spec.get('hours', 48) + 2)
    window = cs[-(spec.get('hours', 24)):]
    thr = spec['threshold']
    d = spec['direction']
    if d == 'touch_above':
        return any(c['h'] >= thr for c in window)
    if d == 'touch_below':
        return any(c['l'] <= thr for c in window)
    if d == 'close_above':
        return any(c['c'] >= thr for c in window)
    if d == 'close_below':
        return any(c['c'] <= thr for c in window)
    raise ValueError(d)

if __name__ == '__main__':
    rows = [json.loads(l) for l in open(J) if l.strip()]
    print('entries:', len(rows), '| total calls:', sum(len(r.get('instincts', [])) for r in rows))
