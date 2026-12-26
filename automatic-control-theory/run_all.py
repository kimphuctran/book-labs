"""Run all textbook simulations in separate processes with numerical checks enabled."""
import os
from pathlib import Path
import subprocess
import sys
import time

root = Path(__file__).resolve().parent
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MPLBACKEND="Agg")
env.pop('PYTHONOPTIMIZE', None)
start = time.monotonic()
for n in range(1, 26):
    name = f"lab{n:02}"
    print(f"\n== {name} ==", flush=True)
    subprocess.run([sys.executable, str(root/"labs"/(name+".py"))], env=env, check=True)
    fig = root/"figures"/(name+".pdf")
    if not fig.exists() or fig.stat().st_size < 1000:
        raise RuntimeError(f"No valid figure for {name}")
print(f"\n25/25 simulations completed in {time.monotonic()-start:.1f} seconds.")
