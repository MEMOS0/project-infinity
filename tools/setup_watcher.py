import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
import portfolios
import exec_open
from scan import candles

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = '15_OPERATIONS/setup-events.jsonl'
STATE = '15_OPERATIONS/setup-alert-state.json'
LOCK_PATH = f'{BASE}/setup-watcher.lock'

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


def breakout_candle_quality(c):
    """Directional quality for breakout candles: high volume alone is not confirmation.
    A red candle or strong upper-wick rejection means volume may be distribution, not acceptance."""
    try:
        rng=max(c['h']-c['l'],1e-12)
        loc=(c['c']-c['l'])/rng
        directional=c['c']>c['o']
        return {'bullish_direction':directional,'close_location':loc,'acceptable':bool(directional and loc>=0.55)}
    except Exception:
        return {'bullish_direction':False,'close_location':0,'acceptable':False}


def latest_features():
    try:
        return json.loads(open(f'{BASE}/features.jsonl').read().strip().splitlines()[-1])
    except Exception:
        return {}


def close4h(sym):
    try:
        cs = [c for c in candles(sym, '4H', 3) if c.get('confirm', 1) == 1]
        return cs[-1]['c'] if cs else None
    except Exception:
        return None


def volz1h(sym):
    try:
        cs = [c for c in candles(sym, '1H', 30) if c.get('confirm', 1) == 1]
        if len(cs) < 25:
            return None
        vals = [x['vol'] for x in cs[-25:-1]]
        mu = sum(vals) / len(vals)
        sd = (sum((x - mu) ** 2 for x in vals) / len(vals)) ** 0.5
        return (cs[-1]['vol'] - mu) / sd if sd else None
    except Exception:
        return None


def log(event, msg, data):
    row = {'ts': datetime.now(timezone.utc).isoformat(), 'event': event, 'msg': msg, 'data': data}
    with open(OUT, 'a') as f:
        f.write(json.dumps(row) + '\n')
    print(row, flush=True)


def edge(state, key, active):
    was = state.get(key, False)
    state[key] = active
    return active and not was


def beta_position_open(led):
    return any(p.get('sym') in ['NEAR','SUI','SOL','ETH'] and p.get('status','open')=='open' for p in led.get('positions', []))

def auto_probe(sym, cost, inv, t1, t2, setup_id, trigger_data, ref_price=None, max_chase_pct=0.007):
    # Automation safety amendment 2026-12-27: trigger detection is allowed, but automatic
    # position opening is disabled because stale setup versions can conflict with newer
    # cost/regime/rule amendments. Every entry now requires explicit current-cycle committee review.
    log('AUTO_ENTRY_DISABLED_MANUAL_REVIEW', f'{sym} trigger detected but auto-entry disabled; current-cycle committee review required', {'setup_id': setup_id, 'cost': cost, 'inv': inv, 't1': t1, 't2': t2, 'trigger': trigger_data})
    return
    try:
        led = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
        if beta_position_open(led):
            log('AUTO_ENTRY_SKIPPED', f'{sym} trigger skipped because another high-beta NEAR/SUI/SOL/ETH probe is already open', trigger_data)
            return
        if ref_price:
            nowpx = portfolios.px(sym)
            if nowpx > ref_price * (1 + max_chase_pct):
                log('AUTO_ENTRY_SKIPPED', f'{sym} trigger skipped because price already chased too far above confirmed close', {'nowpx': nowpx, 'ref_close': ref_price, 'max_chase_pct': max_chase_pct, **trigger_data})
                return
        pos = exec_open.open_position(sym, cost, inv, t1, t2, setup_id)
        log('AUTO_ENTRY', f'{sym} pre-committed probe auto-opened', {'setup_id': setup_id, 'cost': cost, 'inv': inv, 't1': t1, 't2': t2, 'trigger': trigger_data, 'position_id': pos.get('id')})
    except Exception as e:
        log('AUTO_ENTRY_ERROR', f'{sym} auto-entry failed: {repr(e)}', trigger_data)


def cycle():
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    feat = latest_features()
    btcpx = None
    try:
        btcpx = portfolios.px('BTC')
    except Exception:
        pass
    for sym in ['BTC', 'TAO', 'ZEC', 'ALGO', 'STRK', 'NEAR', 'SOL', 'SUI', 'ETH']:
        try:
            px = portfolios.px(sym)
        except Exception:
            continue
        f = feat.get(sym, {})
        sigdepth = f.get('depth10_significant_mean', 0) or 0
        volz = f.get('volume_z_24h', 0) or 0
        if sym in ['ETH', 'SUI', 'SOL', 'NEAR', 'STRK', 'TAO']:
            volz_live = volz1h(sym)
            if volz_live is not None:
                volz = volz_live
        depth50imb = f.get('depth50_multivenue_mean', 0) or 0
        buy_share = f.get('buy_share_100', 0.5) or 0.5
        c4 = close4h(sym)

        if sym == 'BTC':
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                c1 = None
            if c1 and edge(state, 'btc-acceptance-50k', c1 > 49750):
                log('REGIME_TRIGGER', 'BTC acceptance above 49.75k resistance cluster', {'sym': sym, 'px': px, 'close1h': c1})
            if c1 and c1 > 50000:
                state['btc-50k-confirmed'] = True
            if c1 and state.get('btc-50k-confirmed') and edge(state, 'btc-50k-acceptance-failure', c1 < 49750):
                log('REGIME_TRIGGER', 'BTC 50k acceptance failure: confirmed close back below49.75k after 50k reclaim', {'sym': sym, 'px': px, 'close1h': c1})
                state['btc-50k-confirmed'] = False
            if c1 and edge(state, 'btc-breakdown-49.28', c1 < 49280):
                log('REGIME_TRIGGER', 'BTC breakdown below 49.28k support', {'sym': sym, 'px': px, 'close1h': c1})
        elif sym == 'TAO':
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                c1 = None
            if c1 and edge(state, 'tao-reclaim-committee', c1 > 185.9 and depth50imb > 0 and buy_share >= 0.45 and (btcpx is None or btcpx > 49750)):
                log('SETUP_TRIGGER', 'TAO reclaim committee trigger: 1h close >185.9 with depth/buy confirmation and BTC above 49.75k; manual review only, no auto-entry', {'sym': sym, 'px': px, 'close1h': c1, 'depth50imb': depth50imb, 'buy_share': buy_share, 'btcpx': btcpx, 'volz': volz})
            if edge(state, 'tao-deep-value-zone', 170.0 <= px <= 172.5):
                log('SETUP_TRIGGER', 'SETUP-32: TAO entered deep value zone 170-172.5 (heavy volume base); check absorption volume/wicks before any probe; manual committee only', {'sym': sym, 'px': px, 'volz': volz, 'buy_share': buy_share})
            if edge(state, 'tao-shelf-break', px < 181.0):
                log('SETUP_TRIGGER', 'TAO broke below 181 minor shelf — volume vacuum below until 171-172; no support buying in vacuum', {'sym': sym, 'px': px, 'volz': volz})
            if c1 and edge(state, 'tao-acceptance-reclaim-s32', c1 >= 185.5):
                log('SETUP_TRIGGER', 'SETUP-33: TAO acceptance reclaim close >=185.5; committee review against depth/funding/BTC gates; manual only', {'sym': sym, 'px': px, 'close1h': c1, 'depth50imb': depth50imb})
        elif sym == 'ZEC':
            if edge(state, 'zec-aggressive-break', px > 825 and sigdepth > 0 and volz > 0.5):
                log('SETUP_TRIGGER', 'ZEC aggressive break trigger: >825 with depth+volume confirmation', {'sym': sym, 'px': px, 'sigdepth': sigdepth, 'volz': volz})
            if c4 and edge(state, 'zec-conservative-close', c4 > 837):
                log('SETUP_TRIGGER', 'ZEC conservative 4h close trigger >837', {'sym': sym, 'px': px, 'close4h': c4})
            if edge(state, 'zec-value-zone', 755 <= px <= 775):
                log('SETUP_TRIGGER', 'ZEC entered value zone 755-775', {'sym': sym, 'px': px})
        elif sym == 'ALGO':
            if edge(state, 'algo-pullback-zone', 0.105 <= px <= 0.106):
                log('SETUP_TRIGGER', 'ALGO entered pullback watch zone 0.105-0.106', {'sym': sym, 'px': px})
            if c4 and edge(state, 'algo-break-close', c4 > 0.1105):
                spread = f.get('spread_multivenue_median_bp') or 999
                fund = f.get('funding_bp') or 999
                valid = px <= 0.1115 and depth50imb > 0 and spread < 8 and fund < 0.5 and (btcpx is None or btcpx > 49750)
                log('SETUP_TRIGGER', 'ALGO acceptance trigger: 4h close >0.1105; SETUP-19 exact filter ' + ('passed' if valid else 'failed'), {'sym': sym, 'px': px, 'close4h': c4, 'depth50imb': depth50imb, 'spread': spread, 'funding_bp': fund, 'btcpx': btcpx, 'valid': valid})
        elif sym == 'STRK':
            h1 = None
            c1 = None
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                pass
            if edge(state, 'strk-pullback-zone', 0.052 <= px <= 0.055):
                log('SETUP_TRIGGER', 'STRK entered pullback zone 0.052-0.055', {'sym': sym, 'px': px})
            if c4 and edge(state, 'strk-break-close', c4 > 0.06847):
                log('SETUP_TRIGGER', 'STRK 4h close trigger >0.0685', {'sym': sym, 'px': px, 'close4h': c4})
            if c1 and edge(state, 'strk-miner-margin-acceptance', c1 > 0.0648 and px <= 0.066 and depth50imb > 0 and buy_share >= 0.45 and (f.get('spread_multivenue_median_bp') or 999) < 5 and (f.get('funding_bp') or 999) < 0.5 and (btcpx is None or btcpx > 49750)):
                log('SETUP_TRIGGER', 'STRK miner-margin acceptance trigger: SETUP-20 exact filter passed; committee/probe review', {'sym': sym, 'px': px, 'close1h': c1, 'depth50imb': depth50imb, 'buy_share': buy_share, 'spread': f.get('spread_multivenue_median_bp'), 'funding_bp': f.get('funding_bp'), 'btcpx': btcpx})
            if c1 and edge(state, 'strk-stoprun-reclaim', c1 > 0.065 and volz > 0 and depth50imb > 0):
                log('SETUP_TRIGGER', 'STRK stop-run reclaim trigger: 1h close >0.065 with positive volume/depth', {'sym': sym, 'px': px, 'close1h': c1, 'volz': volz, 'depth50imb': depth50imb})
                log('AUTO_ENTRY_DEFERRED', 'STRK stop-run reclaim is watch-only after lower-wick microtest showed no generic reversal edge; manual committee required before any re-entry', {'close1h': c1, 'volz': volz, 'depth50imb': depth50imb})
                state['strk-reclaim-hour'] = h1[-1]['ts'] if h1 else None
                state['strk-reclaim-pending'] = True
            if state.get('strk-reclaim-pending') and h1 and state.get('strk-reclaim-hour') and h1[-1]['ts'] > state['strk-reclaim-hour']:
                passed = h1[-1]['c'] > 0.0645
                log('SETUP_RETEST_RESULT', 'STRK second-hour acceptance test ' + ('passed' if passed else 'failed'), {'close1h': h1[-1]['c'], 'required': 0.0645, 'buy_share': buy_share, 'depth50imb': depth50imb, 'volz': volz})
                state['strk-reclaim-pending'] = False
        elif sym == 'SOL':
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                c1 = None
            if c1 and edge(state, 'sol-negative-funding-break', 60.66 < c1 <= 61.0 and volz > 0 and (btcpx is None or btcpx > 49280)):
                log('SETUP_TRIGGER', 'SOL conditional negative-funding breakout: 1h close >60.66 with volume confirmation', {'sym': sym, 'px': px, 'close1h': c1, 'volz': volz})
                auto_probe(sym, 20.0, 59.55, 61.45, 62.20, 'SETUP-13', {'px': px, 'close1h': c1, 'volz': volz}, ref_price=c1)
        elif sym == 'ETH':
            h1 = None
            c1 = None
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                c1 = None
            # Restart-safe breakout-hour detection: only the candle that crosses from <=trigger
            # to >trigger counts as the breakout candle. If the watcher restarts while price is
            # already above the level, the latest candle must not be misclassified as a fresh break.
            if h1 and len(h1) >= 2:
                fresh_break = h1[-2]['c'] <= 1591.5 and h1[-1]['c'] > 1591.5
                if fresh_break:
                    state['eth-break-hour'] = h1[-1]['ts']
                elif h1[-1]['c'] <= 1591.5:
                    state['eth-break-hour'] = None
                elif not state.get('eth-break-hour'):
                    state['eth-break-hour'] = -1  # already above level at watcher startup/restart
            eth_same_break_hour = bool(h1 and state.get('eth-break-hour') == h1[-1]['ts'] and state.get('eth-break-hour') != -1)
            eth_close_in_entry_band = c1 and 1591.5 < c1 <= 1594.5
            bq = breakout_candle_quality(h1[-1]) if h1 else {'acceptable': False, 'bullish_direction': False, 'close_location': 0}
            if c1 and edge(state, 'eth-negative-funding-break', eth_same_break_hour and eth_close_in_entry_band and volz > 0 and depth50imb > 0 and bq['acceptable'] and (btcpx is None or btcpx > 49280)):
                log('SETUP_TRIGGER', 'ETH negative-funding breakout: 1h close >1591.5 with volume/depth confirmation', {'sym': sym, 'px': px, 'close1h': c1, 'volz': volz, 'depth50imb': depth50imb, 'entry_band_max': 1594.5, 'breakout_quality': bq})
                auto_probe(sym, 25.0, 1582.3, 1603.5, 1624.5, 'SETUP-15', {'px': px, 'close1h': c1, 'volz': volz, 'depth50imb': depth50imb}, ref_price=c1)
            if c1 and c1 > 1594.5 and edge(state, 'eth-late-breakout', True):
                log('SETUP_SKIPPED', 'ETH breakout confirmed too far above trigger; wait for retest rather than chase poor reward/risk', {'close1h': c1, 'trigger': 1591.5, 'entry_band_max': 1594.5, 'volz': volz, 'depth50imb': depth50imb})
            if c1 and c1 > 1591.5 and (volz <= 0 or depth50imb <= 0 or c1 > 1594.5):
                state['eth-weak-break'] = True
            elif state.get('eth-weak-break') and h1:
                last = h1[-1]
                if last['l'] <= 1591.5 and last['c'] > 1591.5 and buy_share >= 0.45 and depth50imb > 0 and (btcpx is None or btcpx > 49280):
                    log('SETUP_TRIGGER', 'ETH weak breakout retest accepted: manual committee review', {'px': px, 'close1h': last['c'], 'low1h': last['l'], 'buy_share': buy_share, 'depth50imb': depth50imb, 'volz': volz})
                    state['eth-weak-break'] = False
        elif sym == 'SUI':
            try:
                h1 = [c for c in candles(sym, '1H', 3) if c.get('confirm', 1) == 1]
                c1 = h1[-1]['c'] if h1 else None
            except Exception:
                c1 = None
            if c1 and edge(state, 'sui-thesis-loss-review', c1 < 0.572 and btcpx is not None and btcpx < 49750):
                log('RISK_TRIGGER', 'SUI forward-written thesis-loss review: 1h close below 0.572 while BTC below 49.75k; manual exit review required', {'sym': sym, 'px': px, 'close1h': c1, 'btcpx': btcpx})
            if c1 and edge(state, 'sui-pq-underrecognition-break', 0.585 < c1 <= 0.591 and volz > 0 and depth50imb > 0.0476 and (btcpx is None or btcpx > 49280)):
                log('SETUP_TRIGGER', 'SUI PQ-underrecognition trigger: 1h close >0.585 with positive volume z; verify depth ratio before entry', {'sym': sym, 'px': px, 'close1h': c1, 'volz': volz})
                auto_probe(sym, 20.0, 0.565, 0.598, 0.640, 'SETUP-12', {'px': px, 'close1h': c1, 'volz': volz, 'depth50imb': depth50imb}, ref_price=c1, max_chase_pct=0.01)
        elif sym == 'NEAR':
            if c4 and edge(state, 'near-reclaim-close', 2.24 < c4 <= 2.267 and sigdepth >= 0 and volz > 0 and (btcpx is None or btcpx > 49280)):
                log('SETUP_TRIGGER', 'NEAR reclaim trigger after possible shelf stop: 4h close >2.24 with depth/volume confirmation', {'sym': sym, 'px': px, 'close4h': c4, 'sigdepth': sigdepth, 'volz': volz})
                auto_probe(sym, 20.0, 2.20, 2.295, 2.38, 'SETUP-11', {'px': px, 'close4h': c4, 'sigdepth': sigdepth, 'volz': volz}, ref_price=c4, max_chase_pct=0.012)
    json.dump(state, open(STATE, 'w'), indent=1)


if __name__ == '__main__':
    while True:
        try:
            cycle()
            print('setup watcher cycle', int(time.time()), flush=True)
        except Exception as e:
            print('setup watcher err', repr(e), flush=True)
        time.sleep(60)
