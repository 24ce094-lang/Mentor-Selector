"""Run all scraper modules under src/mentors and then run the pipeline.

Usage:
    python run_all.py

This script will: 
 - find all Python files in src/mentors matching *_scraper.py or *_faculty*.py
 - execute each as a subprocess (python <file>)
 - finally run src/pipeline/mentor_pipeline.py
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MENTORS_DIR = ROOT / 'src' / 'mentors'
PIPELINE = ROOT / 'src' / 'pipeline' / 'mentor_pipeline.py'

def run_script(path):
    print(f"\n--- Running: {path} ---")
    try:
        res = subprocess.run([sys.executable, str(path)], check=True)
        print(f"Completed: {path} (returncode={res.returncode})")
    except subprocess.CalledProcessError as e:
        print(f"Script failed: {path} (returncode={e.returncode})")

def main():
    if not MENTORS_DIR.exists():
        print("Mentors directory not found:", MENTORS_DIR)
        return

    # install requirements if available
    req = ROOT / 'requirements.txt'
    if req.exists():
        print('Installing Python requirements from', req)
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', str(req)], check=True)
        except subprocess.CalledProcessError as e:
            print('Failed to install requirements:', e)

    # find candidate scraper files
    patterns = ('*_scraper.py', '*_faculty*.py')
    files = []
    for pat in patterns:
        files.extend(sorted(MENTORS_DIR.glob(pat)))

    # Exclude __init__ and pipeline
    files = [f for f in files if f.is_file() and f.name != '__init__.py']

    if not files:
        print("No scraper files found in", MENTORS_DIR)
    else:
        for f in files:
            run_script(f)

    # run pipeline
    if PIPELINE.exists():
        print('\n--- Running pipeline ---')
        # ensure pymongo present
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', 'pymongo'], check=True)
        except subprocess.CalledProcessError:
            pass
        run_script(PIPELINE)
    else:
        print('Pipeline not found at', PIPELINE)

if __name__ == '__main__':
    main()
