import json, sys, datetime, tempfile, os
sys.path.insert(0,'tools')
from scan import candles

P = '12_PREDICTIONS/Active_Predictions/predictions.jsonl'

def write_all(rows):
    fd, tmpp = tempfile.mkstemp(dir='12_PREDICTIONS/Active_Predictions', suffix='.tmp')
    with os.fdopen(fd, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    os.replace(tmpp, P)

def load():
    rows = []
    for l in open(P):
        try: rows.append(json.loads(l))
        except: pass
    return rows

def mark(pid, outcome, note):
    rows = load()
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    done = False
    for r in rows:
        if r.get('id') == pid and r.get('status') in (None, 'open'):
            r['status'] = f'scored-{outcome}'
            r['outcome'] = outcome
            r['scored_utc'] = now
            r['scored_note'] = note
            done = True
    if done:
        write_all(rows)
        print(pid, 'scored', outcome.upper())
    else:
        print(pid, 'not open or already scored')

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'p034'
    if which == 'p034':
        mark('P-034', 'miss', 'BTC never traded below 47608 before expiry; min low since creation 47680 (within 72pts but no touch). MISS.')

def score_poll():
    import sys as s2; s2.path.insert(0,'tools')
    from scan import candles as cd
    sc = cd('STRK','1m',3); bc = cd('BTC','1m',3)
    scur = sc[-1]['c']; bcur = bc[-1]['c']
    sret = (scur/0.05994-1)*100
    bret = (bcur/48374.5-1)*100
    # P-020: STRK underperforms BTC over 24h
    p20 = 'miss' if sret > bret else 'hit'
    mark('P-020', p20, f'STRK {round(sret,2)}% vs BTC {round(bret,2)}% over 24h post-poll. Underperformance thesis wrong - squeeze dominated.')
    # P-030: STRK fwd24h negative
    p30 = 'miss' if sret > 0 else 'hit'
    mark('P-030', p30, f'STRK fwd24h {round(sret,2)}%. Sell-the-news wrong - negative funding made shorts the fuel.')

def score_p029():
    rows = load()
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for r in rows:
        if r.get('id') == 'P-029' and r.get('status') in (None, 'open'):
            r['status'] = 'invalid'
            r['outcome'] = 'invalid'
            r['scored_utc'] = now
            r['scored_note'] = ('CONDITION NOT MET: ACDE #252 produced NO spec freeze — Bogota full freeze explicitly deferred '
                '~2 weeks to Jan 16-18 interop. EIP-8483 scope-placement decided (own EL companion fork) but that is scoping not '
                'spec freeze. Conditional prediction void — excluded from Brier. Verification: pq.ethereum.org/briefs/acde252. '
                'Note for the record: fwd4h -0.86% vs fwd24h +2.53% — even had condition been met, sell-the-news was wrong directionally.')
            write_all(rows)
            print('P-029 scored INVALID (condition not met)')
            return
    print('P-029 not open')
