"""滚动窗和活动页三栏滑到头以后，下一下滚轮或手指要能滚整页（2026-12-10，设计审查库试审「滚动卡住」）。
原来 overscroll-behavior:contain 一直开着，滑到头以后整页再也滚不动；现在只在框正被滚的时候开（site.js 加 / 去 data-held）。
手机（≤640）框里不滑：活动页三栏照常显示，滑动窗点开看整张。
真滚的验收（无头 Chrome，滚轮 + 手指拖，1440 / 390，中英）：tests/scroll_handoff.mjs。

Run: python3 -m unittest discover tests
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / 'dist' / 'styles.css').read_text(encoding='utf-8')
SITE = (ROOT / 'dist' / 'site.js').read_text(encoding='utf-8')


class ScrollHandoff(unittest.TestCase):
    def test_contain_only_while_held(self):
        view = re.search(r'\.shot-scroll__view\{([^}]+)\}', CSS).group(1)
        self.assertIn('overflow-y:auto', view)
        self.assertNotIn('overscroll-behavior', view, 'a window at its end must let the next push scroll the page')
        self.assertIn('.shot-scroll__view[data-held],.cp__col[data-held]{overscroll-behavior:contain}', CSS)

    def test_phones_do_not_scroll_inside(self):
        self.assertRegex(CSS, r'@media \(max-width:640px\)\{\s*\.shot-scroll__view\{overflow-y:hidden;cursor:zoom-in\}'
                              r'\s*\.shot-scroll__swipe\{display:none\}\s*\.shot-scroll__tap\{display:inline\}\s*\}')
        self.assertIn('.shot-scroll__tap{display:none}', CSS)

    def test_script_holds_and_lets_go(self):
        block = SITE[SITE.index('/* Scroll hand-off'):]
        for part in ("BOX = '.shot-scroll__view, .cp__col'", 'HOLD_MS = 350', "setAttribute('data-held', '')",
                     "removeAttribute('data-held')", "addEventListener('wheel'", "addEventListener('keydown'",
                     "addEventListener('scroll'", "matchMedia('(max-width:640px)')", ".querySelector('.shot-scroll__zoom')?.click()"):
            self.assertIn(part, block)
        self.assertNotIn('touchstart', block, 'touch never holds: a new swipe must move the page at once')
        # the wheel listener is passive, so the box has already moved when it runs: "at its end" is asked of where it rested
        self.assertIn('restTop.set(box, box.scrollTop)', block)
        self.assertIn('const at = restTop.get(box) ?? 0', block)

    def test_windows_are_whole_pixels(self):
        # 526.5 over 957.83 leaves 431.33 to scroll; Chrome stops a finger at 431 and the next swipe is lost on the third of a pixel
        block = SITE[SITE.index('/* Scroll hand-off'):]
        self.assertIn("view.style.height = Math.round(vh) + 'px'; img.style.height = Math.round(ih) + 'px'", block)
        self.assertIn("document.querySelectorAll('.shot-scroll__view').forEach(v => ro.observe(v))", block)
        self.assertIn('.shot-scroll__view,.shot-scroll__view img{height:auto!important}', CSS, 'print still shows the whole picture')

    def test_built_page_carries_both_hints(self):
        for lang, tap in (('', '点开看整张'), ('en/', 'Tap to see it all')):
            html = (ROOT / 'dist' / lang / 'work' / 'playbook' / 'index.html').read_text(encoding='utf-8')
            n = html.count('data-scroll-shot')
            self.assertGreaterEqual(n, 3)
            self.assertEqual(html.count(f'<span class="shot-scroll__tap">{tap}</span>'), n)

    def test_campaign_tip_only_on_wide_screens(self):
        # 2026-12-10, card 20261210-012 (Gemini's first review): phones do not scroll the columns, so the tip that says they do is wide-only
        self.assertIn('@media (max-width:640px){ol.studio__how li.studio__how-wide{display:none}}', CSS)
        for lang, tip in (('', '任务、物品、配方三栏各自滑'), ('en/', 'Missions, items and recipes scroll on their own')):
            html = (ROOT / 'dist' / lang / 'work' / 'playbook' / 'index.html').read_text(encoding='utf-8')
            self.assertEqual(html.count(f'<li class="studio__how-wide">{tip}</li>'), 1)
            self.assertEqual(html.count('studio__how-wide'), 1, 'only that tip is wide-only')


if __name__ == '__main__':
    unittest.main()
