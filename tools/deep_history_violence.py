"""Deep-history violence study — fetch ~45d hourly candles, detect violence prints backward,
measure h24 raw/xs outcomes. Attacks the 2-episode problem with much larger episode count.
Caveats: spot candles (not perp), no funding/oi context, detection-only backward."""
import json, os, subprocess, time

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '02_RESEARCH', 'deep-history-violence-study.json')
CACHE = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'candle-cache-deep')
os.makedirs(CACHE, exist_ok=True)

SYMS = ['BTC','ETH','SOL','NEAR','TAO','STRK','ZEC','ALGO','ATOM','FIL','ADA','AVAX','DOT','LINK','XLM']

def fetch_deep(sym, pages=12):
    fp = os.path.join(CACHE, f'{sym}-1H-deep.json')
    if os.path.exists(fp):
        return json.load(open(fp))
    rows = []
    after = None
    for p in range(pages):
        url = f'https://www.okx.com/api/v5/market/candles?instId={sym}-USDT&bar=1H&limit=100'
        if after:
            url += f'&after={after}'
        try:
            out = subprocess.check_output(['curl','-s','--max-time','10',url]).decode()
            d = json.loads(out)['data']
        except Exception:
            break
        if not d:
            break
        for c in d:
            rows.append(dict(ts=int(c[0]), o=float(c[1]), h=float(c[2]), l=float(c[3]), c=float(c[4]), vol=float(c[6])))
        after = d[-1][0]
        time.sleep(0.25)
    # dedupe + sort ascending
    seen = {}
    for r in rows:
        seen[r['ts']] = r
    rows = [seen[k] for k in sorted(seen)]
    json.dump(rows, open(fp,'w'))
    return rows

def run():
    data = {}
    for s in SYMS:
        data[s] = fetch_deep(s)
        print(s, len(data[s]), 'hours', time.strftime('%m-%d', time.gmtime(data[s][0]['ts']/1000)) if data[s] else '')
    btc = data['BTC']
    btcmap = {c['ts']: c for c in btc}
    # violence detection: r1 <= -1.5% on hourly close, volume z vs trailing 30d mean (rough vz via rolling mean/std)
    episodes = []
    for s in SYMS:
        if s == 'BTC':
            continue
        rows = data[s]
        vols = [r['vol'] for r in rows]
        for i in range(48, len(rows) - 24):
            r = rows[i]
            prev = rows[i-1]
            r1 = (r['c']/prev['c'] - 1) * 100
            if r1 > -1.5:
                continue
            hist = vols[max(0,i-720):i]
            if len(hist) < 100:
                continue
            mv = sum(hist)/len(hist)
            sd = (sum((x-mv)**2 for x in hist)/len(hist)) ** 0.5 or 1
            vz = (r['vol'] - mv) / sd
            # outcome h24
            fut = rows[i+24]
            raw = (fut['c']/r['c'] - 1) * 100
            # xs vs btc
            b0 = btcmap.get(r['ts']); b1 = btcmap.get(fut['ts'])
            xs = None
            if b0 and b1:
                xs = raw - ((b1['c']/b0['c'] - 1) * 100)
            # mae over next 8h
            lows = [rows[i+k]['l'] for k in range(1, 9) if i+k < len(rows)]
            mae = (min(lows)/r['c'] - 1) * 100 if lows else None
            # r24 before print
            r24 = (r['c']/rows[i-24]['c'] - 1) * 100
            episodes.append(dict(sym=s, ts=r['ts'], time=time.strftime('%Y-%m-%d %H:%M', time.gmtime(r['ts']/1000)), r1=round(r1,2), r24=round(r24,2), vz=round(vz,2), close=r['c'], h24_raw=round(raw,2), h24_xs=round(xs,2) if xs is not None else None, mae8=round(mae,2) if mae else None))
    # cluster episodes within 3h across syms
    episodes.sort(key=lambda e: e['ts'])
    clusters = []
    for e in episodes:
        if clusters and e['ts'] - clusters[-1][-1]['ts'] <= 3*3600*1000:
            clusters[-1].append(e)
        else:
            clusters.append([e])
    ep_summary = []
    for cl in clusters:
        vals = [e['h24_xs'] for e in cl if e['h24_xs'] is not None]
        raws = [e['h24_raw'] for e in cl]
        if not vals:
            continue
        ep_summary.append(dict(time=cl[0]['time'], n=len(cl), mean_xs=round(sum(vals)/len(vals),2), mean_raw=round(sum(raws)/len(raws),2), win=round(sum(1 for x in vals if x>0)/len(vals)*100)))
    out = dict(episodes=episodes, episode_clusters=ep_summary, generated=time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()))
    json.dump(out, open(OUT,'w'), indent=1)
    print('TOTAL prints:', len(episodes), 'clusters:', len(ep_summary))
    pos = sum(1 for c in ep_summary if c['mean_xs'] > 0)
    print(f'episode clusters positive-mean-xs: {pos}/{len(ep_summary)}')
    if ep_summary:
        print('per-episode mean of means:', round(sum(c['mean_xs'] for c in ep_summary)/len(ep_summary),2))

if __name__ == '__main__':
    run()
