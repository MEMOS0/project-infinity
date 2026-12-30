"""Rigorous row-thinned intuition validation: avoids counting 15-minute overlapping rows as independent evidence."""
import json,sys,statistics,os,time
sys.path.insert(0,os.path.dirname(__file__))
from scan import candles
from scipy.stats import pearsonr
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/intuition-validation-rigorous.json';LOCK_PATH=f'{BASE}/intuition-validation-rigorous.lock'
SYMS=['BTC','ETH','SOL','XRP','DOGE','ADA','BCH','DOT','SUI','NEAR','TAO','ZEC','PEPE','UNI','ALGO','STRK','VVV']
FILES=[('intuition-shadow-v02.jsonl','v02'),('intuition-shadow-v03.jsonl','v03'),('intuition-shadow-v04.jsonl','v04'),('intuition-shadow-v05.jsonl','v05'),('intuition-shadow-v06.jsonl','v06')]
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

def cycle():
 cs={s:{c['ts']//1000:c for c in candles(s,'1H',90) if c.get('confirm',1)==1} for s in SYMS}
 out={}
 for fn,model in FILES:
  try:rows=[json.loads(l) for l in open(f'{BASE}/{fn}') if l.strip()]
  except:rows=[]
  out[model]={'rows':len(rows)}
  for h in [1,4]:
   sel=[];last=-10**18
   for r in rows:
    ft=r.get('feature_ts') or 0
    if ft-last>=h*3600:sel.append(r);last=ft
   cors=[];ls=[];details=[]
   for r in sel:
    ft=r.get('feature_ts');pairs=[]
    for sym,sc in (r.get('scores') or {}).items():
     score=getscore(sc)
     if sym not in cs or score is None:continue
     a=close_at(cs[sym],ft);b=close_at(cs[sym],ft+h*3600);ba=close_at(cs['BTC'],ft);bb=close_at(cs['BTC'],ft+h*3600)
     if a and b and ba and bb:pairs.append((sym,score,(b/a-1)*100-(bb/ba-1)*100))
    if len(pairs)>=6:
     try:c,p=pearsonr([x[1] for x in pairs],[x[2] for x in pairs]);cors.append(float(c))
     except:pass
     sp=sorted(pairs,key=lambda x:x[1]);lsr=statistics.mean(x[2] for x in sp[-2:])-statistics.mean(x[2] for x in sp[:2]);ls.append(float(lsr))
     details.append({'ft':int(ft),'corr':round(float(c),3),'ls_pp':round(float(lsr),2),'top':[x[0] for x in sp[-2:]],'bottom':[x[0] for x in sp[:2]]})
   out[model][f'fwd{h}h_rigorous']={'row_n':len(cors),'mean_row_corr':round(statistics.mean(cors),3) if cors else None,'median_row_corr':round(statistics.median(cors),3) if cors else None,'positive_corr_rows':sum(x>0 for x in cors),'mean_top2_bottom2_pp':round(statistics.mean(ls),3) if ls else None,'positive_ls_rows':sum(x>0 for x in ls),'details':details[-5:]}
 json.dump({'models':out},open(OUT,'w'),indent=1)
 print('rigorous intuition validation written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('rigorous intuition validation err',repr(e),flush=True)
  time.sleep(900)
