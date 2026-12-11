#!/usr/bin/env python3
"""Render a page at Atelier's standard widths and record what was captured.

Critic needs rendered evidence (contract.md). This produces it in one call:
above-the-fold and full-page screenshots per width, plus capture.json with the
target, time, browser, file hashes, page title, console errors and horizontal
overflow. Console errors and overflow are measured facts for Auditor; the
screenshots are visual evidence for Critic. Requires Playwright for Python and
either its bundled Chromium or an installed Chrome/Edge.

  python3 capture.py https://example.com --out /tmp/cap
  python3 capture.py ./index.html --out /tmp/cap --widths 390,1440 --dark
"""
import argparse, datetime, hashlib, json, sys
from pathlib import Path

DEFAULT_WIDTHS = (390, 768, 1440)
HEIGHTS = {390: 844, 768: 1024, 1440: 900}

def target_url(target):
    if '://' in target or target.startswith(('about:', 'data:')):
        return target
    path = Path(target).expanduser().resolve()
    if not path.exists():
        raise ValueError('Target is neither a URL nor an existing file: ' + target)
    return path.as_uri()

def launch(p):
    errors = []
    for options in ({}, {'channel': 'chrome'}, {'channel': 'msedge'}):
        try:
            return p.chromium.launch(**options)
        except Exception as e:  # try the next available browser
            errors.append(str(e).splitlines()[0])
    raise RuntimeError('No usable Chromium/Chrome/Edge. Run `python3 -m playwright install chromium`. ' + ' | '.join(errors))

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def capture(target, out, widths=DEFAULT_WIDTHS, full_page=True, dark=False,
            reduced_motion=False, wait_ms=800, timeout_ms=30000):
    from playwright.sync_api import sync_playwright  # lazy: library.py imports this module
    url = target_url(target)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    record = {'target': target, 'url': url,
              'captured_at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
              'options': {'dark': dark, 'reduced_motion': reduced_motion, 'full_page': full_page, 'wait_ms': wait_ms},
              'shots': []}
    with sync_playwright() as p:
        browser = launch(p)
        record['browser'] = browser.browser_type.name + ' ' + browser.version
        for width in widths:
            ctx = browser.new_context(viewport={'width': width, 'height': HEIGHTS.get(width, 900)},
                                      device_scale_factor=2 if width < 768 else 1,
                                      color_scheme='dark' if dark else 'light',
                                      reduced_motion='reduce' if reduced_motion else 'no-preference')
            page = ctx.new_page()
            console = []
            page.on('console', lambda m: console.append(m.text) if m.type == 'error' else None)
            page.on('pageerror', lambda e: console.append(str(e)))
            shot = {'width': width, 'height': HEIGHTS.get(width, 900)}
            try:
                response = page.goto(url, wait_until='load', timeout=timeout_ms)
                try:
                    page.wait_for_load_state('networkidle', timeout=min(timeout_ms, 10000))
                except Exception:
                    shot['note'] = 'network never went idle; captured after load'
                page.wait_for_timeout(wait_ms)
                shot['status'] = response.status if response else None
                shot['title'] = page.title()
                shot['overflow_x'] = page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
                shot['page_height'] = page.evaluate('document.documentElement.scrollHeight')
                fold = out / f'{width}-fold.png'
                page.screenshot(path=str(fold), animations='disabled')
                shot['fold'] = {'file': fold.name, 'sha256': sha(fold)}
                if full_page:
                    full = out / f'{width}-full.png'
                    page.screenshot(path=str(full), full_page=True, animations='disabled')
                    shot['full'] = {'file': full.name, 'sha256': sha(full)}
            except Exception as e:
                shot['error'] = str(e).splitlines()[0]
            shot['console_errors'] = console[:50]
            record['shots'].append(shot)
            ctx.close()
        browser.close()
    (out / 'capture.json').write_text(json.dumps(record, indent=2) + '\n')
    return record

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('target', help='URL or local HTML file')
    ap.add_argument('--out', required=True, help='output directory')
    ap.add_argument('--widths', default=','.join(map(str, DEFAULT_WIDTHS)), help='comma-separated viewport widths')
    ap.add_argument('--fold-only', action='store_true', help='skip full-page screenshots')
    ap.add_argument('--dark', action='store_true', help='emulate prefers-color-scheme: dark')
    ap.add_argument('--reduced-motion', action='store_true', help='emulate prefers-reduced-motion: reduce')
    ap.add_argument('--wait-ms', type=int, default=800, help='settle time after load')
    a = ap.parse_args()
    widths = tuple(int(w) for w in a.widths.split(',') if w.strip())
    record = capture(a.target, a.out, widths, not a.fold_only, a.dark, a.reduced_motion, a.wait_ms)
    failed = [s['width'] for s in record['shots'] if 'error' in s]
    print(json.dumps({'out': str(Path(a.out).resolve()), 'browser': record['browser'],
                      'shots': [{k: s.get(k) for k in ('width', 'status', 'overflow_x', 'error')} for s in record['shots']],
                      'console_errors': sum(len(s['console_errors']) for s in record['shots'])}, indent=2))
    return 1 if failed else 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, RuntimeError) as e:
        print('Error: ' + str(e), file=sys.stderr)
        sys.exit(2)
