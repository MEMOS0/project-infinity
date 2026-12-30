"""Paper-trade execution helper — open a position with Binance-realistic costs.
Usage: python tools/exec_open.py SYM COST_USD INV T1 T2 SETUP_ID [--dry-run]
Enforces pre-researched setup discipline by requiring SETUP_ID.
"""
import json, sys, os
from datetime import datetime, timezone
sys.path.insert(0,'tools')
from scan import get, candles
from priced_in_check import check as priced_in_check

LEDGER = '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
EXEC_COST = 0.0015


def px(sym):
    return float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])


def atr1h(sym):
    try:
        cs = [c for c in candles(sym, '1H', 30) if c.get('confirm', 1) == 1]
        if len(cs) < 15:
            return None
        trs = []
        for i in range(1, len(cs)):
            h, l, pc = cs[i]['h'], cs[i]['l'], cs[i - 1]['c']
            trs.append(max(h - l, abs(h - pc), abs(l - pc)))
        return sum(trs[-14:]) / 14
    except Exception:
        return None



def slippage_floor_bp(sym):
    # Cost model v2: evidence-based minimum latency/spread cost per side for small paper orders.
    # Median multi-venue spreads show BTC/ETH are far tighter than thin alts; a flat 5bp floor
    # overestimates majors but underestimates chaotic thin assets. Tiers are deliberately conservative.
    tiers={'BTC':1.0,'ETH':1.0,'SOL':2.0,'ZEC':2.0,'TAO':2.5,'PEPE':2.5,'XRP':2.0,'DOGE':2.5,'BCH':3.0,'DOT':3.0,'UNI':3.0,'LINK':2.5,'AVAX':4.0,'LTC':5.0,'ADA':5.0,'SUI':3.0,'NEAR':3.0,'STRK':5.0,'ALGO':5.0,'VVV':5.0}
    return tiers.get(sym,4.0)

def microstructure(sym):
    try:
        d = get(f'https://www.okx.com/api/v5/market/books?instId={sym}-USDT&sz=100')['data'][0]
        bids = [(float(p), float(q)) for p, q, *_ in d['bids']]
        asks = [(float(p), float(q)) for p, q, *_ in d['asks']]
        b0, a0 = bids[0][0], asks[0][0]
        mid = (b0 + a0) / 2
        lo, hi = mid * 0.999, mid * 1.001
        return {
            'spread_bp': (a0 - b0) / mid * 10000,
            'bid10_usd': sum(p*q for p, q in bids if p >= lo),
            'ask10_usd': sum(p*q for p, q in asks if p <= hi),
        }
    except Exception as e:
        return {'error': repr(e)}


def typical_spread_bp(sym, rows_back=60):
    vals = []
    try:
        lines = open('03_MARKET_INTELLIGENCE/timeseries/features.jsonl').read().strip().splitlines()[-rows_back:]
        for line in lines:
            try:
                row = json.loads(line).get(sym, {})
                v = row.get('spread_multivenue_median_bp')
                if v is not None:
                    vals.append(v)
            except Exception:
                pass
    except Exception:
        pass
    vals.sort()
    return vals[len(vals)//2] if vals else None


def next_id(led):
    nums = []
    for p in led.get('positions', []) + led.get('trades', []):
        pid = p.get('id','')
        if pid.startswith('PT1-'):
            try: nums.append(int(pid.split('-')[1]))
            except Exception: pass
    return f"PT1-{max(nums or [len(led.get('trades', [])), 2])+1:03d}"


def open_position(sym, cost_usd, inv, t1, t2, setup_id, dry_run=False):
    led = json.load(open(LEDGER))
    if any(p.get('sym') == sym and p.get('status') == 'open' for p in led.get('positions', [])):
        raise SystemExit(f"refused: {sym} already has an open PT1 position")
    if cost_usd > led.get('cash_usd', 0):
        raise SystemExit(f"refused: cost ${cost_usd} exceeds cash ${led.get('cash_usd', 0):.2f}")
    # Fail-closed stale-data guard: never open on top of unhealthy critical market inputs.
    # Critical for entries: the market-data inputs the cost/discipline checks below consume.
    CRITICAL_INPUTS = ('features.jsonl', 'derivatives.jsonl', 'ticks.jsonl')
    try:
        health = json.load(open('15_OPERATIONS/data-health.json'))
        blocked = []
        files = health.get('files') or {}
        for name in CRITICAL_INPUTS:
            row = files.get(name)
            if not row or not row.get('ok'):
                blocked.append(f"{name}:{'missing' if not row else 'stale ' + str(row.get('age_min')) + 'min'}")
        hage = (datetime.now(timezone.utc).timestamp() - os.path.getmtime('15_OPERATIONS/data-health.json')) / 60
        if hage > 30:
            blocked.append(f"data-health.json itself stale {round(hage)}min")
        if blocked:
            raise SystemExit(f"refused: critical inputs unhealthy — {', '.join(blocked)}; entries blocked fail-closed (exits never blocked)")
    except SystemExit:
        raise
    except FileNotFoundError:
        raise SystemExit("refused: data-health.json missing — cannot verify input health; entries blocked fail-closed")
    if not setup_id or not setup_id.startswith('SETUP-'):
        raise SystemExit("refused: setup_id must reference a pre-researched SETUP-* entry")
    try:
        import re
        reg=json.load(open('10_DECISIONS/setup-registry.json'))
        m=re.search(r'SETUP-\d+',setup_id)
        if m:
            base=m.group(0)
            if base not in reg.get('setups',{}):
                raise SystemExit(f"refused: {base} is not in setup-registry; create/update registry entry through current-cycle committee before entry")
            st=str(reg['setups'][base].get('status','')).lower()
            executable = st.startswith('active-executable') or st.startswith('conditional-executable')
            if not executable:
                raise SystemExit(f"refused: {base} registry status is '{st}'; only active-executable/conditional-executable setups may trade after current-cycle committee review")
    except SystemExit:
        raise
    except Exception:
        pass
    price = px(sym)
    atr = atr1h(sym)
    micro = microstructure(sym)
    spread_bp = micro.get('spread_bp') or 0
    typ_spread_bp = typical_spread_bp(sym) or 0
    slippage_bp = max(slippage_floor_bp(sym), spread_bp / 2.0, typ_spread_bp / 2.0)
    exec_cost_rate = (10.0 + slippage_bp) / 10000.0
    side_cost_pct = (10.0 + slippage_bp) / 100.0
    roundtrip_cost_pct = 2 * side_cost_pct
    stop_atr = abs(price - inv) / atr if atr else None
    target_gross_pct = (t1 / price - 1) * 100 if price else 0
    cost_hurdle_multiple = target_gross_pct / roundtrip_cost_pct
    risk_pct = (price / inv - 1) * 100 if inv and price > inv else None
    def net_rr(target):
        if not risk_pct:
            return None
        return ((target / price - 1) * 100 - roundtrip_cost_pct) / (risk_pct + roundtrip_cost_pct)
    t1_net_rr = net_rr(t1)
    t2_net_rr = net_rr(t2)
    if cost_hurdle_multiple < 2.0 and 'PROBE' not in setup_id.upper():
        raise SystemExit(f"refused: t1 gross move {target_gross_pct:.3f}% is only {cost_hurdle_multiple:.2f}x the dynamic roundtrip cost hurdle; use a PROBE-labeled setup or a farther meaningful target")
    if (t1_net_rr is not None and t1_net_rr < 1.5) and (t2_net_rr is not None and t2_net_rr < 1.5) and 'PROBE' not in setup_id.upper():
        raise SystemExit(f"refused: net-of-cost reward/risk too weak (t1 {t1_net_rr:.2f}, t2 {t2_net_rr:.2f})")
    today = datetime.now(timezone.utc).date().isoformat()
    daily_cost = 0.0
    open_syms_today = {tr.get('sym') for tr in led.get('trades', []) if tr.get('action') == 'open' and str(tr.get('ts') or tr.get('opened_utc') or '').startswith(today)}
    for tr in led.get('trades', []):
        if str(tr.get('ts') or tr.get('opened_utc') or '').startswith(today):
            daily_cost += float(tr.get('fees_usd') or 0) + float(tr.get('exit_cost') or 0)
            if 'close' in str(tr.get('action', '')) and tr.get('sym') not in open_syms_today:
                daily_cost += float(tr.get('entry_cost_alloc') or 0)
    try:
        eq = float(led.get('cash_usd', 0)) + sum(float(p.get('cost_usd') or 0) for p in led.get('positions', []) if p.get('status') == 'open')
    except Exception:
        eq = 200.0
    # Include committed-but-unrealized exit costs for existing open positions and this candidate.
    # A new entry is not just today's entry fee; it also pre-commits the exit-side cost.
    open_exit_est = 0.0
    for p in led.get('positions', []):
        if p.get('status') == 'open':
            c = float(p.get('cost_usd') or 0)
            fee_rate = float(p.get('fees_usd') or 0) / c if c else 0.0015
            open_exit_est += c * fee_rate
    candidate_roundtrip_est = cost_usd * exec_cost_rate * 2
    projected_daily_cost = daily_cost + open_exit_est + candidate_roundtrip_est / 2
    daily_cost_pct = 100 * daily_cost / eq if eq else 0
    projected_daily_cost_pct = 100 * projected_daily_cost / eq if eq else 0
    best_net_rr = max(x for x in [t1_net_rr or 0, t2_net_rr or 0])
    # Rolling 7d cost budget: prevents daily reset arbitrage and directly addresses overtrading drag.
    now_ts = datetime.now(timezone.utc).timestamp()
    def row_ts(tr):
        try:
            return datetime.fromisoformat(str(tr.get('ts') or tr.get('opened_utc')).replace('Z','+00:00')).timestamp()
        except Exception:
            return 0
    open_syms_week = {tr.get('sym') for tr in led.get('trades', []) if tr.get('action') == 'open' and now_ts - row_ts(tr) <= 7*86400}
    weekly_cost = 0.0
    for tr in led.get('trades', []):
        if now_ts - row_ts(tr) <= 7*86400:
            weekly_cost += float(tr.get('fees_usd') or 0) + float(tr.get('exit_cost') or 0)
            if 'close' in str(tr.get('action', '')) and tr.get('sym') not in open_syms_week:
                weekly_cost += float(tr.get('entry_cost_alloc') or 0)
    projected_weekly_cost = weekly_cost + open_exit_est + candidate_roundtrip_est / 2
    weekly_cost_pct = 100 * weekly_cost / eq if eq else 0
    projected_weekly_cost_pct = 100 * projected_weekly_cost / eq if eq else 0
    is_probe = 'PROBE' in setup_id.upper()
    if is_probe:
        if cost_usd > 15:
            raise SystemExit('refused: probe entries are capped at $15 cost')
        probe_open_count_today = sum(1 for tr in led.get('trades', []) if tr.get('action') == 'open' and 'PROBE' in str(tr.get('reason','')).upper() and str(tr.get('ts') or tr.get('opened_utc') or '').startswith(today))
        if probe_open_count_today >= 2:
            raise SystemExit('refused: max two probe entries per UTC day')
        probe_weekly_cost = 0.0
        for tr in led.get('trades', []):
            if ('PROBE' in str(tr.get('reason','')).upper() or 'PROBE' in str(tr.get('setup_id','')).upper()) and now_ts - row_ts(tr) <= 7*86400:
                probe_weekly_cost += float(tr.get('fees_usd') or 0) + float(tr.get('exit_cost') or 0)
        projected_probe_weekly_cost_pct = 100 * (probe_weekly_cost + candidate_roundtrip_est / 2) / eq if eq else 0
        if projected_probe_weekly_cost_pct >= 0.25:
            raise SystemExit(f'refused: rolling-7d probe research cost budget exhausted ({projected_probe_weekly_cost_pct:.3f}%)')
    else:
        if projected_daily_cost_pct >= 0.35 and best_net_rr < 2.5:
            raise SystemExit(f"refused: projected daily cost budget elevated ({projected_daily_cost_pct:.3f}% including committed exits); only net RR >=2.5 trades allowed")
        if projected_weekly_cost_pct >= 1.0 and best_net_rr < 3.0:
            raise SystemExit(f"refused: projected rolling-7d cost budget elevated ({projected_weekly_cost_pct:.3f}% including committed exits); only exceptional net RR >=3.0 trades allowed")
    qty = cost_usd * (1 - exec_cost_rate) / price
    pos = {
        'id': next_id(led),
        'sym': sym,
        'side': 'long',
        'qty': qty,
        'orig_qty': qty,
        'entry': price,
        'cost_usd': cost_usd,
        'fees_usd': cost_usd * exec_cost_rate,
        'entry_fee_remaining': cost_usd * exec_cost_rate,
        'opened_utc': datetime.now(timezone.utc).isoformat(),
        'invalidation': inv,
        't1': t1,
        't2': t2,
        'status': 'open',
        'setup_id': setup_id,
        'entry_cost_model': f'{10+slippage_bp:.2f}bp per side: 10bp taker fee + {slippage_bp:.2f}bp spread/slippage',
        'roundtrip_cost_pct_model': roundtrip_cost_pct,
        'typical_spread_bp_recent': typ_spread_bp,
        'target_gross_pct_at_entry': target_gross_pct,
        'cost_hurdle_multiple_at_entry': cost_hurdle_multiple,
        't1_net_reward_risk_after_cost': t1_net_rr,
        't2_net_reward_risk_after_cost': t2_net_rr,
        'daily_cost_pct_before_entry': daily_cost_pct,
        'projected_daily_cost_pct_including_committed_exits': projected_daily_cost_pct,
        'entry_atr_1h': atr,
        'stop_distance_atr': stop_atr,
        'entry_microstructure_okx': micro,
        'entry_priced_in_check': priced_in_check(sym),
    }
    if 'TIMESTOP' in setup_id.upper():
        pos['no_auto_targets'] = True
        pos['exit_style'] = 'time-stop primary; wide catastrophic invalidation only'
    trade = dict(pos)
    trade.update({'action': 'open', 'px': price, 'reason': setup_id})
    if dry_run:
        print(json.dumps({'dry_run': True, 'position': pos, 'cash_after': led.get('cash_usd',0)-cost_usd}, indent=1))
        return pos
    led['cash_usd'] -= cost_usd
    led.setdefault('positions', []).append(pos)
    led.setdefault('trades', []).append(trade)
    json.dump(led, open(LEDGER, 'w'), indent=1)
    print(f"OPENED {sym}: qty {qty:.6f} @ {price} cost ${cost_usd:.2f} inv {inv} — {setup_id}")
    return pos


if __name__ == '__main__':
    if len(sys.argv) < 7:
        raise SystemExit('usage: python tools/exec_open.py SYM COST_USD INV T1 T2 SETUP_ID [--dry-run]')
    open_position(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6], '--dry-run' in sys.argv)
