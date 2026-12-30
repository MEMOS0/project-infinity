
import sys, json; sys.path.insert(0,"tools")
from scan import candles
refs=json.load(open("01_MEMORY/instinct4-refs.json"))
tot=0
for s in ["ZEC","NEAR","TAO","ALGO"]:
    cur=candles(s,"1m",2)[-1]["c"]
    tot+=(cur/refs[s]-1)*100
btcret=(candles("BTC","1m",2)[-1]["c"]/refs["BTC"]-1)*100
basket=tot/4
print("instinct4-call4 score: basket", round(basket,2),"% vs BTC", round(btcret,2),"% | xs", round(basket-btcret,2),"pp ->", "HIT" if basket-btcret<0 else "MISS")
