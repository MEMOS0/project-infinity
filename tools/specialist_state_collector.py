"""Unified specialist-state collector.
Joins market microstructure with asset-specific fundamental telemetry (TAO lending, VVV burn/staking, NEAR Intents, ETH supply)
into one dense dataset for cumulative learning and later intuition models.
"""
import json,os,sys,time
from datetime import datetime,timezone
sys.path.insert(0,os.path.dirname(__file__))
import portfolios
BASE='03_MARKET_INTELLIGENCE/timeseries';OUT=f'{BASE}/specialist-state.jsonl';LOCK=f'{BASE}/specialist-state.lock'
os.makedirs(BASE,exist_ok=True)
try:
 import msvcrt
 try:_lock=open(LOCK,'w+b')
 except (PermissionError,OSError):sys.exit(0)
 try:msvcrt.locking(_lock.fileno(),msvcrt.LK_NBLCK,1)
 except OSError:sys.exit(0)
except Exception:pass
def last(fn):
 try:
  lines=open(f'{BASE}/{fn}').read().strip().splitlines()
  return json.loads(lines[-1]) if lines else {}
 except Exception:return {}
def latest_features():
 try:return json.loads(open(f'{BASE}/features.jsonl').read().strip().splitlines()[-1])
 except Exception:return {}
def cycle():
 feats=latest_features();vvv=last('venicestats.jsonl');near=last('nearstats.jsonl');tao=last('tao-lending.jsonl');eth=last('eth-supply.jsonl')
 rec={'ts':datetime.now(timezone.utc).isoformat(),'assets':{}}
 for sym in ['BTC','TAO','ALGO','ETH','SUI','NEAR','VVV','ZEC','STRK']:
  f=feats.get(sym) or {}
  rec['assets'][sym]={'px':f.get('px'),'ret24':f.get('ret_24h'),'ret4h':f.get('ret_4h'),'volz':f.get('volume_z_24h'),'atr1h_mean24_pct':f.get('atr1h_mean24_pct'),'funding_bp8h':f.get('funding_bp_per8h'),'depth_sig':f.get('depth10_significant_mean'),'depth_total_usd':f.get('depth10_total_usd'),'spread_bp':f.get('spread_bp')}
 rec['fundamentals']={
  'TAO':{'buy_long_open_principal_tao':tao.get('buy_long_open_principal_tao'),'buy_long_top_holder_share_pct':tao.get('buy_long_top_holder_share_pct'),'buy_long_latent_pnl_tao':tao.get('buy_long_latent_pnl_tao'),'buy_long_locked_count':tao.get('buy_long_locked_count'),'daily_interest_burned_tao':tao.get('daily_interest_burned_tao'),'open_positions':tao.get('open_positions')},
  'VVV':{'burn_coverage_emissions_pct':vvv.get('burn_coverage_of_current_emissions_pct'),'staking_netflow_7d_vvv':vvv.get('staking_net_flow_7d_vvv'),'cooldown_wave_vvv':vvv.get('cooldown_wave_vvv'),'credits_recent_vs_prior_pct':vvv.get('credits_recent_vs_prior_pct'),'buyback_recent_vs_prior_pct':vvv.get('buyback_recent_vs_prior_pct')},
  'NEAR':{'intents_week_over_week_pct':near.get('week_over_week_pct'),'confidential_tvl_chg_7d_pct':near.get('confidential_tvl_chg_7d_pct'),'live_zec_share_pct':near.get('live_zec_share_pct'),'recent_success_pct':near.get('recent1000_success_pct')},
  'ETH':{'d1_burn_yearly_eth':(eth.get('d1') or {}).get('burn_yearly_eth'),'d1_issuance_yearly_eth':(eth.get('d1') or {}).get('issuance_yearly_eth'),'d1_supply_growth_yearly':(eth.get('d1') or {}).get('supply_growth_yearly'),'d30_supply_growth_yearly':(eth.get('d30') or {}).get('supply_growth_yearly')}
 }
 with open(OUT,'a') as f:f.write(json.dumps(rec)+'\n')
 print('specialist state written',flush=True)
if __name__=='__main__':
 while True:
  try:cycle()
  except Exception as e:print('specialist state err',repr(e),flush=True)
  time.sleep(600)
