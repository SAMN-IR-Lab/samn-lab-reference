"""Run each isolated standard-library test suite."""
import subprocess, sys
from pathlib import Path
base=Path(__file__).resolve().parent
result=0
for folder in sorted((base/"modules").iterdir()):
    if folder.is_dir():
        print(f"\n=== {folder.name} ===",flush=True)
        result |= subprocess.run([sys.executable,"-m","unittest","-v"],cwd=folder).returncode
raise SystemExit(result)
