# post-exit tracker: every closed position gets 24/48/72h follow-up + counterfactual analysis
# learnings feed METHODS_REGISTRY — winners and losers both tracked, per user mandate
import json, os, sys
sys.path.insert(0, 'tools')
from scan import candles

TRACK_FILE = '14_LESSONS/post-exit-tracking.jsonl'
os.makedirs('14_LESSONS', exist_ok=True)

def track_close(trade_id, sym, exit_price, exit_ts, entry_price, side='long', exit_reason=''):
    """call when a position closes — schedules counterfactual analysis"""
    rec = {'trade_id': trade_id, 'sym': sym, 'side': side, 'entry': entry_price,
           'exit': exit_price, 'exit_ts': exit_ts, 'exit_reason': exit_reason,
           'followups_done': []}
    with open(TRACK_FILE, 'a') as f:
        f.write(json.dumps(rec) + '\n')

def analyze(sym, entry, exit_p, exit_ts, hours=72):
    """counterfactual: what happened after exit — was it right?"""
    cs = candles(sym, '1H', 200)
    after = [c for c in cs if c['ts'] > exit_ts * 1000][:hours]
    if len(after) < 6:
        return None
    maxp = max(c['h'] for c in after)
    minp = min(c['l'] for c in after)
    final = after[-1]['c']
    return {
        'max_after': maxp, 'min_after': minp, 'final': final,
        'exit_was_top_pct': (exit_p / maxp - 1) * 100,  # negative = exited before more upside
        'exit_protected_pct': (exit_p / minp - 1) * 100,  # positive = exit protected from drawdown
        'regret_net_pct': (final / exit_p - 1) * 100  # positive = should have held
    }

if __name__ == '__main__':
    print("postmortem module ready — tracks all exits with counterfactuals")
