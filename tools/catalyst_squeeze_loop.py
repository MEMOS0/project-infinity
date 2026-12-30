import subprocess, sys, time, os
while True:
    try:
        subprocess.run([sys.executable, 'tools/catalyst_squeeze_tracker.py'], timeout=120, capture_output=True)
    except Exception:
        pass
    time.sleep(3600)
