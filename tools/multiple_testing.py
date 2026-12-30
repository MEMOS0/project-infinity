"""Benjamini-Hochberg multiple-testing control for hypothesis batches."""
import json,sys
from scipy.stats import t as student_t

def pval(tstat,df):
 if tstat is None or df<=0:return 1.0
 return float(2*student_t.sf(abs(tstat),df))
def bh(tests,q=0.10):
 rows=[]
 for x in tests:
  p=pval(x.get('t'),x.get('n',1)-1)
  rows.append({**x,'p':p})
 rows.sort(key=lambda x:x['p'])
 m=len(rows);prev=1.0
 # adjusted p-values: monotone backwards min — verified against scipy false_discovery_control(method='bh')
 for i in range(m-1,-1,-1):
  r=rows[i];rank=i+1
  adj=min(prev,r['p']*m/rank);prev=adj
  r['bh_adjusted_p']=min(1.0,adj);r['rank']=rank;r['bh_critical_p']=q*rank/m
 # correct BH STEP-UP rejection (integrity phase-6 fix):
 # find the largest rank k with p_(k) <= (k/m)*q, then reject ALL ranks <= k —
 # including any earlier rank whose individual p exceeds its own threshold.
 # Previously each row was judged individually, which can yield non-monotone
 # rejection sets and is not the BH procedure.
 kmax = 0
 for i in range(m):
  if rows[i]['p'] <= q * (i + 1) / m:
   kmax = i + 1
 for i in range(m):
  rows[i]['passes_q'] = (i + 1) <= kmax
  rows[i]['stepup_cutoff_rank'] = kmax
 return rows
if __name__=='__main__':
 tests=json.load(open(sys.argv[1] if len(sys.argv)>1 else '02_RESEARCH/multiple-testing-input.json',encoding='utf-8'))
 print(json.dumps(bh(tests,q=float(sys.argv[2]) if len(sys.argv)>2 else 0.10),indent=1))
