"""Regression tests for correct BH step-up (integrity phase-6)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))


def rows_from_ps(ps, q=0.10):
    """Inject raw p-values by fabricating t-stats is awkward; test bh via monkeypatch of pval."""
    import multiple_testing as mt
    orig = mt.pval
    # feed tests with 'p_override' then restore
    tests = [{'name': f'h{i}', 't': 0.0, 'n': 2, '_p': p} for i, p in enumerate(ps)]
    mt.pval = lambda t, df: 1.0  # placeholder; we patch per-test below
    # simpler: temporarily patch pval to read from a queue in sorted-insertion order is fragile;
    # instead directly re-implement the sort step: attach _p and patch pval to look it up.
    lookup = {}
    def fake_pval(t, df):
        return lookup[t]
    for i, x in enumerate(tests):
        x['t'] = float(i)  # unique key
        lookup[float(i)] = x['_p']
    mt.pval = fake_pval
    try:
        out = mt.bh(tests, q=q)
    finally:
        mt.pval = orig
    return out


def test_stepup_rejects_early_ranks_when_later_passes():
    # rank1 p=0.03 fails its own threshold (0.1*1/5=0.02), but rank4 p=0.075 passes (0.1*4/5=0.08).
    # correct BH step-up: kmax=4, so ranks 1-4 ALL rejected. Individual-rank logic would spare rank1.
    ps = [0.03, 0.04, 0.06, 0.075, 0.5]
    out = rows_from_ps(ps, q=0.10)
    passes = {r['rank']: r['passes_q'] for r in out}
    assert passes[1] == True, f'rank1 must be rejected under step-up (kmax=4): {passes}'
    assert passes[4] == True
    assert passes[5] == False
    print('PASS step-up rejects earlier ranks failing individual thresholds')


def test_no_false_positive_when_none_pass():
    ps = [0.03, 0.04, 0.06, 0.075, 0.5]
    out = rows_from_ps(ps, q=0.01)  # strict q: nothing passes
    assert not any(r['passes_q'] for r in out)
    print('PASS strict q rejects all')


def test_monotone_rejection_set():
    ps = [0.001, 0.02, 0.025, 0.2, 0.9]
    out = rows_from_ps(ps, q=0.10)
    seq = [r['passes_q'] for r in sorted(out, key=lambda r: r['rank'])]
    # must be monotone: once False, never True again
    seen_false = False
    for x in seq:
        if not x:
            seen_false = True
        assert not (seen_false and x), seq
    print('PASS rejection set monotone')


def test_matches_scipy_adjusted_pvalues():
    try:
        from scipy.stats import false_discovery_control
    except ImportError:
        print('SKIP scipy fdc unavailable')
        return
    import multiple_testing as mt
    ps = [0.03, 0.04, 0.06, 0.075, 0.5]
    out = rows_from_ps(ps, q=0.10)
    mine = [r['bh_adjusted_p'] for r in sorted(out, key=lambda r: r['rank'])]
    theirs = list(false_discovery_control(ps, method='bh'))
    for a, b in zip(mine, theirs):
        assert abs(a - b) < 1e-9, (mine, theirs)
    print('PASS adjusted p-values match scipy false_discovery_control exactly')


def test_funding_18_reevaluation():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    inp = os.path.join(base, '02_RESEARCH/multiple-testing-input.json')
    if not os.path.exists(inp):
        print('SKIP funding input absent')
        return
    import json
    import multiple_testing as mt
    tests = json.load(open(inp, encoding='utf-8'))
    out = mt.bh(tests, q=0.10)
    n_pass = sum(1 for r in out if r['passes_q'])
    print(f'funding family re-evaluated under correct step-up: {n_pass}/{len(out)} pass q=0.10')
    print('PASS funding re-evaluation executed')


if __name__ == '__main__':
    test_stepup_rejects_early_ranks_when_later_passes()
    test_no_false_positive_when_none_pass()
    test_monotone_rejection_set()
    test_matches_scipy_adjusted_pvalues()
    test_funding_18_reevaluation()
    print('ALL MULTIPLE-TESTING TESTS PASS')
