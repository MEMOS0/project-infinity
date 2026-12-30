"""Trade analytics — realized performance, cost drag, timing/quality metrics from PT1 ledger."""
import json, sys, os
from collections import defaultdict

def load():return json.load(open('09_PORTFOLIOS/Paper_Trading/PT1-ledger.json'))
def summary():
 led=load();trades=led.get('trades',[]);closed=[t for t in trades if str(t.get('action','')).startswith('close')]
 by=defaultdict(float);wins=0;costs=0;gross=0
 rows=[]
 for t in closed:
  pnl=float(t.get('pnl') or 0);by[t['sym']]+=pnl;wins+=pnl>0
  costs+=float(t.get('exit_cost') or 0)+float(t.get('entry_cost_alloc') or 0)
  gross+=abs(pnl)
  rows.append((t['ts'][:16],t['sym'],t['action'],round(pnl,4),t.get('reason','')[:60]))
 realized=sum(by.values())
 return {'closed_legs':len(closed),'winrate':wins/len(closed) if closed else None,'realized':realized,'costs_closed_legs':costs,'by_sym':dict(by),'rows':rows}
if __name__=='__main__':
 print(json.dumps(summary(),indent=1))
