#!/usr/bin/env python3
"""Inline the Vite build into prototype/index.html — one file, no assets.

GitHub Pages serves this from a subpath, so the built /assets/... URLs would
404. Inlining sidesteps paths entirely and makes the prototype a single file
anyone can open or email.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent
dist = root.parent / 'dist'
out = root / 'prototype' / 'index.html'

html = (dist / 'index.html').read_text()
js_src = re.search(r'<script type="module"[^>]*src="/([^"]+)"></script>', html).group(1)
css_src = re.search(r'<link rel="stylesheet"[^>]*href="/([^"]+)">', html).group(1)
js = (dist / js_src).read_text()
css = (dist / css_src).read_text()

# A literal </script> inside the bundle would close the tag early.
js = js.replace('</script>', r'<\/script>')

out.write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Appointments Workspace</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
<style>
{css}
</style>
</head>
<body>
<div id="root"></div>
<script type="module">
{js}
</script>
</body>
</html>
''')
print(f'  bundled {out.stat().st_size // 1024} KB')
