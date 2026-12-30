import json,sys,math,statistics,os,time
sys.path.insert(0,'tools')
from scan import candles
from scipy.stats import pearsonr
BASE='03_MARKET_INTELLIGENCE/timeseries'
SYMS=['BTC','ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI','ALGO','STRK','VVV']
FILES=[('intuition-shadow-v02.jsonl','v02'),('intuition-shadow-v03.jsonl','v03'),('intuition-shadow-v04.jsonl','v04'),('intuition-shadow-v05.jsonl','v05'),('intuition-shadow-v06.jsonl','v06')]

LOCK_PATH=f'{BASE}/intuition-validation-rigorous.lock'
try:
 import msvcrt
 try:_lock=open(LOCK_PATH,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
def getscore(sc):
 for k,v in sc.items():
  if k.startswith('score'):
   try:return float(v)
   except:return None

def close_at(m,ts):
 if ts in m:return m[ts]['c']
 z=[t for t in m if abs(t-ts)<=1800]
 return m[min(z,key=lambda x:abs(x-ts))]['c'] if z else None
cs={s:{c['ts']//1000:c for c in candles(s,'1H',90) if c.get('confirm',1)==1} for s in SYMS}
out={}
for fn,model in FILES:
 rows=[json.loads(l) for l in open(f'{BASE}/{fn}') if l.strip()]
 out[model]={'rows':len(rows)}
 for h in [1,4]:
  # select rows spaced at least horizon; greedy forward ordering
  sel=[];last=-10**18
  for r in rows:
   ft=r.get('feature_ts') or 0
   if ft-last>=h*3600:
    sel.append(r);last=ft
  cors=[];ls=[];details=[]
  for r in sel:
   ft=r.get('feature_ts');pairs=[]
   for sym,sc in (r.get('scores') or {}).items():
    score=getscore(sc)
    if sym not in cs or score is None:continue
    a=close_at(cs[sym],ft);b=close_at(cs[sym],ft+h*3600);ba=close_at(cs['BTC'],ft);bb=close_at(cs['BTC'],ft+h*3600)
    if a and b and ba and bb:
     ret=(b/a-1)*100-(bb/ba-1)*100;pairs.append((sym,score,ret))
   if len(pairs)>=6:
    try:c,p=pearsonr([x[1] for x in pairs],[x[2] for x in pairs]);cors.append(c)
    except:pass
    sp=sorted(pairs,key=lambda x:x[1]);bottom=sp[:2];top=sp[-2:]
    lsr=statistics.mean(x[2] for x in top)-statistics.mean(x[2] for x in bottom);ls.append(lsr)
    details.append({'ft':ft,'corr':round(c,3),'ls_pp':round(lsr,2),'top':[x[0] for x in top],'bottom':[x[0] for x in bottom]})
  out[model][f'fwd{h}h_rigorous']={'row_n':len(cors),'mean_row_corr':round(statistics.mean(cors),3) if cors else None,'median_row_corr':round(statistics.median(cors),3) if cors else None,'positive_corr_rows':sum(x>0 for x in cors),'mean_top2_bottom2_pp':round(statistics.mean(ls),3) if ls else None,'positive_ls_rows':sum(x>0 for x in ls),'details':details[-5:]}
print(json.dumps(out,indent=2,default=lambda x:int(x) if hasattr(x,"item") else str(x)))
open(f'{BASE}/intuition-validation-rigorous.json','w').write(json.dumps({'models':out},indent=2,default=lambda x:int(x) if hasattr(x,'item') else str(x)))
