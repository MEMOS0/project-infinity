"""Premium-breakout forward-validation harness.
Detects BTC breakouts in real-time, classifies by Coinbase premium sign at breakout time,
measures outcomes at fixed horizons (+20m, +1h, +2h). Forward-only collection.
Instance definitions pre-registered in 02_RESEARCH/premium-breakout-forward-log.md.
"""
import requests, time, json, os

OUT = '03_MARKET_INTELLIGENCE/timeseries/premium-breakout-instances.jsonl'
STATE = '03_MARKET_INTELLIGENCE/timeseries/premium-breakout-state.json'

def cb_premium():
    try:
        r1 = requests.get('https://api.coinbase.com/v2/prices/BTC-USD/spot', timeout=8).json()
        cb = float(r1['data']['amount'])
        r2 = requests.get('https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT', timeout=8).json()
        okx = float(r2['data'][0]['last'])
        return cb, okx, (cb/okx - 1)*10000
    except Exception:
        return None, None, None

def btc_now():
    try:
        r = requests.get('https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT', timeout=8).json()
        return float(r['data'][0]['last'])
    except Exception:
        return None

def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {'rolling_high': 0, 'high_ts': 0, 'instances': [], 'pending_marks': []}

def save_state(s):
    json.dump(s, open(STATE, 'w'), indent=1)

def log_instance(rec):
    with open(OUT, 'a') as f:
        f.write(json.dumps(rec) + '\n')

def main():
    st = load_state()
    while True:
        now = time.time()
        px = btc_now()
        if px is None:
            time.sleep(20); continue
        # rolling 4h high tracking
        if now - st['high_ts'] > 4*3600:
            st['rolling_high'] = px
            st['high_ts'] = now
        # breakout detection: price exceeds rolling high by 0.3%
        if st['rolling_high'] > 0 and px > st['rolling_high'] * 1.003:
            cb, okx, prem = cb_premium()
            inst = {
                'ts': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime()),
                'ts_epoch': now,
                'breakout_px': px,
                'prior_high': st['rolling_high'],
                'premium_bp': prem,
                'premium_sign': 'negative' if (prem is not None and prem < 0) else 'positive' if prem is not None else 'unknown',
                'marks': {}
            }
            st['instances'].append(inst)
            st['pending_marks'].append({'idx': len(st['instances'])-1, 't0': now, 'px0': px})
            log_instance({'event': 'breakout_detected', **inst})
            st['rolling_high'] = px  # reset reference to avoid duplicate instances
            st['high_ts'] = now
        if px > st['rolling_high']:
            st['rolling_high'] = px
            st['high_ts'] = now
        # outcome marks at fixed horizons
        for pm in list(st['pending_marks']):
            elapsed = now - pm['t0']
            inst = st['instances'][pm['idx']]
            for hname, hsec in [('m20', 1200), ('h1', 3600), ('h2', 7200)]:
                if hname not in inst['marks'] and elapsed >= hsec:
                    inst['marks'][hname] = {
                        'px': px,
                        'fwd_pct': round((px/pm['px0']-1)*100, 3),
                        'marked_at': time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())
                    }
                    log_instance({'event': f'mark_{hname}', 'instance_ts': inst['ts'],
                                  'premium_sign': inst['premium_sign'], 'fwd_pct': inst['marks'][hname]['fwd_pct']})
            if all(k in inst['marks'] for k in ['m20','h1','h2']):
                st['pending_marks'].remove(pm)
        save_state(st)
        time.sleep(20)

if __name__ == '__main__':
    main()
