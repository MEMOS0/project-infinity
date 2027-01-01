import time, subprocess, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
while True:
    time.sleep(1800)
    print('=== scan', time.strftime('%H:%M', time.gmtime()), '===', flush=True)
    for t in ['violence_prints_logger.py','rescue_events_logger.py','violence_outcomes.py','rescue_outcomes.py','regime_classifier_loop.py','beta_tracker.py','forward_episode_tracker.py']:
        try:
            r = subprocess.run([sys.executable, 'tools/'+t], capture_output=True, text=True, timeout=300)
            print(t, (r.stdout.strip().splitlines() or ['?'])[-1], flush=True)
        except Exception as e:
            print(t, 'err', str(e)[:60], flush=True)
