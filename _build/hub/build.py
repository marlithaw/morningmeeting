#!/usr/bin/env python3
"""Rebuild the hub stylesheet after any class change in index.html.

    python3 _build/hub/build.py          # needs Node; runs the pinned Tailwind CLI
    python3 _build/hub/build.py --check  # exit 1 if the stylesheet is out of date (no Node needed)

Writes assets/hub/tailwind.css and stamps <html data-classes="...">. hub.js compares that stamp with
the page and falls back to the Tailwind CDN if they differ, so a missed rebuild is slow, not broken.
"""
import html, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / 'index.html'


def stamp(page):
    body = re.sub(r'<!--.*?-->|<script.*?</script>', '', page[page.index('<body'):], flags=re.S)
    tokens = {t for c in re.findall(r'\sclass="([^"]*)"', body) for t in html.unescape(c).split()}
    h = 5381
    for ch in ' '.join(sorted(tokens)):
        h = ((h * 33) ^ ord(ch)) & 0xFFFFFFFF
    return format(h, 'x')


def current(page):
    m = re.search(r'<html[^>]*data-classes="([^"]*)"', page)
    return m.group(1) if m else ''


if __name__ == '__main__':
    with open(HUB, encoding='utf-8', newline='') as f:
        page = f.read()
    want = stamp(page)
    if '--check' in sys.argv:
        good = current(page) == want
        print('hub stylesheet is current' if good else 'hub stylesheet is out of date: run python3 _build/hub/build.py')
        sys.exit(0 if good else 1)
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / 'c.js').write_text("module.exports={content:[%r]}" % str(HUB))
        (t / 'i.css').write_text('@tailwind base;@tailwind components;@tailwind utilities;')
        subprocess.run(['npx', '--yes', 'tailwindcss@3.4.17', '-c', str(t / 'c.js'), '-i', str(t / 'i.css'),
                        '-o', str(ROOT / 'assets/hub/tailwind.css'), '--minify'], check=True)
    page = re.sub(r'(<html[^>]*data-classes=")[^"]*', lambda m: m.group(1) + want, page, count=1)
    with open(HUB, 'w', encoding='utf-8', newline='') as f:
        f.write(page)
    print('built, stamp', want)
