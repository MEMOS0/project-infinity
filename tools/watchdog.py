"""Operations watchdog — verifies trading data daemons are alive and restarts missing ones.
This protects the never-stop mandate from silent process death.
"""
import json, os, subprocess, sys, time
from datetime import datetime, timezone

BASE = '15_OPERATIONS'
os.makedirs(BASE, exist_ok=True)
LOCK_PATH = f'{BASE}/watchdog.lock'
STATUS = f'{BASE}/watchdog-status.json'
SCRIPTS = [
    'collector.py','guardian.py','flow_collector.py','multi_flow_collector.py',
    'derivatives_collector.py','feature_builder.py','outcome_labeler.py',
    'zec_shielded_collector.py','tao_burn_collector.py','tao_chain_state_collector.py','tao_k3000_impact_monitor.py','pq_relative_tracker.py','intuition_validation_rigorous.py','ml_shadow_score.py','ml_shadow_validate.py','tao_lending_open_interest.py','tao_flowk_regime_monitor.py','tao_governance_watcher.py','tao_flow_state_collector.py','near_revenue_collector.py','tao_alpha_index.py','post_exit_hourly.py','mompersist_loop.py','catalyst_squeeze_loop.py','violence_prints_loop.py','violence_outcomes_loop.py','tape_character_loop.py',
    'intents_health_collector.py','catalyst_daemon.py','sentiment_collector.py','portfolio_daemon.py','counterfactual_tracker.py','market_scanner.py','feature_analyzer.py','quantum_equity_collector.py','vvv_fundamental_collector.py','zec_etf_collector.py','thematic_category_collector.py','setup_watcher.py','venicestats_collector.py','nearstats_collector.py','intuition_scorer.py','crash_scanner.py','performance_audit.py','short_outcome_labeler.py','data_health.py','backup_daemon.py','subtensor_runtime_watcher.py','tao_subnet_collector.py','tao_lending_overview_collector.py','rejection_tracker.py','score_predictions.py','relative_momentum_portfolio.py','position_tracker.py','intuition_shadow_v02.py','intuition_shadow_v03.py',
    'intuition_shadow_v04.py','intuition_shadow_v05.py','microstructure_shadow_v01.py','priced_in_collector.py','regime_detector.py','regime_performance.py','mfe_shadow.py','microstructure_validation.py','trade_autopsy.py','learning_metrics.py','news_collector.py','structure_collector.py','time_stop_manager.py','zec_inverse_flow_forward.py','microstructure_shadow_v03.py','news_priced_in_scorer.py','cash_posture_tracker.py','r016_probe_alerter.py','prediction_auto_scorer.py','miner_health_collector.py','intuition_shadow_v06.py','fomc_minutes_scorer.py','catalyst_outcome_tracker.py','tao_lending_collector.py','tao_lending_flow_shadow.py','eth_supply_collector.py','specialist_state_collector.py','impulse_shadow.py','coinbase_premium_collector.py','catalyst_watch.py','lookonchain_collector.py','lookonchain_outcome_tracker.py', 'funding_freshness_shadow.py','intents_spike_shadow.py','whale_tracker_collector.py','intents_flow_collector.py','severe_crash_shadow.py','highvol_dump_shadow.py','leadership_shadow.py','intuition_validation.py',
    'pt14_reversal_shadow.py','pt15_violence_shadow.py','intuition_composite_v03_shadow.py','intuition_composite.py',
    'dec29_catalyst_capture.py','regime_flip_monitor.py',]

try:
    import msvcrt
    try:
        _lock = open(LOCK_PATH, 'w+b')
    except (PermissionError, OSError):
        sys.exit(0)
    try:
        _lock.write(b'0')
        _lock.flush()
        _lock.seek(0)
        msvcrt.locking(_lock.fileno(), msvcrt.LK_NBLCK, 1)
    except (PermissionError, OSError):
        sys.exit(0)
    _lock.seek(0)
    _lock.truncate()
    _lock.write(str(os.getpid()).encode())
    _lock.flush()
except ImportError:
    pass

STALE_RESTART_MAP = {
    'news.jsonl': 'news_collector.py',
    'features.jsonl': 'feature_builder.py',
    'derivatives.jsonl': 'derivatives_collector.py',
    'multi-venue-flow.jsonl': 'multi_flow_collector.py',
    'ticks.jsonl': 'collector.py',
    'orderflow.jsonl': 'flow_collector.py',
    'structure-levels.jsonl': 'structure_collector.py',
    'open-position-tracking.jsonl': 'position_tracker.py',
    'intuition-shadow-v02.jsonl': 'intuition_shadow_v02.py',
    'intuition-shadow-v03.jsonl': 'intuition_shadow_v03.py',
    'intuition-shadow-v04.jsonl': 'intuition_shadow_v04.py',
    'intuition-shadow-v05.jsonl': 'intuition_shadow_v05.py',
    'microstructure-shadow-v01.jsonl': 'microstructure_shadow_v01.py',
    'priced-in-labels.jsonl': 'priced_in_collector.py',
    'regime-labels.jsonl': 'regime_detector.py',
    'regime-performance.json': 'regime_performance.py',
    'mfe-shadow-events.jsonl': 'mfe_shadow.py',
    'microstructure-validation.json': 'microstructure_validation.py',
    'microstructure-shadow-v03.jsonl': 'microstructure_shadow_v03.py',
    'news-priced-in-heartbeat.json': 'news_priced_in_scorer.py',
    'cash-posture-shadow.jsonl': 'cash_posture_tracker.py',
    'miner-health.jsonl': 'miner_health_collector.py',
    'severe-crash-shadow.jsonl': 'severe_crash_shadow.py',
    'highvol-dump-shadow.jsonl': 'highvol_dump_shadow.py',
    'leadership-shadow.jsonl': 'leadership_shadow.py',
    'intuition-shadow-v06.jsonl': 'intuition_shadow_v06.py',
    'tao-lending.jsonl': 'tao_lending_collector.py',
    'tao-lending-flow-shadow.jsonl': 'tao_lending_flow_shadow.py',
    'eth-supply.jsonl': 'eth_supply_collector.py',
    'specialist-state.jsonl': 'specialist_state_collector.py',
    'impulse-shadow.jsonl': 'impulse_shadow.py',
    'coinbase-premium.jsonl': 'coinbase_premium_collector.py',
    'catalyst-health.json': 'catalyst_watch.py',
    'lookonchain-health.json': 'lookonchain_collector.py',
    'lookonchain-outcomes.jsonl': 'lookonchain_outcome_tracker.py',
    'whale-addresses.jsonl': 'whale_tracker_collector.py',
    'intents-flow.jsonl': 'intents_flow_collector.py',
    'funding-freshness.jsonl': 'funding_freshness_shadow.py',
    'intents-spike-shadow.jsonl': 'intents_spike_shadow.py',
}


def restart_script(script, reason):
    try:
        # use powershell for reliable PID lookup/termination on Windows
        # use powershell for reliable PID lookup/termination on Windows
        ps = f"Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object {{ $_.CommandLine -match '{script}' }} | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force }}"
        subprocess.run(['powershell','-NoProfile','-Command',ps], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.Popen([sys.executable, os.path.join('tools', script)], cwd=ROOT, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        return True
    except Exception:
        return False


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def running_cmds():
    try:
        out = subprocess.check_output([
            'powershell','-NoProfile','-Command',
            "Get-CimInstance Win32_Process -Filter \"name like 'python%'\" | Select-Object -ExpandProperty CommandLine"
        ], text=True, stderr=subprocess.DEVNULL)
        return out.splitlines()
    except Exception:
        return []


RESTART_STATE = os.path.join(BASE, 'watchdog-restart-state.json')


def load_restart_state():
    try:
        return json.load(open(RESTART_STATE))
    except Exception:
        return {}


def save_restart_state(st):
    try:
        json.dump(st, open(RESTART_STATE, 'w'))
    except Exception:
        pass


def restart_allowed(script, st):
    # restart-loop detection (phase-4 hardening): a script restarted 4+ times in 30min is
    # crash-looping — blind restarts amplify damage. Suspend 1h, surface in status.
    now = time.time()
    hist = [t for t in st.get(script, []) if now - t < 1800]
    if len(hist) >= 4:
        if now - max(hist) < 3600:
            return False
        st[script] = []
        return True
    return True


def note_restart(script, st):
    st.setdefault(script, []).append(time.time())
    st[script] = [t for t in st[script] if time.time() - t < 7200]


def cycle():
    rst = load_restart_state()
    cmds = running_cmds()
    missing = []
    restarted = []
    suspended = []
    for script in SCRIPTS:
        needle = 'tools/' + script
        alt = 'tools\\' + script
        if not any(needle in c or alt in c or c.endswith('tools\\' + script) for c in cmds):
            missing.append(script)
            if not restart_allowed(script, rst):
                suspended.append(script)
                continue
            try:
                subprocess.Popen([sys.executable, os.path.join('tools', script)], cwd=ROOT, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
                restarted.append(script)
                note_restart(script, rst)
            except Exception:
                pass
    stale_restarted = []
    try:
        health = json.load(open(os.path.join(BASE, 'data-health.json')))
        for fname in health.get('stale', []):
            script = STALE_RESTART_MAP.get(fname)
            if script and restart_script(script, fname + ' stale'):
                stale_restarted.append(script)
    except Exception:
        pass
    row = {'ts': datetime.now(timezone.utc).isoformat(), 'missing': missing, 'restarted': restarted, 'stale_restarted': stale_restarted, 'crash_loop_suspended': suspended, 'script_count': len(SCRIPTS)}
    save_restart_state(rst)
    json.dump(row, open(STATUS, 'w'), indent=1)
    print('watchdog', 'ok' if not missing else 'restarted '+str(restarted), flush=True)


def main():
    while True:
        try:
            cycle()
        except Exception as e:
            print('watchdog err', repr(e), flush=True)
        time.sleep(300)


if __name__ == '__main__':
    main()
