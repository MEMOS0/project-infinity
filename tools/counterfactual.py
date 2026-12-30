"""counterfactual tracker — measures post-exit outcomes vs alternatives"""
import json, os, sys
sys.path.insert(0,'tools')
import urllib.request
from datetime import datetime, timezone

def getx(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=12).read())

TRACKER = '10_DECISIONS/counterfactuals.json'

def register_exit(sym, exit_px, frac, reason):
    data = json.load(open(TRACKER)) if os.path.exists(TRACKER) else []
    data.append({'sym': sym, 'exit_px': exit_px, 'frac': frac, 'reason': reason, 'exit_ts': datetime.now(timezone.utc).isoformat(), 'checks': {}})
    json.dump(data, open(TRACKER,'w'), indent=1)

def check():
    if not os.path.exists(TRACKER): return print('no exits tracked')
    data = json.load(open(TRACKER))
    cmap = {'TAO':'bittensor','NEAR':'near','ZEC':'zcash'}
    for ex in data:
        px = getx(f"https://api.coingecko.com/api/v3/simple/price?ids={cmap[ex['sym']]}&vs_currencies=usd")[cmap[ex['sym']]]['usd']
        now = datetime.now(timezone.utc)
        elapsed_h = (now - datetime.fromisoformat(ex['exit_ts'])).total_seconds()/3600
        diff = (px/ex['exit_px']-1)*100
        verdict = 'exit-correct' if diff < -1 else 'exit-costly' if diff > 1 else 'neutral'
        print(f"{ex['sym']} exit @{ex['exit_px']} ({elapsed_h:.1f}h ago): now {px} ({diff:+.1f}%) — {verdict} | {ex['reason'][:50]}")

if __name__ == '__main__':
    check()
