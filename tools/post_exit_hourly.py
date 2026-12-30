# hourly wrapper: reconstruct exact post-exit marks — deterministic, idempotent
import subprocess,time,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
while True:
 for sc in ['post_exit_reconstruct.py','entry_window_marks.py']:
  try:subprocess.run([sys.executable,os.path.join(HERE,sc)],capture_output=True,timeout=120)
  except Exception:pass
 time.sleep(3600)
