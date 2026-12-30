"""Direct primary-chain TAO storage collector.
Uses substrate-interface; no reliance on secondary burn trackers for critical accounting.
"""
import json,os,sys,time
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-chain-state.jsonl';LOCK=f'{BASE}/tao-chain-state.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
RAO=1e9

def cycle():
 from substrateinterface import SubstrateInterface
 s=SubstrateInterface(url='https://entrypoint-finney.opentensor.ai')
 head=s.get_chain_head();block=s.get_block_number(head)
 def q(fn,mod='SubtensorModule'):
  try:return s.query(module=mod,storage_function=fn).value
  except Exception:return None
 def rao(x):return None if x is None else x/RAO
 lam=q('FlowPriceMaturityLambda')
 lam_bits=lam.get('bits') if isinstance(lam,dict) else lam
 rec={'ts':datetime.now(timezone.utc).isoformat(),'block':block,'runtime_spec':getattr(s,'runtime_version',None),
  'total_tao_burned':rao(q('TotalTaoBurned')),'total_tao_recycled':rao(q('TotalTaoRecycled')),
  'balances_total_issuance':rao(s.query(module='Balances',storage_function='TotalIssuance').value),
  'subtensor_total_issuance':rao(q('TotalIssuance')),
  'issuance_accounting_gap':rao(q('IssuanceAccountingGap')),
  'tao_burned_last_block':rao(q('TaoBurnedLastBlock')),'pool_liquidity_tax_bps':q('PoolLiquidityTaxBps'),
  'flow_gate_enabled':q('FlowGateEnabled'),'price_gate_enabled':q('PriceGateEnabled'),
  'flow_price_maturity_lambda_bits':lam_bits,'flow_price_maturity_lambda':(lam_bits/(2**64) if isinstance(lam_bits,int) else None),
  'flow_price_liquidity_k_tao':rao(q('FlowPriceLiquidityK')),'emission_bar_rank':q('EmissionBarRank')}
 if rec['subtensor_total_issuance'] is not None and rec['balances_total_issuance'] is not None and rec['total_tao_burned'] is not None:
  rec['accounting_gap_check_tao']=rec['subtensor_total_issuance']-rec['balances_total_issuance']-rec['total_tao_burned']
 prev=None
 try:
  lines=open(OUT).read().strip().splitlines()
  if lines:prev=json.loads(lines[-1])
 except Exception:pass
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 if prev:
  changes=[]
  for k in ['flow_gate_enabled','price_gate_enabled','flow_price_maturity_lambda','flow_price_liquidity_k_tao','pool_liquidity_tax_bps','emission_bar_rank']:
   if prev.get(k)!=rec.get(k):changes.append({'field':k,'old':prev.get(k),'new':rec.get(k)})
  if changes:
   with open(f'{BASE}/tao-chain-alerts.jsonl','a') as f:f.write(json.dumps({'ts':rec['ts'],'block':block,'changes':changes})+'\n')
 print('tao chain state',block,rec['total_tao_burned'],rec['flow_price_liquidity_k_tao'],flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao chain state err',repr(e),flush=True)
  time.sleep(300)
