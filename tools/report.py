"""Morning report generator — assembles portfolio state, trades, research summary."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import scan24h
from datetime import datetime, timezone

def generate():
    l = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
    rows = {r['sym']: r for r in scan24h()}
    total = l['cash_usd']
    lines = []
    lines.append(f"PORTFOLIO STATE — {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}")
    lines.append(f"cash: ${l['cash_usd']:.2f}")
    for p in l['positions']:
        if p['status'] != 'open': continue
        px = rows.get(p['sym'], {}).get('price', p['entry'])
        val = p['qty']*px
        total += val
        pnl_usd = val - p['cost_usd']
        lines.append(f"  {p['id']} {p['sym']}: {p['qty']:.3f} @ {p['entry']} → now {px:.4g} = ${val:.2f} ({pnl_usd:+.2f}, {(px/p['entry']-1)*100:+.2f}%)")
    lines.append(f"TOTAL: ${total:.2f} (start $200.00, net {total-200:+.2f}, {(total/200-1)*100:+.2f}%)")
    print('\n'.join(lines))
    return total

if __name__ == '__main__':
    generate()
