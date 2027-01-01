"""Run from any directory with the active Python interpreter."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
for args in (["src/matcher/data_gen.py", "--seed", "42"], ["-m", "pytest", "-q"]):
    subprocess.run([sys.executable, *args], cwd=root, check=True)
