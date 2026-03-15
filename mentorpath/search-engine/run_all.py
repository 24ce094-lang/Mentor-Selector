"""Start OpenSearch via docker-compose then run any init/index scripts.

Usage:
    python run_all.py

It will run `docker-compose up -d`, wait for health, then execute init scripts if present.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCKER_COMPOSE = ROOT / 'docker-compose.yml'
INIT_SCRIPTS = [ROOT / 'scripts' / 'init-indices.sh', ROOT / 'init-indices.sh']

def run(cmd, check=True):
    print('>',' '.join(cmd))
    return subprocess.run(cmd, check=check)

def wait_for_opensearch(url='http://localhost:9200', timeout=60):
    import requests
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            r = requests.get(url + '/_cluster/health')
            if r.status_code == 200:
                print('OpenSearch ready')
                return True
        except Exception:
            pass
        print('Waiting for OpenSearch...')
        time.sleep(3)
    return False

def main():
    if not DOCKER_COMPOSE.exists():
        print('docker-compose.yml not found in', ROOT)
        return

    # ensure docker is available
    try:
        subprocess.run(['docker', '--version'], check=True, stdout=subprocess.DEVNULL)
    except Exception:
        print('Docker command not found. Please install/start Docker Desktop before running this script.')
        return
 
    # start docker-compose
    try:
        run(['docker-compose', 'up', '-d'])
    except subprocess.CalledProcessError:
        print('docker-compose failed. Make sure Docker is running and you have permission to use it.')
        return
        print('OpenSearch did not become ready in time')

    # run Python init indexer (cross-platform)
    init_py = ROOT / 'init_indices.py'
    if init_py.exists():
        print('Running Python init indices:', init_py)
        try:
            run([sys.executable, str(init_py)])
        except Exception as e:
            print('Failed to run init_indices.py', e)
    else:
        # fallback to running available shell scripts if any (best-effort)
        for s in INIT_SCRIPTS:
            if s.exists():
                print('Found init script', s)
                try:
                    run(['bash', str(s)])
                except Exception:
                    try:
                        run([str(s)])
                    except Exception as e:
                        print('Failed to run', s, e)

if __name__ == '__main__':
    main()
