"""Auto-measure violence print h12 marks at exact times Dec-30."""
import requests, time, json, calendar

def px(sym):
    r = requests.get(f'https://www.okx.com/api/v5/market/ticker?instId={sym}-USDT', timeout=8).json()
    return float(r['data'][0]['last'])

JOBS = [
    # h24 marks
    ('2026-12-30 17:00:00', 'TAO', '2026-12-29 17:00 UTC', 173.36, 48055.7, 24),
    ('2026-12-30 18:00:00', 'ALGO', '2026-12-29 18:00 UTC', 0.11311, 47966.3, 24),
    ('2026-12-30 19:00:00', 'STRK', '2026-12-29 19:00 UTC', 0.05892, 47848.6, 24),
]

def ref_close(sym, candle_time_str):
    # fetch the print-candle close from history if not provided
    hh = int(candle_time_str[11:13])
    r = requests.get(f'https://www.okx.com/api/v5/market/history-candles?instId={sym}-USDT&bar=1H&limit=40', timeout=10).json()
    rows = sorted([(int(c[0]), float(c[4])) for c in r['data']])
    for ts, cl in rows:
        if time.strftime('%Y-%m-%d %H:%M', time.gmtime(ts/1000)) == candle_time_str[:16]:
            return cl
    return None

done = set()
while len(done) < len(JOBS):
    now = time.time()
    for i, (fire, sym, ct, ref, btc_ref, mh) in enumerate(JOBS):
        if i in done: continue
        target = calendar.timegm(time.strptime(fire, '%Y-%m-%d %H:%M:%S'))
        if now >= target:
            try:
                if ref is None: ref = ref_close(sym, ct)
                if btc_ref is None: btc_ref = ref_close('BTC', ct)
                p = px(sym); b = px('BTC')
                fwd_raw = (p/ref-1)*100
                btc_move = (b/btc_ref-1)*100
                rec = {'ts': fire.replace(' 00',' ').strip()+' UTC','sym': sym,'candle_time': ct,
                       'mark_h': mh,'mark_price': p,'fwd_raw': round(fwd_raw,2),'fwd_xs': round(fwd_raw-btc_move,2),
                       'measured_at': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()),
                       'note': f'exact-time h{mh} auto-mark'}
                with open('03_MARKET_INTELLIGENCE/timeseries/violence-print-outcomes.jsonl','a') as f:
                    f.write(json.dumps(rec)+'\n')
                print('MEASURED', json.dumps(rec), flush=True)
            except Exception as e:
                print('err', sym, e, flush=True)
            done.add(i)
    time.sleep(10)
