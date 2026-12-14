"""构建后核对章节页、图片、站点外壳和主题色。"""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
from types import SimpleNamespace
import unittest

import build
import story
import story_pb


DIST = Path(__file__).resolve().parents[1] / 'dist'
PAGE = (DIST / 'work/playbook/index.html').read_text(encoding='utf-8')
IDS = ['overview', 'challenge', 'mechanism', 'decisions', 'outcome', 'reflection']
NAMES = ['项目概述', '设计挑战', '用户与产品机制', '关键发现与设计决策', '最终设计与项目成果', '个人复盘']


class Tags(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def all(self, name):
        return [attrs for tag, attrs in self.tags if tag == name]


class StoryPage(unittest.TestCase):
    def test_sections(self):
        tags = Tags(PAGE)
        sections = tags.all('section')
        self.assertEqual([s['id'] for s in sections], IDS)
        for sec in sections:
            self.assertEqual((sec['class'], sec['tabindex']), ('st-sec', '-1'))
        self.assertEqual(re.findall(r'<p class="st-kicker"><b>(\d+)</b>([^<]+)', PAGE),
                         [(f'{i:02d}', name) for i, name in enumerate(NAMES, 1)])
        self.assertEqual(PAGE.count('<em class="st-draft">提纲稿，内容你后续调</em>'), 5)
        self.assertEqual(len(tags.all('h1')), 1)
        self.assertIn('<h1>PlayBook<span>.</span></h1>', PAGE)
        self.assertEqual(PAGE.count('id="try"'), 1)
        outcome = PAGE.split('id="outcome"')[1].split('</section>')[0]
        self.assertEqual(Tags(outcome).all('figure')[0]['id'], 'try')
        for word in ('链上', 'Web3'):
            self.assertNotIn(word, PAGE)

    def test_chapter_links(self):
        nav = re.search(r'<nav class="st-side".*?</nav>', PAGE, re.S).group()
        links = Tags(nav).all('a')
        self.assertEqual(len(links), 8)
        self.assertEqual([a['aria-label'] for a in links], ['全部作品', *NAMES, '回到顶部'])
        self.assertEqual([a['href'] for a in links], ['/#work', *['#' + key for key in IDS], '#overview'])
        self.assertEqual(links[0]['class'], 'st-side__back')
        self.assertIn('data-top', links[-1])
        self.assertEqual([a.get('aria-current') for a in links], [None, 'true'] + [None] * 6)
        self.assertEqual(links[1]['class'], 'on')
        self.assertEqual(len(Tags(nav).all('svg')), len(links))

    def test_images(self):
        images = Tags(PAGE).all('img')
        for i, img in enumerate(images):
            self.assertTrue(img['alt'].strip(), img)
            name, version = re.fullmatch(r'/assets/work/(.+)\.webp\?v=([a-f0-9]{8})', img['src']).groups()
            self.assertEqual([int(img['width']), int(img['height'])], build.MANIFEST[name])
            self.assertEqual(version, hashlib.sha1((DIST / 'assets/work' / (name + '.webp')).read_bytes()).hexdigest()[:8])
            if i < 2:
                self.assertNotIn('loading', img)
            else:
                self.assertEqual((img['loading'], img['decoding']), ('lazy', 'async'))
        main = PAGE.split('<main id="main" class="st-main">')[1].split('</main>')[0]
        pictures = Tags(main).all('img')
        self.assertEqual(len(pictures), 16)
        buttons = Tags(main).all('button')
        self.assertEqual(len(buttons), len(pictures))
        for button, pic in zip(buttons, pictures):
            self.assertEqual(button['class'], 'st-zoom')
            self.assertEqual(button['type'], 'button')
            self.assertIn('data-st-zoom', button)
            self.assertEqual(button['aria-label'], '放大看：' + pic['alt'])
        self.assertNotIn('data-enlarge', PAGE)
        self.assertIn('<dialog class="st-box" aria-label="看大图">', PAGE)

    def test_shared_header_and_footer(self):
        self.assertIn(build.topbar('zh', '/work/playbook/', 'work'), PAGE)
        # 页脚之后的旧看图框不用，页脚内的图片照常加内容号。
        footer = build.stamp_images(build.footer('zh')).split('</footer>')[0] + '</footer>'
        self.assertIn(footer, PAGE)
        self.assertIn('initial-scale=1,viewport-fit=cover"', PAGE)
        self.assertIn('<meta name="theme-color" content="#FFFFFF">', PAGE)
        self.assertIn(f'<style id="st-theme">{story.theme_css(story_pb.THEME)}</style>', PAGE)
        for name in ('story.css', 'story.js'):
            version = hashlib.sha1((DIST / name).read_bytes()).hexdigest()[:8]
            self.assertEqual(PAGE.count(f'"/{name}?v={version}"'), 1)
        self.assertRegex(PAGE, r'<script src="/story\.js\?v=[a-f0-9]{8}" defer></script>')

    def test_no_other_page_uses_story(self):
        for path in DIST.rglob('index.html'):
            if path != DIST / 'work/playbook/index.html':
                html = path.read_text(encoding='utf-8')
                for marker in ('"/story.css?', '"/story.js?', 'id="st-theme"'):
                    self.assertNotIn(marker, html, path)

    def test_content_is_separate_and_escaped(self):
        source = Path(story.__file__).read_text(encoding='utf-8')
        for word in ('playbook', '主播'):
            self.assertNotIn(word, source.lower())
        pair = ('中文', 'A & "B" <C>')
        module = SimpleNamespace(SECTIONS=[dict(id='start', name=pair, icon='home', blocks=[
            ('title', pair), ('shot', dict(name='example', alt=pair, caption=pair)),
        ])])
        html = story.render(module, 'en', size=lambda n: (42, 24), back_href='/?a=1&b=2')
        self.assertNotIn('中文', html)
        self.assertIn('alt="A &amp; &quot;B&quot; &lt;C&gt;"', html)
        self.assertIn('<h1>A &amp; &quot;B&quot; &lt;C&gt;<span>.</span></h1>', html)
        self.assertIn('href="/?a=1&amp;b=2"', html)


class Theme(unittest.TestCase):
    def test_colors(self):
        expected = {
            'bg': '#FFFFFF', 'surface': '#FFFFFF', 'text': '#1A1A1B', 'accent': '#C93636',
            'accent-2': '#FF7A55', 'on-accent': '#FFFFFF', 'frame': '#141417',
            'cover': 'linear-gradient(121deg,#FF7A55,#C93636)',
            'copy': '#484849', 'muted': '#717172', 'panel': '#F6F6F6', 'callout': '#FCF3F3',
            'line': 'rgba(26,26,27,0.11)', 'tint': 'rgba(201,54,54,0.09)', 'tint-2': 'rgba(201,54,54,0.14)',
            'glass': 'rgba(255,255,255,0.72)', 'glass-2': 'rgba(255,255,255,0.86)',
        }
        colors = story.theme_vars(story_pb.THEME)
        self.assertTrue(all(k.startswith('--st-') for k in colors))
        for k, value in expected.items():
            self.assertEqual(colors['--st-' + k], value, k)
        self.assertGreaterEqual(story.contrast(colors['--st-text'], colors['--st-bg']), 7)
        custom = {**story.SAMPLE_THEMES['agent-matrix'], 'cover': '#ABCDEF'}
        for key in ('cover', 'frame', 'on-accent'):
            self.assertEqual(story.theme_vars(custom)['--st-' + key], custom[key])

    def test_contrast(self):
        self.assertAlmostEqual(story.contrast('#FFFFFF', '#000000'), 21)
        self.assertAlmostEqual(story.contrast('#777777', '#FFFFFF'), 4.478, places=3)
        for theme in [story_pb.THEME, story.SAMPLE_THEMES['smt'], story.SAMPLE_THEMES['agent-matrix']]:
            colors = story.theme_vars(theme)
            for name in ('--st-accent', '--st-muted'):
                self.assertGreaterEqual(story.contrast(colors[name], theme['bg']), 4.5, (name, theme))
            # 图注也落在图的浅灰底板上
            self.assertGreaterEqual(story.contrast(colors['--st-muted'], colors['--st-panel']), 4.5, theme)
            self.assertNotIn('color-mix', story.theme_css(theme))
        self.assertEqual(story.theme_vars(story.SAMPLE_THEMES['smt'])['--st-muted'], '#616981')


if __name__ == '__main__':
    unittest.main()
