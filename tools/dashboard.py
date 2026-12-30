"""one-shot comprehensive dashboard"""
import sys, json
sys.path.insert(0,'tools')
import urllib.request
from scan import candles
from datetime import datetime, timezone

def getx(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(req, timeout=12).read())

def dash():
    now = datetime.now(timezone.utc).strftime('%H:%M UTC')
    print(f"=== PROJECT_INFINITY DASHBOARD — {now} ===\n")
    
    # positions
    ledger = json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
    cash = ledger['cash_usd']
    total_pos = 0
    cmap = {'TAO':'bittensor','NEAR':'near','ZEC':'zcash'}
    print("POSITIONS:")
    for p in ledger['positions']:
        px = getx(f"https://api.coingecko.com/api/v3/simple/price?ids={cmap[p['sym']]}&vs_currencies=usd")[cmap[p['sym']]]['usd']
        val = p['qty'] * px
        pnl = (px/p['entry']-1)*100
        total_pos += val
        print(f"  {p['sym']}: ${val:.2f} ({pnl:+.1f}%) entry {p['entry']}")
    total = cash + total_pos
    print(f"  CASH: ${cash:.2f}")
    print(f"  TOTAL: ${total:.2f} ({(total/200-1)*100:+.2f}%)\n")
    
    # market
    print("MARKET:")
    for sym in ['BTC','ETH','ZEC','SUI','ALGO']:
        cs = candles(sym,'1H',2)
        chg = (cs[-1]['c']/cs[-2]['c']-1)*100
        print(f"  {sym}: ${cs[-1]['c']:.4g} 1h{chg:+.2f}%")
    
    # key levels
    print("\nKEY LEVELS:")
    tao = candles('TAO','1H',1)
    near = candles('NEAR','1H',1)
    zec = candles('ZEC','1H',1)
    print(f"  TAO inv $181: {(tao[-1]['c']/181-1)*100:.1f}% away")
    print(f"  NEAR inv $2.14: {(near[-1]['c']/2.14-1)*100:.1f}% away | pivot $2.31: {(near[-1]['c']/2.31-1)*100:+.1f}%")
    print(f"  ZEC zone-A 770: {(zec[-1]['c']/770-1)*100:+.1f}% | breakout 825: {(825/zec[-1]['c']-1)*100:+.1f}%")
    
    # fear/greed
    try:
        fng = getx('https://api.alternative.me/fng/?limit=1')
        print(f"\nFEAR/GREED: {fng['data'][0]['value']} ({fng['data'][0]['value_classification']})")
    except: pass

if __name__ == '__main__': dash()
