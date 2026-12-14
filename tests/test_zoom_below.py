"""放大圆钮在图下面，不压图（2026-12-01，卡 20261201-008 第 2 版打回）：冰箱、青桔、兴业 SMT 三页；
2026-12-05 补上 PlayBook、Agent Matrix（卡 20261204-006）。
真页面上量压没压住的脚本：04-shared/qa/walkthrough/2026-12-05-圆钮-AgentMatrix-PlayBook/zoom-overlap.mjs（1440 / 390，中英；带 all 量五页）。

Run: python3 -m unittest discover tests
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from build import ZOOM_BELOW  # noqa: E402


class ZoomBelow(unittest.TestCase):
    def test_pages_carry_the_class(self):
        self.assertTrue({'commons-fridge', 'qingju', 'smt', 'playbook', 'agent-matrix'} <= set(ZOOM_BELOW))
        for slug in ZOOM_BELOW:
            for lang in ('', 'en/'):
                if slug == 'playbook' and not lang:
                    continue
                html = (ROOT / 'dist' / lang / 'work' / slug / 'index.html').read_text(encoding='utf-8')
                self.assertIn('<main id="main" class="wrap zoom-below">', html)

    def test_dot_is_placed_under_the_picture(self):
        css = (ROOT / 'dist' / 'styles.css').read_text(encoding='utf-8')
        self.assertRegex(css, r'\.zoom-below \.enlarge:not\(\.shot-scroll__zoom\)::after\{[^}]*bottom:auto;top:calc\(100% \+')


if __name__ == '__main__':
    unittest.main()
