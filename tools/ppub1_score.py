"""P-PUB1 midnight publication-decay test scorer.
Measures BTC 1m candles 22:00-02:00 UTC Dec-29/30.
Pre-registered branches in 08_EXPERIMENTS/published-pattern-test-dec29.md"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

def run():
    # window: 22:00 Dec-29 to 02:00 Dec-30 UTC (unix)
    import calendar
    from datetime import datetime, timezone
    t0 = calendar.timegm(datetime(2026, 12, 29, 22, 0, tzinfo=timezone.utc).timetuple())
    t1 = calendar.timegm(datetime(2026, 12, 30, 2, 0, tzinfo=timezone.utc).timetuple())
    cs = candles('BTC', '1m', 300)
    win = [c for c in cs if t0 <= c['ts'] // 1000 <= t1]
    if len(win) < 60:
        print('insufficient window data:', len(win), 'candles — run after 02:00 UTC Dec-30')
        return
    pre = [c for c in win if c['ts'] // 1000 < t0 + 3600]  # 22-23 approach
    midnight = calendar.timegm(datetime(2026, 12, 30, 0, 0, tzinfo=timezone.utc).timetuple())
    hi_pre = max(c['h'] for c in win if c['ts'] // 1000 < midnight) if any(c['ts']//1000 < midnight for c in win) else None
    post = [c for c in win if c['ts'] // 1000 >= midnight]
    lo_post = min(c['l'] for c in post[:120]) if post else None
    above49k = any(c['c'] > 49500 for c in win)
    above50k = any(c['c'] > 50000 for c in win)
    res = {
        'scored_at': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()),
        'n_candles': len(win),
        'traded_above_49.5k': above49k,
        'traded_above_50k': above50k,
        'pre_midnight_high': hi_pre,
        'post_midnight_low_2h': lo_post,
        'rejection_pct': round((hi_pre / lo_post - 1) * 100, 2) if hi_pre and lo_post else None,
    }
    print(json.dumps(res, indent=1))
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '08_EXPERIMENTS', 'ppub1-result.json')
    json.dump(res, open(out, 'w'), indent=1)
    print('written to ppub1-result.json')

if __name__ == '__main__':
    run()
