"""refresh morning report numbers before sending"""
import json, sys, os
sys.path.insert(0,'tools')
import urllib.request
from datetime import datetime, timezone

def getx(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=12).read())

# portfolio state
ledger = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
cash = ledger['cash_usd']
total_pos = 0
pos_lines = []
for p in ledger['positions']:
    cmap = {'TAO':'bittensor','NEAR':'near','ZEC':'zcash'}
    px = getx(f"https://api.coingecko.com/api/v3/simple/price?ids={cmap[p['sym']]}&vs_currencies=usd")[cmap[p['sym']]]['usd']
    val = p['qty'] * px
    pnl = (px/p['entry']-1)*100
    total_pos += val
    pos_lines.append(f"  {p['sym']}: {p['qty']:.4f} @ entry {p['entry']} -> now ${px} ({pnl:+.1f}%) = ${val:.2f}")

total = cash + total_pos
ret = (total/200-1)*100

# TRY
try:
    fx = getx('https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=try')
    try_rate = fx['tether']['try']
except:
    try_rate = 51.6

now = datetime.now(timezone.utc).strftime('%H:%M UTC')
print(f"=== UPDATED NUMBERS ({now}) ===")
print(f"Cash: ${cash:.2f}")
for l in pos_lines: print(l)
print(f"Positions value: ${total_pos:.2f}")
print(f"Total: ${total:.2f} ({ret:+.2f}%)")
print(f"TRY: {total*try_rate:,.0f} TRY")
print(f"TRY rate: {try_rate:.1f}")

# counterfactual
if os.path.exists('10_DECISIONS/counterfactuals.json'):
    cfs = json.load(open('10_DECISIONS/counterfactuals.json'))
    for cf in cfs:
        cmap = {'TAO':'bittensor','NEAR':'near','ZEC':'zcash'}
        px = getx(f"https://api.coingecko.com/api/v3/simple/price?ids={cmap[cf['sym']]}&vs_currencies=usd")[cmap[cf['sym']]]['usd']
        diff = (px/cf['exit_px']-1)*100
        print(f"Counterfactual {cf['sym']} exit @{cf['exit_px']}: now {px} ({diff:+.1f}%)")
