"""Generate the owner morning report from persistent trading state.
Keeps reporting measured and reproducible rather than memory-based."""
import json, os, sys, glob, urllib.request
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from scan import candles
import portfolios

LEDGER = '09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'


def price(sym):
    try:
        return candles(sym, '1H', 1)[-1]['c']
    except Exception:
        return None


def usdtry():
    try:
        d = json.loads(urllib.request.urlopen('https://open.er-api.com/v6/latest/USD', timeout=10).read())
        return float(d['rates']['TRY'])
    except Exception:
        return None


def main():
    led = json.load(open(LEDGER))
    syms = sorted({p['sym'] for p in led.get('positions', [])} | {'BTC','TAO','NEAR','ZEC','ALGO','STRK'})
    px = {s: price(s) for s in syms}
    posval = sum(p['qty'] * (px.get(p['sym']) or p['entry']) for p in led.get('positions', []))
    total = led['cash_usd'] + posval
    closed_costs = sum((t.get('entry_cost_alloc') or 0) + (t.get('exit_cost') or 0) for t in led.get('trades', []))
    open_costs = sum((p.get('qty') or 0) * (p.get('entry') or 0) * 0.0015 for p in led.get('positions', []))
    total_costs = closed_costs + open_costs
    print('# PROJECT INFINITY MORNING REPORT DATA')
    print('generated_utc', datetime.now(timezone.utc).isoformat())
    print('initial_capital_usd', led.get('initial_capital_usd'))
    print('cash_usd', round(led['cash_usd'], 4))
    print('position_value_usd', round(posval, 4))
    print('total_usd', round(total, 4))
    fx = usdtry()
    print('usdtry', fx)
    if fx:
        print('starting_balance_try', round(led.get('initial_capital_usd', 200) * fx, 2))
        print('current_balance_try', round(total * fx, 2))
    print('net_pnl_usd', round(total - led.get('initial_capital_usd', 200), 4))
    print('net_pnl_pct', round((total / led.get('initial_capital_usd', 200) - 1) * 100, 3))
    print('estimated_total_costs_usd', round(total_costs, 4))
    print('estimated_total_costs_try', round(total_costs * fx, 2) if fx else None)
    print('\n## prices')
    for s, v in px.items(): print(s, v)
    print('\n## open positions')
    print(json.dumps(led.get('positions', []), indent=1))
    print('\n## trades')
    print(json.dumps(led.get('trades', []), indent=1))
    print('\n## parallel portfolios')
    for pid in ['PT2','PT3','PT4','PT5']:
        pf = portfolios.load(pid)
        if pf:
            print(pid, pf.get('name'), 'value', round(portfolios.eval_value(pf), 4), 'cash', pf.get('cash'), 'realized', round(pf.get('realized', 0), 4), 'positions', len([p for p in pf.get('positions', []) if p.get('status','open')=='open']))
    print('\n## recent guardian events')
    ev = '15_OPERATIONS/guardian-events.jsonl'
    if os.path.exists(ev):
        print(''.join(open(ev).readlines()[-20:]))
    print('\n## latest research files')
    files = sorted(glob.glob('02_RESEARCH/*.md') + glob.glob('10_DECISIONS/analysis/*.md') + glob.glob('10_DECISIONS/postmortems/*.md'), key=os.path.getmtime, reverse=True)
    for f in files[:15]: print(f, datetime.fromtimestamp(os.path.getmtime(f), timezone.utc).isoformat())

if __name__ == '__main__':
    main()
