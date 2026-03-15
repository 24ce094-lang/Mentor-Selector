"""Initialize OpenSearch indices using Python (cross-platform).

This reads index-settings.json and mappings/ to create indices.
"""
import os
import json
import time
import requests
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OPENSEARCH = os.environ.get('OPENSEARCH_URL', 'http://localhost:9200')
INDEX_SETTINGS = ROOT / 'index-settings.json'
MAPPINGS_DIR = ROOT / 'mappings'

def create_index(name, settings=None, mapping=None):
    url = f"{OPENSEARCH}/{name}"
    body = {}
    if settings:
        body['settings'] = settings
    if mapping:
        body['mappings'] = mapping
    r = requests.put(url, json=body)
    if r.status_code in (200,201):
        print('Created index', name)
    else:
        print('Index create response', r.status_code, r.text)

def main():
    # wait briefly for opensearch
    time.sleep(2)

    # load default settings if available
    settings = None
    if INDEX_SETTINGS.exists():
        with open(INDEX_SETTINGS, 'r', encoding='utf-8') as f:
            settings = json.load(f)

    # for each mapping file, create index
    if MAPPINGS_DIR.exists():
        for mf in MAPPINGS_DIR.glob('*.json'):
            try:
                name = mf.stem.replace('-mapping', '_index')
                with open(mf, 'r', encoding='utf-8') as f:
                    mapping = json.load(f)
                create_index(name, settings=settings, mapping=mapping)
            except Exception as e:
                print('Failed to create index from', mf, e)
    else:
        # fallback: create 'mentors' index
        create_index('mentors', settings=settings, mapping={
            'properties': {
                'name': {'type': 'text'},
                'institution': {'type': 'keyword'},
                'bio': {'type': 'text'},
                'expertise': {'type': 'text'}
            }
        })

if __name__ == '__main__':
    main()
