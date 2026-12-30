"""Labels rejected opportunities after the decision.
Measures whether 'no trade' decisions were right or expensive."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles

REG = '10_DECISIONS/rejected-opportunities.jsonl'
OUT = '10_DECISIONS/rejected-opportunity-outcomes.jsonl'


def parse_ts(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()


def cycle():
    if not os.path.exists(REG):
        return
    rows = []
    seen = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            try:
                d = json.loads(l); seen.add((d['ts'], d['sym'], d['horizon']))
            except Exception: pass
    for l in open(REG):
        try: r = json.loads(l)
        except Exception: continue
        ts = parse_ts(r['ts']); now = time.time()
        for label, secs in [('1h', 3600), ('4h', 4*3600), ('24h', 24*3600)]:
            if now - ts < secs or (r['ts'], r['sym'], label) in seen:
                continue
            cs = candles(r['sym'], '1H', int(secs/3600)+3)
            after = [c for c in cs if c['ts']/1000 >= ts]
            if len(after) < max(1, int(secs/3600)):
                continue
            entry = r.get('counterfactual_entry_px') or r.get('price_at_decision') or after[0]['o']
            ix = min(int(secs/3600), len(after)-1)
            win = after[:ix+1]
            rec = {'label_ts': datetime.now(timezone.utc).isoformat(), 'ts': r['ts'], 'sym': r['sym'], 'horizon': label,
                   'decision': r.get('decision'), 'entry': entry, 'price': after[ix]['c'],
                   'return_pct': (after[ix]['c']/entry-1)*100,
                   'max_up_pct': (max(x['h'] for x in win)/entry-1)*100,
                   'max_down_pct': (min(x['l'] for x in win)/entry-1)*100,
                   'reason': r.get('reason'), 'entry_basis': r.get('entry_basis') or ('counterfactual_entry_px' if r.get('counterfactual_entry_px') else 'price_at_decision')}
            rows.append(rec)
    if rows:
        with open(OUT, 'a') as f:
            for r in rows: f.write(json.dumps(r)+'\n')
        print('labeled rejections', len(rows), flush=True)


if __name__ == '__main__':
    while True:
        try: cycle()
        except Exception as e: print('rejection tracker err', repr(e), flush=True)
        time.sleep(900)
