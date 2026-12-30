"""Collect OKX long/short account ratios — retail positioning crowding per coin."""
import json, os, sys, time, urllib.request

OUT = '03_MARKET_INTELLIGENCE/timeseries/lsratio.jsonl'
CCYS = ['BTC','ETH','SOL','XRP','DOGE','ADA','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','LINK','AVAX','UNI','LTC','FIL','ATOM']

def get(u):
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0'}), timeout=10).read())
    except Exception:
        return None

def run():
    row = {'ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
    got = 0
    for ccy in CCYS:
        d = get(f'https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy={ccy}&period=1H')
        if d and d.get('data'):
            try:
                row[ccy] = float(d['data'][0][1])
                got += 1
            except Exception:
                pass
        time.sleep(0.15)
    if got:
        tmp = OUT + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(json.dumps(row) + '\n')
        # append via concat: read-modify-write not needed for jsonl single-writer append; simplest atomic-ish
        with open(OUT, 'a', encoding='utf-8') as f:
            f.write(json.dumps(row) + '\n')
        os.remove(tmp)
        print('lsratio logged', got)
    else:
        print('no data')

if __name__ == '__main__':
    run()
