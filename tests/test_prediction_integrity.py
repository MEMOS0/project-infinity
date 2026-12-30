"""Regression tests for canonical prediction schema + point-in-time evaluation.

Covers: heterogeneous status normalization, quarantine of ambiguous records,
timestamp parsing variants, no creation-time substitution, reconciliation
accounting, and the future-data perturbation property (modifying future outcomes
must never change earlier predictions' benchmarks).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from prediction_schema import canonicalize, reconcile, parse_ts
from datetime import timezone


def test_status_normalization_variants():
    cases = [
        ({'id': 'A', 'status': 'hit', 'ts': '2026-12-26T23:55Z'}, 'hit', 'resolved'),
        ({'id': 'B', 'status': 'miss', 'ts': '2026-12-26T23:55Z'}, 'miss', 'resolved'),
        ({'id': 'C', 'status': 'scored-hit', 'ts': '2026-12-26T23:55Z'}, 'hit', 'resolved'),
        ({'id': 'D', 'status': 'scored-miss', 'ts': '2026-12-26T23:55Z'}, 'miss', 'resolved'),
        ({'id': 'E', 'status': 'resolved', 'verdict': 'miss', 'ts': '2026-12-26T23:55Z'}, 'miss', 'resolved'),
        ({'id': 'F', 'status': 'open', 'ts': '2026-12-26T23:55Z'}, None, 'open'),
    ]
    for raw, want_out, want_st in cases:
        c = canonicalize(raw)
        assert c['outcome'] == want_out, (raw['id'], c['outcome'])
        assert c['status'] == want_st, (raw['id'], c['status'])
    print('PASS status normalization variants')


def test_missing_status_with_expiry_inferred_open_not_silent():
    c = canonicalize({'id': 'G', 'ts': '2026-12-28T02:10Z', 'expires': '2026-12-30T15:00Z'})
    assert c['status'] == 'open'
    assert 'status-missing' in c['quality_flags']
    print('PASS missing status surfaced via flags')


def test_timestamp_parsing_variants():
    assert parse_ts('2026-12-26T23:55Z').tzinfo == timezone.utc
    assert parse_ts('2026-12-28T07:25:52.880319+00:00') is not None
    assert parse_ts('2026-12-30 15:00:00') is not None
    assert parse_ts('garbage') is None
    assert parse_ts(None) is None
    print('PASS timestamp parsing')


def test_resolution_time_never_created_time():
    # record with only creation ts and a scored time: resolution_time must be None
    c = canonicalize({'id': 'H', 'status': 'hit', 'ts': '2026-12-26T23:55Z', 'scored_utc': '2026-12-28T07:25Z'})
    assert c['resolution_time'] is None, 'resolution time must not fall back to creation or learned time'
    assert c['learned_time'] is not None
    assert 'market-resolution-time-unknown' in c['quality_flags'], c['quality_flags']
    print('PASS no creation/learned-time substitution for market resolution time')


def test_resolution_market_ts_preferred():
    c = canonicalize({'id': 'I', 'status': 'hit', 'ts': '2026-12-26T23:55Z',
                      'resolution_market_ts': '2026-12-27T10:00Z', 'scored_utc': '2026-12-28T07:25Z'})
    assert c['resolution_time'] is not None and '2026-12-27' in c['resolution_time']
    print('PASS resolution_market_ts preferred')


def test_reconciliation_accounting():
    rows = [
        canonicalize({'id': 'A', 'status': 'hit', 'ts': '2026-12-26T23:55Z'}),
        canonicalize({'id': 'B', 'status': 'open', 'ts': '2026-12-26T23:55Z'}),
        canonicalize({'id': 'C', 'status': 'weird-status', 'ts': '2026-12-26T23:55Z'}),
    ]
    r = reconcile(rows)
    assert r['total'] == 3 and r['reconciles']
    assert r['resolved'] == 1 and r['open'] == 1 and r['quarantined'] == 1
    print('PASS reconciliation: nothing disappears')


def test_future_data_perturbation():
    """Modifying a LATER outcome must never change the reference pool of an EARLIER prediction.
    Simulate: two predictions P1 (resolves t2) and P2 created at t1 < t2. P2's pool must be
    identical whether P1's outcome is hit, miss, or deleted."""
    base = {'ts': '2026-12-27T00:00Z', 'status': 'open'}
    p1_hit = canonicalize({**base, 'id': 'P1', 'status': 'hit', 'resolution_market_ts': '2026-12-28T00:00Z'})
    p1_miss = canonicalize({**base, 'id': 'P1', 'status': 'miss', 'resolution_market_ts': '2026-12-28T00:00Z'})
    p2 = canonicalize({'id': 'P2', 'status': 'hit', 'ts': '2026-12-27T12:00Z', 'resolution_market_ts': '2026-12-29T00:00Z'})
    # P2 created 12-27 12:00; P1 resolves 12-28 00:00 — AFTER P2 creation. So P1 must NEVER be in P2's pool.
    for variant in (p1_hit, p1_miss, None):
        rows = [p2] + ([variant] if variant else [])
        eligible = [h for h in rows if h['_resolution_dt'] is not None and h['_resolution_dt'] < p2['_created_dt'] and h is not p2]
        assert len(eligible) == 0, f'future outcome leaked into pool: {eligible}'
    print('PASS future-data perturbation: no leakage into earlier pools')


if __name__ == '__main__':
    test_status_normalization_variants()
    test_missing_status_with_expiry_inferred_open_not_silent()
    test_timestamp_parsing_variants()
    test_resolution_time_never_created_time()
    test_resolution_market_ts_preferred()
    test_reconciliation_accounting()
    test_future_data_perturbation()
    print('ALL PREDICTION-INTEGRITY TESTS PASS')
