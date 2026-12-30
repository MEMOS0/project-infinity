"""Continuous whale-address telemetry.
Currently tracks the large OKX BTC accumulator discovered through Lookonchain. Uses mempool.space public API; no authentication.
"""
import json,os,time,urllib.request,sys
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/whale-addresses.jsonl';LOCK=f'{BASE}/whale-tracker.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass

BASE_RPCS=['https://1rpc.io/base','https://base-mainnet.public.blastapi.io','https://base.drpc.org']
BASE_CONTRACTS={'VVV':'0xacfe6019ed1a7dc6f7b508c02d1b04ec88cC21bf','sVVV':'0x321b7ff75154472b18edb199033ff4d116f340ff','diem':'0xF4d97F2da56e8c3098f3a8D538DB630A2606a024'}
BASE_WHALES=[
 {'label':'vvv-wallet-original','address':'0x68a476499327A5778fe30812DC3320A2dbA93dA4'},
 {'label':'vvv-wallet-staking-recipient','address':'0x889397cEE2d0cADAB0cfc46f7E22dA1ec4da7f6b'},
]

ADDRESSES=[{'sym':'BTC','label':'okx-accumulator-bc1qu9','address':'bc1qu9mlg6h65m7pz667ur2knc3nv6e798x09qnk34hevxl3rvc98ruqgae2uy','source':'lookonchain-87763'}]
def get(url):
 return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))
def btc_row(x):
 addr=x['address'];info=get('https://mempool.space/api/address/'+addr)
 bal=(info['chain_stats']['funded_txo_sum']-info['chain_stats']['spent_txo_sum']+info['mempool_stats']['funded_txo_sum']-info['mempool_stats']['spent_txo_sum'])/1e8
 recent=[]
 try:
  txs=get('https://mempool.space/api/address/'+addr+'/txs')[:10]
  for tx in txs:
   inn=sum((v.get('prevout') or {}).get('value',0) for v in tx.get('vin',[]) if (v.get('prevout') or {}).get('scriptpubkey_address')==addr)
   out=sum(v.get('value',0) for v in tx.get('vout',[]) if v.get('scriptpubkey_address')==addr)
   recent.append({'txid':tx.get('txid'),'time':tx.get('status',{}).get('block_time'),'net_btc':(out-inn)/1e8,'confirmed':tx.get('status',{}).get('confirmed')})
 except Exception as e:recent_error=repr(e)
 return {'ts':datetime.now(timezone.utc).isoformat(),'sym':'BTC','label':x['label'],'address':addr,'balance_btc':bal,'tx_count':info['chain_stats']['tx_count']+info['mempool_stats']['tx_count'],'funded_sum_btc':info['chain_stats']['funded_txo_sum']/1e8,'spent_sum_btc':info['chain_stats']['spent_txo_sum']/1e8,'recent':recent,'source':x['source']}

def base_call(contract,data):
 last=None
 for rpc in BASE_RPCS:
  try:
   payload={'jsonrpc':'2.0','id':1,'method':'eth_call','params':[{'to':contract,'data':data},'latest']}
   r=json.load(urllib.request.urlopen(urllib.request.Request(rpc,data=json.dumps(payload).encode(),headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'}),timeout=15))
   if r.get('result'):return int(r['result'],16)
   last=r.get('error')
  except Exception as e:last=repr(e)
 raise RuntimeError(str(last))
def balance_of(contract,addr):
 return base_call(contract,'0x70a08231'+'0'*24+addr[2:].lower())/1e18
def total_supply(contract):
 return base_call(contract,'0x18160ddd')/1e18
def base_rows():
 rows=[]
 for w in BASE_WHALES:
  row={'ts':datetime.now(timezone.utc).isoformat(),'chain':'base','label':w['label'],'address':w['address'],'source':'lookonchain-87760-basescan-reconstruction'}
  for name,c in BASE_CONTRACTS.items():
   try:row[name+'_balance']=balance_of(c,w['address'])
   except Exception as e:row[name+'_balance_error']=repr(e)
  rows.append(row)
 try:
  rows.append({'ts':datetime.now(timezone.utc).isoformat(),'chain':'base','label':'vvv-aggregate-staking','svvv_total_supply':total_supply(BASE_CONTRACTS['sVVV']),'vvv_in_svvv_contract':balance_of(BASE_CONTRACTS['VVV'],BASE_CONTRACTS['sVVV']),'source':'basescan-contract-discovery'})
 except Exception as e:rows.append({'ts':datetime.now(timezone.utc).isoformat(),'chain':'base','label':'vvv-aggregate-staking','error':repr(e)})
 return rows

def cycle():
 rows=[]
 try:rows.extend(base_rows())
 except Exception as e:rows.append({'ts':datetime.now(timezone.utc).isoformat(),'chain':'base','error':repr(e)})
 for x in ADDRESSES:
  try:rows.append(btc_row(x))
  except Exception as e:rows.append({'ts':datetime.now(timezone.utc).isoformat(),'sym':x['sym'],'label':x['label'],'error':repr(e)})
 with open(OUT,'a') as f:
  for r in rows:f.write(json.dumps(r)+'\n')
 print('whale rows',len(rows),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('whale tracker err',repr(e),flush=True)
  time.sleep(300)
