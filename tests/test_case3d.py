"""案例页接上首页「3D 首屏」的壳（2026-12-08，做法单-子页面）的结构检查。先跑 build.py 再跑这里。

Run: python3 -m unittest discover tests
"""
import html as htmllib
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from build import CASE_GIANT, VERSION  # noqa: E402

DIST = ROOT / 'dist'
SLUGS = ['agent-matrix', 'playbook', 'smt', 'commons-fridge', 'qingju']
WORDS = {'agent-matrix': 'AGENT MATRIX', 'playbook': 'PLAYBOOK', 'smt': 'SMT',
         'commons-fridge': 'COMMONS FRIDGE', 'qingju': 'QINGJU'}
PAGES = {(lang, s): DIST / (('en/' if lang == 'en' else '') + f'work/{s}/index.html')
         for lang in ('zh', 'en') for s in SLUGS}
BASE = '527b18b'   # 首页试做稿：这个分支开出来的地方


def at_base(rel):
    """527b18b 那一版的文件；没有 git 或取不到就返回 None（测试跳过）。"""
    try:
        r = subprocess.run(['git', 'show', f'{BASE}:{rel}'], cwd=ROOT, capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


def no_version(h):
    return re.sub(r'\?v=\d{8}[a-z]?', '?v=X', h)


def visible_text(h):
    """去掉 head、脚本、样式、标签后的可见文字（压掉空白）。"""
    h = re.sub(r'<head\b.*?</head>|<script\b.*?</script>|<style\b.*?</style>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    return ' '.join(htmllib.unescape(h).split())


class Case3D(unittest.TestCase):
    def test_words_match_brief(self):
        self.assertEqual(CASE_GIANT, WORDS)

    def test_class_and_stylesheet_on_all_ten(self):
        for k, p in PAGES.items():
            h = p.read_text(encoding='utf-8')
            self.assertRegex(h, r'<body class="[^"]*\bcase3d\b', k)
            self.assertIn(f'<link rel="stylesheet" href="/case3d.css?v={VERSION}">', h, k)
            self.assertNotIn('home3d', h, k)   # 案例页不引首页的样式和脚本

    def test_giant_word_is_decorative(self):
        for (lang, s), p in PAGES.items():
            h = p.read_text(encoding='utf-8')
            g = re.findall(r'<p class="h3-giant case-giant"([^>]*)><span lang="en">([^<]*)</span></p>', h)
            self.assertEqual(len(g), 1, (lang, s))   # 兴业 SMT 的大通 tab 不另加
            self.assertIn('aria-hidden="true"', g[0][0], (lang, s))
            self.assertEqual(g[0][1], WORDS[s], (lang, s))

    def test_one_h1(self):
        for k, p in PAGES.items():
            self.assertEqual(len(re.findall(r'<h1\b', p.read_text(encoding='utf-8'))), 1, k)

    def test_theme_color(self):
        for k, p in PAGES.items():
            self.assertIn('<meta name="theme-color" content="#0C0C0C">', p.read_text(encoding='utf-8'), k)

    def test_paper_and_next_wrappers(self):
        for (lang, s), p in PAGES.items():
            h = p.read_text(encoding='utf-8')
            self.assertIn('<main id="main" class="wrap zoom-below">', h, (lang, s))
            self.assertEqual(h.count('<div class="case-paper">'), 2 if s == 'smt' else 1, (lang, s))
            self.assertEqual(h.count('<div class="case-next">'), 1, (lang, s))

    def test_visible_text_unchanged_except_giant(self):
        """文案一个字不加不改：和 527b18b 比，可见文字只多了巨字那个词。"""
        for (lang, s), p in PAGES.items():
            old = at_base(p.relative_to(ROOT).as_posix())
            if old is None:
                self.skipTest(f'取不到 {BASE} 的旧文件')
            new = re.sub(r'<p class="h3-giant case-giant".*?</p>', ' ', p.read_text(encoding='utf-8'), flags=re.S)
            self.assertEqual(visible_text(new), visible_text(old), (lang, s))

    def test_home_html_unchanged_except_version(self):
        for rel in ('dist/index.html', 'dist/en/index.html'):
            old = at_base(rel)
            if old is None:
                self.skipTest(f'取不到 {BASE} 的旧文件')
            new = (ROOT / rel).read_text(encoding='utf-8')
            self.assertEqual(no_version(new), no_version(old), rel)


if __name__ == '__main__':
    unittest.main()
