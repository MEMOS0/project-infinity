"""Passive wick-and-reclaim event logger — measurement only, no trading.
Event: completed hourly candle where low <= open * (1 - 1.5%) AND close in upper 50% of candle range.
Forward outcomes measured at +1h/+4h/+12h/+24h by the outcomes loop pattern."""
import json, os, sys, time, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import candles

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, '03_MARKET_INTELLIGENCE', 'timeseries', 'wick-reclaim-events.jsonl')
UNI = ['BTC','ETH','SOL','XRP','DOGE','ADA','LINK','AVAX','DOT','NEAR','SUI','TAO','ZEC','ALGO','STRK','PEPE','UNI','FIL']

def seen_keys():
    keys = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            try:
                d = json.loads(l)
                keys.add((d['sym'], d['candle_ts']))
            except Exception:
                pass
    return keys

def scan_once():
    keys = seen_keys()
    new = 0
    for sym in UNI:
        try:
            cs = candles(sym, '1h', 4)
        except Exception:
            continue
        for c in cs[:-1]:  # completed only
            if (sym, c['ts']) in keys:
                continue
            rng = c['h'] - c['l']
            if rng <= 0:
                continue
            depth = (c['l'] / c['o'] - 1) * 100
            closepos = (c['c'] - c['l']) / rng
            if depth <= -1.5 and closepos >= 0.5:
                ev = dict(sym=sym, candle_ts=c['ts'],
                          candle_time=datetime.datetime.fromtimestamp(c['ts']/1000, tz=datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
                          open=c['o'], low=c['l'], close=c['c'], high=c['h'],
                          depth_pct=round(depth, 2), close_pos_in_range=round(closepos, 2),
                          detected_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'))
                with open(OUT, 'a') as f:
                    f.write(json.dumps(ev) + '\n')
                print('WICK-RECLAIM:', sym, ev['candle_time'], 'depth', ev['depth_pct'], 'closepos', ev['close_pos_in_range'])
                new += 1
    if not new:
        print('scan clean', datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M'))

if __name__ == '__main__':
    scan_once()
