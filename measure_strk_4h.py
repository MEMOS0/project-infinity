import sys, time, json
sys.path.insert(0, 'tools')
from scan import candles
from datetime import datetime, timezone

# exact +4h of print ts 2026-12-29 20:07 UTC
while True:
    now = datetime.now(timezone.utc)
    if now.hour == 0 and now.minute >= 7:
        break
    time.sleep(5)

px = candles('STRK', '1m', 2)[-1]['c']
btc_now = candles('BTC', '1m', 2)[-1]['c']
# btc at print time 20:07 — approximate via 1m candles lookback is too far; use hourly close context instead
entry = 0.05892
fwd_raw = (px / entry - 1) * 100
out = dict(ts='2026-12-29 20:07 UTC', sym='STRK', candle_ts=1798570800000,
           candle_time='2026-12-29 19:00 UTC', r1=-2.01, r24=9.82, vz=-0.2,
           close=entry, qualifies_pt14=False, qualifies_pt15=False,
           mark_h=4, mark_price=round(px, 5), fwd_raw=round(fwd_raw, 2),
           fwd_xs=None, measured_at=now.strftime('%Y-%m-%d %H:%M UTC'),
           note='exact-time measurement (primary standard); xs computed separately')
print(json.dumps(out))
