"""Run all finite checks from a fresh process for each calculation."""
import os
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    for name in ("collective", "scan", "separated", "noise", "calibration"):
        print(f"\n=== {name} ===", flush=True)
        subprocess.run([sys.executable, "-E", str(root / (name + ".py"))],
                       check=True, env=env)
