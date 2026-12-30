# Forward validation of Taoswap subnet-alpha lending openings.
# Important: lending shorts/longs are subnet-alpha positions, not direct TAO-price positions.
import json,os,sys,time,urllib.request
from datetime import datetime,timezone
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/tao-lending-flow-shadow.jsonl';LOCK=f'{BASE}/tao-lending-flow.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b');msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except (PermissionError,OSError):sys.exit(0)
except Exception:pass
UA={'User-Agent':'Mozilla/5.0'}
def get(url):
 req=urllib.request.Request(url,headers=UA)
 return json.load(urllib.request.urlopen(req,timeout=20))
def load():
 try:return [json.loads(x) for x in open(OUT) if x.strip()]
 except Exception:return []
def parse_time(s):
 try:return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
 except Exception:return None
def candles(netuid):
 try:
  j=get(f'https://api.taoswap.org/subnet-price-history/?netuid={netuid}&resolution=60&limit=200')
  return {int(r['time']):r for r in j.get('results',[])}
 except Exception:return {}
def nearest(cm,t):
 ks=[k for k in cm if k<=t]
 return max(ks) if ks else None
def classify_position(same_block,end_block,duration_sec):
    if same_block:return 'atomic_same_block'
    if not end_block:return 'open_or_unknown'
    if duration_sec is not None and duration_sec<300:return 'closed_lt5m_churn'
    if duration_sec is not None and duration_sec<3600:return 'closed_5m_to_1h'
    return 'closed_gt1h_persistent'

def cycle():
 rows=load();seen={r['key'] for r in rows};bykey={r['key']:r for r in rows};new=[]
 cm_cache={}
 for side in ['short','buy_long']:
  try:pos=get(f'https://api.taoswap.org/v1/lending/positions/?side={side}&page_size=100').get('results',[])
  except Exception:continue
  for r in pos:
   key=f"{side}:{r.get('holder')}:{r.get('netuid')}:{r.get('opened_block')}:{r.get('opened_event_idx')}"
   end_block=r.get('ended_block');same_block=bool(end_block and end_block==r.get('opened_block'))
   end_time=r.get('ended_time');end_ts=parse_time(end_time or '')
   pnl_tao=int(r.get('pnl') or 0)/1e9
   if key in seen:
    ex=bykey.get(key)
    if ex is not None:
     ex['ended_block']=end_block;ex['ended_time']=end_time;ex['end']=r.get('end');ex['pnl_tao']=pnl_tao
     ex['same_block']=same_block
     ex['duration_sec']=(end_ts-ex['opened_ts']) if end_ts else None
     ex['positioning_class']=classify_position(same_block,end_block,ex.get('duration_sec'))
    continue
   ts=parse_time(r.get('opened_time') or '')
   if not ts:continue
   nu=r.get('netuid')
   if nu not in cm_cache:cm_cache[nu]=candles(nu)
   cm=cm_cache[nu];k=nearest(cm,int(ts))
   rec={'key':key,'detected_utc':datetime.now(timezone.utc).isoformat(),'opened_time':r.get('opened_time'),'opened_ts':int(ts),'side':side,'netuid':r.get('netuid'),'holder':r.get('holder'),'lifted_tao':int(r.get('lifted_tao') or 0)/1e9,'collateral_tao':int(r.get('collateral') or 0)/1e9,'opened_block':r.get('opened_block'),'ended_block':end_block,'ended_time':end_time,'end':r.get('end'),'pnl_tao':pnl_tao,'same_block':same_block,'duration_sec':(end_ts-int(ts)) if end_ts else None,'positioning_class':classify_position(same_block,end_block,(end_ts-int(ts)) if end_ts else None),'entry_alpha_price_tao':cm[k]['close'] if k else None,'status':'open-shadow'}
   rows.append(rec);new.append(rec)
 # mature outcomes: alpha returns are already versus TAO because prices are TAO/alpha
 cms={}
 for r in rows:
  if r.get('netuid') not in cms:cms[r.get('netuid')]=candles(r.get('netuid'))
  cm=cms.get(r.get('netuid'),{});start=r['opened_ts']
  for h in [1,4,24]:
   key=f'f{h}h_alpha_tao_pct'
   if key in r:continue
   if time.time()<start+h*3600+120:continue
   k0=nearest(cm,start);k1=nearest(cm,start+h*3600)
   if k0 and k1:r[key]=(cm[k1]['close']/cm[k0]['close']-1)*100
 if new or any(any(f'f{h}h_alpha_tao_pct' in r for h in [1,4,24]) for r in rows):
  with open(OUT,'w') as f:
   for r in rows:f.write(json.dumps(r)+'\n')
 print('tao lending flow rows',len(rows),'new',len(new),flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('tao lending flow err',repr(e),flush=True)
  time.sleep(300)
