"""Render the Flask pages to static HTML for Netlify (output: hotmobs/dist)."""
import shutil
from pathlib import Path

from app import app

ROOT = Path(__file__).parent
OUT = ROOT / 'dist'
PAGES = {'/': 'index.html', '/privacy-policy': 'privacy-policy.html', '/terms': 'terms.html'}

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / 'static', OUT / 'static')
with app.test_client() as client:
    for route, filename in PAGES.items():
        resp = client.get(route)
        if resp.status_code != 200:
            raise SystemExit(f'{route} returned {resp.status_code}')
        (OUT / filename).write_bytes(resp.data)
        print(f'{route} -> dist/{filename}')
