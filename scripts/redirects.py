"""Replace rendered pages in the GitHub Pages artifact. Keep file URLs intact."""

from html import escape
from pathlib import Path
from urllib.parse import quote

root = Path('_site')
origin = 'https://ln-one.crabnon.org'

for page in root.rglob('*.html'):
    if page.read_bytes().startswith(b'google-site-verification:'):
        continue
    path = page.relative_to(root).as_posix()
    if page.name == 'index.html':
        path = path.removesuffix('index.html')
    target = escape(origin + '/' + quote(path))
    page.write_text(f'''<!doctype html>
<meta charset="utf-8">
<meta name="color-scheme" content="light dark">
<title>Chunran Zhang</title>
<style>html{{background:#f8f8f8}}@media(prefers-color-scheme:dark){{html{{background:#181b20}}}}</style>
<script>location.replace("{origin}"+location.pathname+location.search+location.hash)</script>
<link rel="canonical" href="{target}">
<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript>
''', encoding='utf-8')
