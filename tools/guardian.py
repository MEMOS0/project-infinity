"""PT1 paper-trading guardian — continuous level monitoring and pre-committed invalidation execution.
Auto-executes explicit invalidation/target breaches and pre-committed BTC portfolio defense. Logs setup triggers for discretionary evaluation.
Singleton-protected so duplicate watchers cannot double-fire orders.
"""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import get, candles
from exec_close import close

BASE = '15_OPERATIONS'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/guardian.lock'
EVENTS = f'{BASE}/guardian-events.jsonl'
STATUS = f'{BASE}/guardian-status.json'
ALERT_STATE = f'{BASE}/guardian-alert-state.json'

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.write(b'0')
    _lock.flush()
    _lock.seek(0)
    try:
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass

LEDGER = '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'
WATCH = ['TAO','NEAR','ZEC','BTC','ALGO','STRK','VVV','CC','SUI','SOL','PEPE','BIGTIME']


def nowiso():
    return datetime.now(timezone.utc).isoformat()


def px(sym):
    return float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])


def log_event(kind, msg, data=None):
    row = {'ts': nowiso(), 'kind': kind, 'msg': msg, 'data': data or {}}
    with open(EVENTS, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print(row['ts'], kind, msg, flush=True)


def load_positions():
    led = json.load(open(LEDGER))
    return [p for p in led.get('positions', []) if p.get('status') == 'open']


def load_alert_state():
    try:
        return json.load(open(ALERT_STATE))
    except Exception:
        return {}


def save_alert_state(state):
    json.dump(state, open(ALERT_STATE, 'w'), indent=1)


def edge_alert(state, key, active):
    """True only when a condition turns active; resets after it turns inactive."""
    was = bool(state.get(key, {}).get('active'))
    state[key] = {'active': bool(active), 'ts': nowiso()}
    return bool(active) and not was


def closed_4h_close(sym):
    cs = [c for c in candles(sym, '4H', 3) if c.get('confirm', 1) == 1]
    return cs[-1]['c'] if cs else None


def recent_1m_low(sym, count=3):
    try:
        cs = candles(sym, '1m', count)
        if not cs:
            return None
        return min(c['l'] for c in cs[-count:])
    except Exception:
        return None


def recent_1m_high(sym, count=3):
    try:
        cs = candles(sym, '1m', count)
        if not cs:
            return None
        return max(c['h'] for c in cs[-count:])
    except Exception:
        return None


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


def recent_1m_close_low(sym, count=3):
    try:
        cs = [c for c in candles(sym, '1m', count + 1) if c.get('confirm', 1) == 1]
        if not cs:
            return None
        return min(c['c'] for c in cs[-count:])
    except Exception:
        return None


def mark_t1_taken(sym, entry):
    try:
        led = json.load(open(LEDGER))
        for pos in led.get('positions', []):
            if pos.get('sym') == sym:
                pos['t1_taken'] = True
                pos['trailing_note'] = 't1 partial taken; stop NOT mechanically raised to breakeven because structure-aware trailing was validated over mechanical breakeven trailing'
        json.dump(led, open(LEDGER, 'w'), indent=1)
    except Exception as e:
        log_event('ERROR', f'mark_t1_taken failed {sym}: {repr(e)}')


def cycle():
    prices = {}
    for sym in WATCH:
        try:
            prices[sym] = px(sym)
        except Exception:
            pass
    positions = load_positions()
    status = {'ts': nowiso(), 'prices': prices, 'positions': positions, 'actions': []}
    alert_state = load_alert_state()

    for p in positions:
        sym = p['sym']
        cur = prices.get(sym)
        if not cur:
            continue
        inv = p.get('invalidation')
        t1 = p.get('t1')
        t2 = p.get('t2')
        low1m = recent_1m_low(sym)
        high1m = recent_1m_high(sym)
        atr = atr1h(sym)
        tight_stop = bool(inv and atr and abs(p.get('entry', cur) - inv) < atr)
        close_low = recent_1m_close_low(sym) if tight_stop else None
        breach_low = close_low if tight_stop else (low1m if low1m is not None else cur)
        if inv and breach_low is not None and breach_low <= inv:
            fill = min(inv, cur)
            mode = '1m close' if tight_stop and close_low is not None else '1m low'
            reason = f"auto-invalidations breach: {sym} {mode} {breach_low} <= {inv}"
            close(sym, 1.0, reason, px=fill)
            status['actions'].append({'type': 'auto_close', 'sym': sym, 'px': fill, 'low1m': breach_low, 'reason': reason})
            log_event('AUTO_CLOSE', reason, {'sym': sym, 'px': fill, 'low1m': breach_low, 'inv': inv})
        elif t2 and not p.get('no_auto_targets') and high1m is not None and high1m >= t2:
            reason = f"auto-target2: {sym} 1m high {high1m} >= {t2}"
            close(sym, 1.0, reason, px=t2)
            status['actions'].append({'type': 'auto_target2', 'sym': sym, 'px': t2, 'high1m': high1m, 'reason': reason})
            log_event('AUTO_TARGET2', reason, {'sym': sym, 'px': t2, 'high1m': high1m, 't2': t2})
        elif t1 and not p.get('no_auto_targets') and high1m is not None and high1m >= t1 and not p.get('t1_taken'):
            reason = f"auto-target1 partial: {sym} 1m high {high1m} >= {t1}"
            close(sym, 0.5, reason, px=t1)
            mark_t1_taken(sym, p.get('entry', t1))
            status['actions'].append({'type': 'auto_target1_partial', 'sym': sym, 'px': t1, 'high1m': high1m, 'reason': reason})
            log_event('AUTO_TARGET1', reason, {'sym': sym, 'px': t1, 'high1m': high1m, 't1': t1})
        ret = cur / p.get('entry', cur) - 1 if p.get('entry') else 0
        profit_zone_active = ret >= 0.02
        if edge_alert(alert_state, f"profit-protect-{p.get('id', sym)}", profit_zone_active):
            log_event('PROFIT_PROTECT', f'{sym} unrealized gain {ret*100:.1f}% >=2%; evaluate partial profit/trailing stop', {'sym': sym, 'px': cur, 'ret': ret})

    # setup proximity/trigger alerts — discretionary, not auto-entered; edge-triggered to avoid spam
    zec = prices.get('ZEC')
    if zec:
        zone_active = 755 <= zec <= 775
        breakout_active = zec > 825
        if edge_alert(alert_state, 'zec-zone-a', zone_active):
            log_event('SETUP_TRIGGER', 'ZEC entered zone-A 755-775', {'zec': zec})
        if edge_alert(alert_state, 'zec-breakout', breakout_active):
            log_event('SETUP_TRIGGER', 'ZEC breakout threshold crossed >825; evaluate volume confirmation', {'zec': zec})
    tao = prices.get('TAO')
    if tao:
        reclaim_active = tao >= 186.9
        absorption_active = 178 <= tao <= 180
        if edge_alert(alert_state, 'tao-reclaim', reclaim_active):
            log_event('SETUP_TRIGGER', 'TAO re-entry threshold 186.9 reached; evaluate volume confirmation', {'tao': tao})
        if edge_alert(alert_state, 'tao-absorption', absorption_active):
            log_event('SETUP_TRIGGER', 'TAO absorption zone 178-180 entered', {'tao': tao})
    near = prices.get('NEAR')
    if near:
        pivot_active = near > 2.31
        if edge_alert(alert_state, 'near-pivot', pivot_active):
            log_event('SETUP_TRIGGER', 'NEAR pivot 2.31 crossed; validate on 4h close + volume', {'near': near})
    algo = prices.get('ALGO')
    if algo:
        breakout_active = algo > 0.115
        value_active = 0.098 <= algo <= 0.101
        if edge_alert(alert_state, 'algo-breakout', breakout_active):
            log_event('SETUP_TRIGGER', 'ALGO breakout threshold 0.115 crossed; validate volume + catalyst timing', {'algo': algo})
        if edge_alert(alert_state, 'algo-value-zone', value_active):
            log_event('SETUP_TRIGGER', 'ALGO value zone 0.098-0.101 entered; check catalyst delay news before entry', {'algo': algo})
    strk = prices.get('STRK')
    if strk:
        breakout_active = strk > 0.0685
        value_active = 0.052 <= strk <= 0.055
        if edge_alert(alert_state, 'strk-breakout', breakout_active):
            log_event('SETUP_TRIGGER', 'STRK breakout threshold 0.0685 crossed; validate volume + no testnet delay', {'strk': strk})
        if edge_alert(alert_state, 'strk-value-zone', value_active):
            log_event('SETUP_TRIGGER', 'STRK value zone 0.052-0.055 entered; check unlock/testnet news before entry', {'strk': strk})

    btc4 = closed_4h_close('BTC')
    status['btc4_close'] = btc4
    btc_defense_active = bool(btc4 and btc4 < 48000)
    if edge_alert(alert_state, 'btc-defense-48k', btc_defense_active):
        log_event('PORTFOLIO_DEFENSE', f'BTC 4h close {btc4} below 48k defense trigger', {'btc4_close': btc4})
        for p in positions:
            if p.get('sym') in ('NEAR', 'VVV', 'TAO', 'ZEC', 'ALGO', 'STRK', 'CC', 'SUI', 'SOL', 'PEPE'):
                reason = f"portfolio defense: BTC 4h close {btc4} < 48k; reduce correlated alt beta 50%"
                close(p['sym'], 0.5, reason)
                status['actions'].append({'type': 'btc_defense_reduce', 'sym': p['sym'], 'frac': 0.5, 'btc4_close': btc4})
                log_event('AUTO_BTC_DEFENSE', reason, {'sym': p['sym'], 'btc4_close': btc4})
    if btc4 and btc4 > 48500 and alert_state.get('btc-defense-48k', {}).get('active'):
        alert_state['btc-defense-48k']['active'] = False
        log_event('PORTFOLIO_DEFENSE_RESET', f'BTC 4h close {btc4} back above 48.5k; defense state reset', {'btc4_close': btc4})
    save_alert_state(alert_state)

    json.dump(status, open(STATUS, 'w'), indent=1)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            log_event('ERROR', repr(e))
        time.sleep(60)


if __name__ == '__main__':
    main()
