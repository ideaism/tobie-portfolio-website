"""页面里的图片地址都带内容号（2026-12-02）：线上图片缓存一年，同名换图要换地址，老访客才看得到。

Run: python3 -m unittest discover tests
"""
import hashlib
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from build import IMG_URL, VERSION  # noqa: E402

DIST = ROOT / 'dist'


class ImageVersion(unittest.TestCase):
    def pages(self):
        return [DIST / 'index.html', DIST / 'en' / 'index.html', *DIST.glob('work/*/index.html'), *DIST.glob('en/work/*/index.html')]

    def test_every_image_url_carries_its_content_hash(self):
        seen = 0
        for page in self.pages():
            html = page.read_text(encoding='utf-8')
            self.assertEqual(IMG_URL.findall(html), [], page)          # 没带号的
            for rel, v in re.findall(r'(?<![\w./-])/assets/([\w./{}-]+\.(?:webp|png|jpe?g|gif|svg))\?v=(\w+)', html):
                seen += 1
                want = VERSION if '{' in rel else hashlib.sha1((DIST / 'assets' / rel).read_bytes()).hexdigest()[:8]
                self.assertEqual(v, want, f'{page}: {rel}')
        self.assertGreater(seen, 400)

    def test_share_card_url_is_left_alone(self):
        for page in self.pages():
            self.assertRegex(page.read_text(encoding='utf-8'), r'og:image" content="https://www\.tobiefeng\.com/assets/share-(zh|en)\.jpg"')


if __name__ == '__main__':
    unittest.main()
