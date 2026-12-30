"""Output-growth audit: process liveness is not data freshness.
Flags timeseries outputs that stopped growing. Run in nightly checks."""
import os, time, glob, sys, json

STALE_H = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
# files expected to update at least every STALE_H hours under normal operation
EXPECTED_ACTIVE = {
    'features.jsonl': 0.3, 'derivatives.jsonl': 0.3, 'orderflow.jsonl': 0.3,
    'coinbase-premium.jsonl': 0.3, 'news.jsonl': 1.0, 'midnight-window-dec29.jsonl': 1.0,
    'catalyst-squeeze-measurements.jsonl': 1.5, 'violence-prints.jsonl': None,  # event-driven
    'regime-state.jsonl': 1.0, 'tao-alpha-index.jsonl': 0.5, 'eth-supply.jsonl': 1.0,
    'cash-posture-shadow.jsonl': 1.5, 'dec29-catalyst-capture.jsonl': 1.0,
    'intents-flow.jsonl': 0.5, 'mompersist-quintiles.jsonl': 1.5, 'lsratio.jsonl': 1.0,
}
def main():
    bad = []
    for f, thresh in EXPECTED_ACTIVE.items():
        p = os.path.join('03_MARKET_INTELLIGENCE/timeseries', f)
        if thresh is None or not os.path.exists(p):
            continue
        age_h = (time.time() - os.path.getmtime(p)) / 3600
        if age_h > thresh:
            bad.append((round(age_h, 1), f))
    if bad:
        print('STALE OUTPUTS:')
        for a, f in sorted(bad, reverse=True):
            print(' ', a, 'h', f)
    else:
        print('all expected-active outputs fresh')
if __name__ == '__main__':
    main()
