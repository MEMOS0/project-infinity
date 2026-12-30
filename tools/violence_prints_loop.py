import subprocess, sys, time
while True:
    try:
        subprocess.run([sys.executable, 'tools/violence_prints_logger.py'], timeout=120, capture_output=True)
    except Exception:
        pass
    time.sleep(1800)
