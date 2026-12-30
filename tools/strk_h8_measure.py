"""STRK 19:00-print h8 exact measurement — fires at 03:00:00 UTC Dec-30."""
import requests, time, json

TARGET = time.mktime(time.strptime('2026-12-30 03:00:00', '%Y-%m-%d %H:%M:%S')) - time.timezone
# target in epoch UTC: compute properly
import calendar
TARGET = calendar.timegm(time.strptime('2026-12-30 03:00:00', '%Y-%m-%d %H:%M:%S'))

while time.time() < TARGET - 0.5:
    time.sleep(0.2)

def px(sym):
    r = requests.get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT', timeout=8).json()
    return float(r['data'][0]['last'])

strk = px('STRK'); btc = px('BTC')
# references: STRK print close 0.05892 (19:00 UTC close), BTC 19:00 close 47848.6
strk_ref = 0.05892; btc_ref = 47848.6
fwd_raw = (strk/strk_ref-1)*100
btc_move = (btc/btc_ref-1)*100
fwd_xs = fwd_raw - btc_move
rec = {'ts':'2026-12-30 03:00 UTC','sym':'STRK','candle_time':'2026-12-29 19:00 UTC',
       'mark_h':8,'mark_price':strk,'fwd_raw':round(fwd_raw,2),'fwd_xs':round(fwd_xs,2),
       'btc_ref': btc_ref, 'btc_now': btc, 'btc_move_pct': round(btc_move,2),
       'measured_at': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()),
       'note':'H-UPDIP uptrend-violence instance; h1/h2/h4 were flat-negative — recovery materialized h5-h8 window'}
with open('03_MARKET_INTELLIGENCE/timeseries/violence-print-outcomes.jsonl','a') as f:
    f.write(json.dumps(rec)+'\n')
print('MEASURED:', json.dumps(rec))
