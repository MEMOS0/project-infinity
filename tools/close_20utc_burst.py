"""20:00 UTC measurement burst — one-command execution of close-20utc-checklist mechanical steps."""
import sys,json,subprocess
sys.path.insert(0,'tools')
from scan import candles

print("=== 20:00 UTC BURST ===")
print("\n[1] hourly close brief:")
subprocess.run([sys.executable,'tools/hourly_close_brief.py'])

print("\n[2] gatecheck:")
subprocess.run([sys.executable,'tools/gatecheck.py'])

print("\n[3] post-exit marks (auto by daemon — reading file):")
try:
 rows=[json.loads(l) for l in open('10_DECISIONS/post-exit-marks-exact.jsonl',encoding='utf-8',errors='replace') if l.strip()]
 for r in rows[-6:]:
  print(' ',r.get('sym'),r.get('mark_h'),'h exit',r.get('exit'),'post_exit_pct',r.get('post_exit_pct'))
except Exception as e:print(' err',e)

print("\n[4] violence outcomes fresh:")
try:
 rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/violence-print-outcomes.jsonl',encoding='utf-8',errors='replace') if l.strip()]
 for r in rows[-4:]:
  print(' ',r.get('sym'),'mark',r.get('mark_h'),'fwd_raw',r.get('fwd_raw'),'fwd_xs',r.get('fwd_xs'))
except Exception as e:print(' err',e)

print("\n[5] ls-ratio fresh row:")
try:
 rows=[json.loads(l) for l in open('03_MARKET_INTELLIGENCE/timeseries/lsratio.jsonl',encoding='utf-8',errors='replace') if l.strip()]
 r=rows[-1]
 print(' ts',r.get('ts','')[:16])
except Exception as e:print(' err',e)

print("\n[6] quantum spread manual:")
q=[]
rest=[]
for s,grp in (('ZEC','q'),('NEAR','q'),('ALGO','q'),('TAO','q'),('XRP','r'),('DOGE','r'),('ADA','r'),('DOT','r')):
 try:
  c=candles(s,'1h',25)
  ret=(c[-1]['c']/c[-25]['c']-1)*100
  (q if grp=='q' else rest).append(ret)
 except:pass
btc=(candles('BTC','1h',25)[-1]['c']/candles('BTC','1h',25)[-25]['c']-1)*100
if q and rest:
 print(' quantum24h mean',round(sum(q)/len(q),2),'rest',round(sum(rest)/len(rest),2),'spread',round(sum(q)/len(q)-sum(rest)/len(rest),2),'pp BTC',round(btc,2))
