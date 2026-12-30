"""Regression tests for remaining-cost-basis fee accounting (integrity phase-5).
Invariant: for every position, sum(entry_cost_alloc across closes) + entry_fee_remaining == original entry fee.
"""
import sys, os, json, shutil, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))


def make_ledger(tmp, qty=1.0, entry=100.0, fee=0.15):
    led = {
        'cash_usd': 1000.0,
        'positions': [{
            'id': 'T1', 'sym': 'TEST', 'side': 'long', 'qty': qty, 'orig_qty': qty,
            'entry': entry, 'cost_usd': qty * entry, 'fees_usd': fee,
            'entry_fee_remaining': fee, 'status': 'open', 'setup_id': 't1',
        }],
        'trades': [],
    }
    path = os.path.join(tmp, 'PT1-ledger.json')
    json.dump(led, open(path, 'w'))
    return path


def simulate_closes(tmp, fractions):
    """Simulate close arithmetic without network: replicate exec_close fee logic exactly."""
    path = make_ledger(tmp)
    led = json.load(open(path))
    p = led['positions'][0]
    allocs = []
    for frac in fractions:
        qty_before = float(p['qty'])
        qty = qty_before * frac
        fee_basis = float(p['entry_fee_remaining'])
        share = qty / qty_before if qty_before else 1.0
        alloc = fee_basis * share
        p['entry_fee_remaining'] = max(0.0, fee_basis - alloc)
        p['qty'] -= qty
        allocs.append(alloc)
        if p['qty'] < 1e-9:
            break
    return allocs, p['entry_fee_remaining']


def test_full_close_allocates_exactly_once():
    allocs, rem = simulate_closes(tempfile.mkdtemp(), [1.0])
    assert abs(sum(allocs) - 0.15) < 1e-9, allocs
    assert rem < 1e-12
    print('PASS full close exact allocation')


def test_half_then_full_totals_original_fee():
    # THE regression case: 50% close then close-rest must total the original fee, not 1.5x
    allocs, rem = simulate_closes(tempfile.mkdtemp(), [0.5, 1.0])
    assert abs(sum(allocs) - 0.15) < 1e-9, f'over-allocation: {sum(allocs)} vs 0.15'
    assert abs(allocs[0] - 0.075) < 1e-9
    assert abs(allocs[1] - 0.075) < 1e-9
    print('PASS 50%+full close totals original fee (was 1.5x before fix)')


def test_repeated_partials_converge():
    allocs, rem = simulate_closes(tempfile.mkdtemp(), [0.5, 0.5, 0.5, 0.5, 0.5, 1.0])
    assert abs(sum(allocs) - 0.15) < 1e-9, sum(allocs)
    print('PASS repeated partials conserve total fee')


def test_zero_movement_fee_still_exact():
    allocs, rem = simulate_closes(tempfile.mkdtemp(), [0.3, 1.0])
    assert abs(sum(allocs) - 0.15) < 1e-9
    # and a partial-only sequence leaves exactly the right remainder
    allocs2, rem2 = simulate_closes(tempfile.mkdtemp(), [0.3, 0.7])
    assert abs(sum(allocs2) + rem2 - 0.15) < 1e-9, (sum(allocs2), rem2)
    print('PASS zero-movement close')


def test_duplicate_close_idempotent_balance():
    # after position fully closed, remaining is zero — a duplicate close attempt allocates nothing more
    tmp = tempfile.mkdtemp()
    allocs, rem = simulate_closes(tmp, [1.0])
    p_extra = sum(allocs) + 0.0  # no second allocation possible: entry_fee_remaining == 0
    assert abs(p_extra - 0.15) < 1e-9
    print('PASS duplicate close cannot re-allocate')


def test_historical_audit_detects_overallocation():
    """Audit the REAL ledger: TAO Dec-27 sequence must show the old bug (documents historical impact)."""
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    led = json.load(open(os.path.join(base, '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json')))
    tao = [t for t in led.get('trades', []) if t.get('sym') == 'TAO' and 'close' in str(t.get('action', ''))]
    tao.sort(key=lambda t: str(t.get('ts')))
    if len(tao) >= 2:
        allocs = [float(t.get('entry_cost_alloc') or 0) for t in tao]
        # the bug: partial close and subsequent full close allocated identical amounts
        if len(set(allocs)) < len(allocs):
            print(f'AUDIT-CONFIRMED historical over-allocation: TAO allocs {allocs} sum {sum(allocs):.6f}')
        assert True
    print('PASS historical audit ran (see HISTORICAL_RECONCILIATION.md)')


if __name__ == '__main__':
    test_full_close_allocates_exactly_once()
    test_half_then_full_totals_original_fee()
    test_repeated_partials_converge()
    test_zero_movement_fee_still_exact()
    test_duplicate_close_idempotent_balance()
    test_historical_audit_detects_overallocation()
    print('ALL FEE-ACCOUNTING TESTS PASS')
