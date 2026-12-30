"""PT6 relative-strength momentum forward experiment.
Independent rules-based portfolio; no discretionary override."""
import json, os, sys, time
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles, get

BASE = '09_PORTFOLIOS/Experimental'
PATH = f'{BASE}/PT6.json'
UNI = ['ZEC','TAO','NEAR','ALGO','STRK','VVV','SUI','SOL']
COST = 0.0015
INTERVAL = 5 * 86400
LOCK_PATH = '03_MARKET_INTELLIGENCE/timeseries/pt6.lock'

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
except Exception:
    pass


def px(sym):
    return float(get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT')['data'][0]['last'])


def load():
    if os.path.exists(PATH):
        return json.load(open(PATH))
    pf = {'id':'PT6','name':'relative-momentum','cash':200.0,'positions':[],'started':datetime.now(timezone.utc).isoformat(),'realized':0.0,'trades':[],'last_rebalance':0,'rules':'pre-registered: every 5d hold top-2 by prior 5 daily closes, equal weight, 15bp/side, no discretionary override'}
    _t=PATH+'.tmp'
    json.dump(pf, open(_t,'w'), indent=1)
    os.replace(_t,PATH)
    return pf


def save(pf):
    _t=PATH+'.tmp'
    json.dump(pf, open(_t,'w'), indent=1)
    os.replace(_t,PATH)


def value(pf):
    return pf['cash'] + sum(p['qty']*px(p['sym']) for p in pf['positions'])


def daily_closes(sym):
    cs = [c for c in candles(sym, '1D', 12) if c.get('confirm', 1) == 1]
    return [c['c'] for c in cs]


def top2():
    rets = {}
    for s in UNI:
        try:
            c = daily_closes(s)
            if len(c) >= 6:
                rets[s] = c[-1] / c[-6] - 1
        except Exception:
            pass
    return sorted(rets, key=lambda s: rets[s], reverse=True)[:2], rets


def trade(sym, delta_usd, pf):
    """positive delta=buy cost amount, negative delta=sell gross target amount"""
    price = px(sym)
    pos = next((p for p in pf['positions'] if p['sym'] == sym), None)
    if delta_usd > 1:
        cost = min(delta_usd, pf['cash'])
        if cost <= 1:
            return
        qty = cost * (1-COST) / price
        if pos:
            pos['qty'] += qty
            pos['entry'] = (pos['entry'] * (pos['qty']-qty) + price*qty) / pos['qty'] if pos['qty'] else price
        else:
            pos = {'sym': sym, 'qty': qty, 'entry': price, 'opened': time.time(), 'status': 'open'}
            pf['positions'].append(pos)
        pf['cash'] -= cost
        pf['trades'].append({'ts': datetime.now(timezone.utc).isoformat(), 'sym': sym, 'action': 'buy', 'cost': cost, 'px': price, 'qty': qty})
    elif delta_usd < -1 and pos:
        gross_target = min(-delta_usd, pos['qty'] * price)
        qty = gross_target / price
        gross = qty * price
        net = gross * (1-COST)
        pf['cash'] += net
        pf['realized'] += net - qty * pos['entry']
        pos['qty'] -= qty
        pf['trades'].append({'ts': datetime.now(timezone.utc).isoformat(), 'sym': sym, 'action': 'sell', 'net': net, 'px': price, 'qty': qty})
        if pos['qty'] < 1e-10:
            pf['positions'].remove(pos)


def rebalance(pf):
    eq = value(pf)
    sel, rets = top2()
    if len(sel) < 2:
        return False, {}
    target = eq / 2
    # sell/trim assets outside target first
    for p in list(pf['positions']):
        cur = p['qty'] * px(p['sym'])
        desired = target if p['sym'] in sel else 0
        trade(p['sym'], desired - cur, pf)
    # buy/top up targets
    for s in sel:
        p = next((x for x in pf['positions'] if x['sym'] == s), None)
        cur = p['qty'] * px(s) if p else 0
        trade(s, target - cur, pf)
    pf['last_rebalance'] = time.time()
    pf['last_selection'] = sel
    pf['last_returns'] = rets
    pf.setdefault('history', []).append({'ts': datetime.now(timezone.utc).isoformat(), 'selection': sel, 'equity_before': eq, 'returns5d': rets})
    save(pf)
    return True, rets


def cycle():
    pf = load()
    if time.time() - pf.get('last_rebalance', 0) >= INTERVAL:
        ok, rets = rebalance(pf)
        if ok:
            print('PT6 rebalance', pf.get('last_selection'), flush=True)
    else:
        save(pf)


if __name__ == '__main__':
    while True:
        try:
            cycle()
        except Exception as e:
            print('pt6 err', repr(e), flush=True)
        time.sleep(900)
