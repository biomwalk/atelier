#!/usr/bin/env python3
"""capture.py renders a local fixture at three widths. Skips when no browser is available."""
import json, tempfile, unittest
from pathlib import Path
import capture

PAGE = '''<!doctype html><meta name=viewport content="width=device-width">
<style>body{margin:0}.wide{width:600px;height:40px;background:#333}</style>
<h1>Fixture</h1><div class=wide></div><script>console.error('fixture error')</script>'''

def browser_available():
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            capture.launch(p).close()
        return True
    except Exception:
        return False

@unittest.skipUnless(browser_available(), 'no Playwright browser available')
class CaptureTests(unittest.TestCase):
    def test_three_widths_with_measured_facts(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / 'page.html'; page.write_text(PAGE)
            record = capture.capture(str(page), Path(tmp) / 'out', wait_ms=0)
            self.assertEqual([s['width'] for s in record['shots']], [390, 768, 1440])
            for s in record['shots']:
                self.assertTrue((Path(tmp) / 'out' / s['fold']['file']).exists())
                self.assertTrue((Path(tmp) / 'out' / s['full']['file']).exists())
                self.assertIn('fixture error', ' '.join(s['console_errors']))
            narrow, wide = record['shots'][0], record['shots'][2]
            self.assertGreater(narrow['overflow_x'], 0)   # 600px block overflows a 390px viewport
            self.assertEqual(wide['overflow_x'], 0)
            self.assertEqual(json.loads((Path(tmp) / 'out' / 'capture.json').read_text())['url'], page.resolve().as_uri())

    def test_missing_local_file_is_an_error(self):
        with self.assertRaises(ValueError):
            capture.target_url('/definitely/not/here.html')

if __name__ == '__main__':
    unittest.main()
