"""Universe pulse scanner — detects anomalies in specialist universe each cycle."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scan import scan24h, candles, fmt

UNIVERSE = ['BTC','ETH','TAO','ZEC','NEAR','SUI','ALGO','SOL','HYPE']

def pulse():
    rows = {r['sym']: r for r in scan24h()}
    alerts = []
    for sym in UNIVERSE:
        r = rows.get(sym)
        if not r: continue
        # 1h momentum from candles
        try:
            cs = candles(sym, '1H', 6)
            mom1 = (cs[-1]['c']/cs[-2]['c']-1)*100
            mom3 = (cs[-1]['c']/cs[-4]['c']-1)*100
            vol_now = cs[-1]['vol']; vol_avg = sum(c['vol'] for c in cs[-6:-1])/5
            vratio = vol_now/vol_avg if vol_avg else 0
            if abs(mom1) > 1.5: alerts.append(f"{sym} 1h {mom1:+.1f}%")
            if vratio > 3: alerts.append(f"{sym} vol-spike {vratio:.1f}x")
            print(f"{sym:<5} ${r['price']:<10.4g} 24h{r['chg']:+.1f}% 1h{mom1:+.2f}% 3h{mom3:+.2f}% vol{vratio:.1f}x")
        except Exception as e: print(f"{sym}: err")
    if alerts: print("ALERTS:", ' | '.join(alerts))

if __name__ == '__main__':
    pulse()
