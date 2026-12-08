"""首页「3D 首屏」版的结构检查（2026-12-08，修改单第 1 轮 H9）。先跑 build.py 再跑这里。

Run: python3 -m unittest discover tests
"""
import ast
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from build import BAND, GIANT, HERO_BUST, MANIFEST, TRACKS, WORK_ORDER_JS  # noqa: E402

DIST = ROOT / 'dist'
PAGES = {'zh': DIST / 'index.html', 'en': DIST / 'en' / 'index.html'}
LINE = {'zh': '把复杂的系统，<br>设计得让人看得懂。', 'en': 'I make complex systems understandable.'}


def band_names_in_prepare_assets():
    """不导入 prepare_assets（它要 PIL），直接从源码里读 BAND_NAMES。"""
    src = (ROOT / 'tools' / 'prepare_assets.py').read_text(encoding='utf-8')
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'BAND_NAMES' for t in node.targets):
            lst = next(n for n in ast.walk(node.value) if isinstance(n, ast.List) and len(n.elts) > 2)
            raw = ast.literal_eval(lst)
            return list(dict.fromkeys(n.format(lang=l) for l in ('zh', 'en') for n in raw))
    raise AssertionError('prepare_assets.py 里没找到 BAND_NAMES')


class Home3D(unittest.TestCase):
    def html(self, lang):
        return PAGES[lang].read_text(encoding='utf-8')

    def test_one_h1_holding_the_original_line(self):
        for lang in PAGES:
            h1s = re.findall(r'<h1\b[^>]*>(.*?)</h1>', self.html(lang), re.S)
            self.assertEqual(len(h1s), 1, lang)
            self.assertEqual(h1s[0].strip(), LINE[lang], lang)

    def test_giant_words_present(self):
        for lang in PAGES:
            h = self.html(lang)
            for word in GIANT.values():
                self.assertIn(f'<span lang="en">{word}</span>', h, (lang, word))

    def test_bust_is_eager_and_preloaded_with_same_url(self):
        if HERO_BUST not in MANIFEST:
            self.skipTest('半身像还没导出')
        for lang in PAGES:
            h = self.html(lang)
            pre = re.search(r'<link rel="preload" as="image" href="(/assets/work/' + re.escape(HERO_BUST) + r'\.webp\?v=\w+)"', h)
            self.assertIsNotNone(pre, lang)
            img = re.search(r'<img [^>]*class="h3-bust__img"[^>]*>', h).group(0)
            self.assertNotIn('loading="lazy"', img, lang)
            self.assertIn(f'src="{pre.group(1)}"', img, lang)

    def test_home_assets_only_on_home(self):
        for lang in PAGES:
            h = self.html(lang)
            self.assertIn('/home3d.css', h)
            self.assertIn('/home3d.js', h)
            self.assertIn('class="home3d', h)
        others = [*DIST.glob('work/*/index.html'), *DIST.glob('en/work/*/index.html'), *DIST.glob('about/index.html')]
        self.assertTrue(others)
        for p in others:
            t = p.read_text(encoding='utf-8')
            self.assertNotIn('home3d', t, p)

    def test_track_texts_and_order_script(self):
        for lang in PAGES:
            h = self.html(lang)
            self.assertIn(WORK_ORDER_JS, h, lang)
            for k in TRACKS:
                self.assertIn(f'data-t="{k}"', h, (lang, k))

    def test_back_to_top_and_skip_link(self):
        for lang in PAGES:
            h = self.html(lang)
            self.assertIn('id="top"', h)
            self.assertIn('href="#top"', h)
            self.assertIn('href="#intro"', h)
            self.assertIn('id="intro"', h)

    def test_generated_art_is_labelled(self):
        labels = {'zh': '生成插画', 'en': 'AI illustration'}
        for lang in PAGES:
            h = self.html(lang)
            if HERO_BUST in MANIFEST:
                self.assertRegex(h, r'class="prov h3-bust__prov">' + labels[lang] + '<', lang)

    def test_band_images_are_the_small_exports(self):
        names = band_names_in_prepare_assets()
        want = sorted({n.replace('{lang}', l) for row in BAND for n in row for l in ('zh', 'en')})
        self.assertEqual(sorted(names), want)
        for n in names:
            self.assertIn('band/' + n, MANIFEST, n)
            self.assertTrue((DIST / 'assets' / 'work' / 'band' / f'{n}.webp').exists(), n)
        for lang in PAGES:
            band = re.search(r'data-band.*?</section>', self.html(lang), re.S).group(0)
            srcs = re.findall(r'src="/assets/work/([^"?]+)\.webp', band)
            self.assertTrue(srcs, lang)
            self.assertTrue(all(s.startswith('band/') for s in srcs), (lang, srcs[:3]))


if __name__ == '__main__':
    unittest.main()
