"""Backfill deep funding-rate history from OKX public API — ML-002 v1 feature database.
Pages backwards per symbol, appends to funding-history-deep.jsonl. Resumable: tracks earliest ts per symbol.
"""
import json, os, sys, time, requests

BASE = '03_MARKET_INTELLIGENCE/timeseries'
OUT = f'{BASE}/funding-history-deep.jsonl'
STATE = f'{BASE}/funding-backfill-state.json'
SYMS = ['BTC','ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI','LTC','ATOM','XLM','FIL']
PAGES_PER_RUN = 30  # ~30*33 days per symbol per run max, rate-limit friendly

def load_state():
    try: return json.load(open(STATE))
    except Exception: return {}

def save_state(st):
    tmp = STATE + '.tmp'
    json.dump(st, open(tmp,'w'))
    os.replace(tmp, STATE)

def fetch_page(inst, after=None):
    params = {'instId': inst, 'limit': 100}
    if after: params['after'] = after
    for attempt in range(3):
        try:
            r = requests.get('https://www.okx.com/api/v5/public/funding-rate-history', params=params, timeout=10)
            return r.json().get('data', [])
        except Exception:
            time.sleep(2)
    return []

def main():
    state = load_state()
    new_rows = []
    for sym in SYMS:
        inst = f'{sym}-USDT-SWAP'
        after = state.get(sym)  # earliest fundingTime we have so far (str) — continue backwards from there
        for _ in range(PAGES_PER_RUN):
            rows = fetch_page(inst, after)
            if not rows: break
            # API returns newest-first; when paging with after, we get older rows
            batch = []
            for row in rows:
                ft = row['fundingTime']
                if after and int(ft) >= int(after):
                    continue
                batch.append({'sym': sym, 'fundingTime': int(ft), 'fundingRate': float(row['fundingRate'])})
            if not batch:
                break
            new_rows.extend(batch)
            after = str(min(x['fundingTime'] for x in batch))
            state[sym] = after
            time.sleep(0.25)  # rate-limit friendly
        print(sym, 'reached', after, flush=True)
    if new_rows:
        with open(OUT, 'a') as f:
            for x in new_rows:
                f.write(json.dumps(x) + '\n')
    save_state(state)
    print('total new rows', len(new_rows))

if __name__ == '__main__':
    main()
