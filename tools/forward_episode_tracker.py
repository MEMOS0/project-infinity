"""Forward episode tracker — the promotion-gate scoreboard.
Groups forward violence prints into episodes (6h clustering), tracks h24/h48 xs outcomes,
counts independent positive episodes toward the 10-episode validation gate."""
import json, os, time
from datetime import datetime

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTCOMES = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'violence-print-outcomes.jsonl')
OUT = os.path.join(DIR, '02_RESEARCH', 'forward-validation-scoreboard.json')
FORWARD_START = '2027-01-01'  # episodes forming after the deep-history study are forward

def pts(s):
    return datetime.strptime(s, '%Y-%m-%d %H:%M UTC').timestamp()

def run():
    if not os.path.exists(OUTCOMES):
        print('no outcomes'); return
    rows = [json.loads(l) for l in open(OUTCOMES, encoding='utf-8', errors='replace')]
    # collect down-prints with candle_time after forward start
    prints = {}
    for r in rows:
        if r.get('direction') != 'down':
            continue
        key = (r['sym'], r['candle_time'])
        if r['candle_time'] < FORWARD_START:
            continue
        prints.setdefault(key, {})[r['mark_h']] = r
    evs = []
    for (sym, ct), marks in prints.items():
        entry = {'sym': sym, 'candle_time': ct, 'ts': pts(ct)}
        for h in (24, 48):
            if h in marks and marks[h].get('fwd_xs') is not None:
                entry[f'xs{h}'] = marks[h]['fwd_xs']
        evs.append(entry)
    evs.sort(key=lambda e: e['ts'])
    # cluster into episodes, 6h window
    clusters = []
    for e in evs:
        if clusters and e['ts'] - clusters[-1]['last_ts'] <= 6 * 3600:
            clusters[-1]['prints'].append(e)
            clusters[-1]['last_ts'] = e['ts']
        else:
            clusters.append({'start': e['candle_time'], 'prints': [e], 'last_ts': e['ts']})
    board = []
    pos24 = pos48 = decided24 = decided48 = 0
    for cl in clusters:
        xs24 = [p['xs24'] for p in cl['prints'] if 'xs24' in p]
        xs48 = [p['xs48'] for p in cl['prints'] if 'xs48' in p]
        row = {
            'episode_start': cl['start'],
            'n_prints': len(cl['prints']),
            'syms': sorted(set(p['sym'] for p in cl['prints'])),
        }
        # episode counts as DECIDED only when every print in the cluster has xs24
        # (partial coverage would decide episodes prematurely on the earliest prints)
        all24 = len(cl['prints']) > 0 and all('xs24' in p for p in cl['prints'])
        if xs24:
            row['mean_xs24'] = round(sum(xs24) / len(xs24), 2)
            row['coverage24'] = f"{len(xs24)}/{len(cl['prints'])}"
        if all24:
            decided24 += 1
            if row['mean_xs24'] > 0:
                pos24 += 1
        all48 = len(cl['prints']) > 0 and all('xs48' in p for p in cl['prints'])
        if xs48:
            row['mean_xs48'] = round(sum(xs48) / len(xs48), 2)
            row['coverage48'] = f"{len(xs48)}/{len(cl['prints'])}"
        if all48:
            decided48 += 1
            if row['mean_xs48'] > 0:
                pos48 += 1
        board.append(row)
    out = {
        'generated': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
        'gate': 'forward validation: 10+ independent episodes positive after costs',
        'episodes': board,
        'decided_h24': decided24, 'positive_h24': pos24,
        'decided_h48': decided48, 'positive_h48': pos48,
        'verdict': f'{pos24}/{decided24} episodes positive at h24; {pos48}/{decided48} at h48 — gate needs 10 decided',
    }
    json.dump(out, open(OUT, 'w'), indent=1)
    print(out['verdict'])

if __name__ == '__main__':
    run()
