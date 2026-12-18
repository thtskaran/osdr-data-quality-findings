# Install h5py into a private folder inside the external folder only (not system-wide, not into the project venv).
import subprocess, sys
t='<project>/external/verification/v8_crew_file_video_qpcr/pylib'
r=subprocess.run([sys.executable,'-m','pip','install','--target',t,'--no-warn-script-location','h5py'],capture_output=True,text=True)
print(r.returncode); print(r.stdout[-1500:]); print(r.stderr[-1500:])
