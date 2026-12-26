#!/usr/bin/env python3
"""Make the slide pictures the Today page shows beside each lesson.

    python3 _build/hub/previews.py           # every deck in the dated tables that has no picture yet
    python3 _build/hub/previews.py --redo week-19   # remake pictures whose path contains this text
    python3 _build/hub/previews.py --check   # list missing pictures for the newest week, exit 1 if any

Needs Playwright with Chromium, and Pillow. A missing picture is never a broken page: Today shows a
plain panel instead. Pictures go to assets/hub/previews/, named for the deck file and the day.
"""
import functools, http.server, io, re, sys, threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'assets/hub/previews'
SIZE = (800, 450)


def name_for(link):
    """./resources/spark-ember/week-10-x/ember-23.html#tue -> spark-ember_week-10-x_ember-23_tue.webp (hub.js does the same)"""
    path, _, day = link.partition('#')
    return path.split('resources/')[1].replace('.html', '').replace('/', '_') + ('_' + day if day else '') + '.webp'


def decks():
    page = (ROOT / 'index.html').read_text(encoding='utf-8')
    found = re.findall(r'href="(\./resources/[^"]+/(?:morning-spark|ember)-(?:k1|23|45|68)\.html#(?:mon|tue|wed|thu|fri))"', page)
    band = r'[k0-9]{1,2}'
    found += re.findall(r'href="(\./resources/[^"#]+/(?:lesson-\d+-%s(?:-student-deck)?|expectation-practice-%s|liveschool-%s)\.html)"' % (band, band, band), page)
    return [d for d in dict.fromkeys(found) if (ROOT / d.split('#')[0]).exists()]


# Clean picture: no presenter controls, and a play mark where a web video would load.
CLEAN = """() => {
  document.querySelectorAll('.s.on:not([aria-label*="· Share"]) [data-show].off').forEach(n => { if (/^\\d+-?$/.test(n.dataset.show)) n.classList.remove('off'); });
  document.querySelectorAll('nav').forEach(n => { if (getComputedStyle(n).position === 'fixed') n.style.visibility = 'hidden'; });
  document.querySelectorAll('iframe').forEach(f => { if (f.offsetWidth < 200) return;
    const d = document.createElement('div'); d.style.cssText = `width:${f.offsetWidth}px;height:${f.offsetHeight}px;display:grid;place-items:center;background:#211C19;border-radius:inherit`;
    d.innerHTML = '<svg width="150" height="150" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#E21C24"/><path d="M40 29 72 50 40 71z" fill="#fff"/></svg>'; f.replaceWith(d); });
}"""


def main():
    redo = sys.argv[sys.argv.index('--redo') + 1] if '--redo' in sys.argv else None
    todo = [d for d in decks() if not (OUT / name_for(d)).exists() or (redo and redo in d)]
    if '--check' in sys.argv:
        page = decks()
        newest = {re.search(r'week-\d+[^/]*', d).group() for d in page[:1] + [x for x in page if '#' not in x][:1]}
        gone = [d for d in todo if any(n in d for n in newest)]
        print('\n'.join('no preview picture: ' + d for d in gone) or 'preview pictures are current')
        sys.exit(1 if gone else 0)
    if not todo:
        return print('nothing to make')
    from PIL import Image
    from playwright.sync_api import sync_playwright

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_port}/'
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1280, 'height': 720}, reduced_motion='reduce', timezone_id='America/Indiana/Indianapolis')
        pg.clock.set_fixed_time('2026-12-15T14:04:00-05:00')     # the Ember board shows a clock
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        for d in todo:
            url = base + d[2:]
            pg.goto('about:blank')
            pg.goto(url, wait_until='load')
            if '#' not in d:
                n = pg.evaluate("() => { const s = [...document.querySelectorAll('section.slide, section.s')]; const share = s.findIndex(x => x.matches('.s') && /· Share/.test(x.getAttribute('aria-label') || '')); if (share >= 0) return share + 1; const i = s.findIndex(x => x.classList.contains('look') || /· Look/.test(x.getAttribute('aria-label') || '')); return i < 0 ? 1 : i + 1; }")
                pg.goto('about:blank'); pg.goto(f'{url}#{n}', wait_until='load')
            pg.evaluate(CLEAN)
            pg.wait_for_timeout(250)
            shot = Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=92))).resize(SIZE, Image.LANCZOS)
            shot.save(OUT / name_for(d), 'WEBP', quality=62, method=4)
        b.close()
    print(len(todo), 'pictures made')


if __name__ == '__main__':
    main()
