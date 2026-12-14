"""中文样板的正文、旧组件和发布边界。"""

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build
import pc_pb
import prototypes
import tpl
import tpl_pb as pb
from cases import CASES
from figures import FIGURES


class Page(HTMLParser):
    """记录标签属性，正文只取可读的文本节点，不把替代文字和脚本算进去。"""

    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.text = []
        self.hidden = 0
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag in ('img', 'input', 'br', 'hr', 'source', 'track', 'link', 'meta', 'wbr'):
            return
        if self.hidden or tag in ('head', 'script', 'style', 'template') or 'hidden' in attrs or attrs.get('aria-hidden') == 'true':
            self.hidden += 1

    def handle_endtag(self, tag):
        if self.hidden:
            self.hidden -= 1

    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.text.append(data.strip())

    def find(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


def visible(html):
    return ''.join(Page(html).text)


def pc_copy(html):
    for old, new in pc_pb.REPLACE:
        html = html.replace(old, new)
    return html


def main(html):
    return html.split('<main ', 1)[1].split('>', 1)[1].split('</main>', 1)[0]


def expected_copy():
    """按阅读顺序列出全部允许的文字，连同复用的页头、步骤卡、折叠区和下一项。"""
    case = CASES['playbook']
    i = [p['slug'] for p in build.PROJECTS].index('playbook')
    project = build.PROJECTS[i]
    yield from ['← 全部作品', project['name'], project['year'], project['type'][0]]
    yield from pb.HEADER['title']
    yield pb.HEADER['deck']
    for fact in case['facts']:
        yield from [fact[0], fact[2]]
    yield from ['一眼看完', pb.GLANCE['text']]
    for cell in pb.GLANCE['cells']:
        yield from cell
    yield from ['一图看懂', pb.ANCHOR['title']]
    for n, point in enumerate(pb.ANCHOR['principles'], 1):
        yield from [f'{n:02d}', point]
    yield '概览'
    for n, ch in enumerate(pb.CHAPTERS, 1):
        yield from [f'{n:02d}', ch['topic']]
    decision = 0
    for n, ch in enumerate(pb.CHAPTERS, 1):
        yield from [f'{n:02d} — {ch["topic"]}', ch['title']]
        yield from ch.get('paragraphs', [])
        if n < 6:
            yield from ['看什么', ch['look']]
        if n == 1:
            for step in case['sections'][0]['steps']:
                yield from (pc_copy(field[0]) for field in step)
            yield ch['thesis']
        for card in ch.get('decisions', []):
            decision += 1
            yield from [f'{decision:02d}', f'<strong>{card["title"]}</strong>', card['reason']]
        if n == 3:
            yield from ['更多 App 设计', ch['more']]
            for s in case['sections'][3:6]:
                yield from [pc_copy(s['label'][0]), pc_copy(s['title'][0])]
        for block in ch.get('blocks', []):
            yield from block
    yield from ['下一个项目', build.PROJECTS[i + 1]['name']]


class TemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.routes = tpl.routes()
        cls.pages = dict(cls.routes)
        cls.samples = [cls.pages['sample/playbook-' + theme] for theme in ('dark', 'light')]

    def test_routes_written_and_current(self):
        self.assertEqual([route for route, _ in self.routes], [
            'sample/playbook-dark', 'sample/playbook-light', 'sample/parts-dark', 'sample/parts-light'])
        for route, html in self.routes:
            file = build.OUT / route / 'index.html'
            self.assertEqual(file.read_bytes(), build.stamp_images(html).encode('utf-8'), route)

    def test_themes_only_change_shell(self):
        for kind in ('playbook', 'parts'):
            dark, light = (self.pages[f'sample/{kind}-{t}'] for t in ('dark', 'light'))
            self.assertIn('tpl--dark', dark)
            self.assertIn('tpl--light', light)
            for asset in ('/case3d.css', '/case3d.js'):
                self.assertIn(asset, dark)
                self.assertNotIn(asset, light)
            stripped = re.sub(r'<(?:link|script) [^>]*"/case3d\.[^>]+>(?:</script>)?\n', '', dark)
            self.assertEqual(stripped.replace('tpl--dark', 'tpl--light'), light)

    def test_shell_and_local_resources(self):
        for route, html in self.routes:
            page = Page(html)
            self.assertEqual(len(page.find('h1')), 1, route)
            self.assertIn('<meta name="robots" content="noindex">', html.split('</head>')[0])
            self.assertNotIn('pc-story.js', html)
            self.assertNotIn('pc-copy', html)
            for path in ('/styles.css', '/site.js', '/prototype.js', '/tpl.css', '/tpl.js'):
                self.assertIn(path, html)
            for tag, attrs in page.tags:
                if tag != 'a':
                    for key in ('src', 'srcset', 'href', 'poster', 'data-full', 'style'):
                        self.assertNotRegex(attrs.get(key, ''), r'(?i)(?:https?:)?//', (route, tag, key))
                if tag in ('img', 'script', 'link') and (src := attrs.get('src') or attrs.get('href')):
                    self.assertTrue((build.OUT / src.split('?')[0].lstrip('/')).is_file(), src)
        css = (build.OUT / 'tpl.css').read_text(encoding='utf-8')
        self.assertNotRegex(css, r'(?i)@import|@font-face|https?://')

    def test_no_incoming_links(self):
        self.assertNotIn('/sample/', (build.OUT / 'sitemap.xml').read_text(encoding='utf-8'))
        for path in build.OUT.rglob('*.html'):
            if path.relative_to(build.OUT).parts[0] != 'sample':
                self.assertNotRegex(path.read_text(encoding='utf-8'), r'''href=["'][^"']*\bsample/''', path)

    def test_chapters_and_navigation(self):
        for html in self.samples:
            page = Page(html)
            ids = [attrs['id'] for _, attrs in page.tags if 'id' in attrs]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertIn('try', ids)
            self.assertNotIn('#section-', html)
            self.assertNotIn('class="case-brief"', html)
            self.assertNotIn('case-hero', html)
            toc = Page(re.search(r'<nav\b.*?</nav>', main(html), re.S)[0])
            targets = ['tpl-overview'] + [f'tpl-{n}' for n in range(1, 7)]
            self.assertEqual([a['href'] for a in toc.find('a')], ['#' + t for t in targets])
            for target in targets:
                self.assertIn(target, ids)
            self.assertEqual([s['id'] for s in page.find('section') if 'tpl-chapter' in s.get('class', '')],
                             targets[1:])
            self.assertLess(ids.index('tpl-3'), ids.index('tpl-more'))
            self.assertLess(ids.index('tpl-more'), ids.index('tpl-4'))
            self.assertEqual(len([d for d in page.find('details') if 'case-module--thumb' in d.get('class', '')]), 3)
            self.assertEqual(html.count('data-component="evidence"'), 5)
            self.assertEqual(html.count('data-component="thesis"'), 1)
            self.assertNotIn('data-component="compare"', html)

    def test_copy_exact_and_no_extra_text(self):
        expected = list(expected_copy())
        for html in self.samples:
            body = main(html)
            # 先逐件确认现成图、演示和折叠正文原样出现，再把它们从文案核对中扣除。
            borrowed = [build.figure_html(f, 'zh') for n in (1, 2, 3, '3b', 7, 9, 10)
                        for f in FIGURES['playbook', n]]
            borrowed += [prototypes.section_demo('playbook', n, 'zh') for n in (8, 10)]
            borrowed += [pc_copy(build._section_inner(s, 'playbook', n, 'zh'))
                         for n, s in enumerate(CASES['playbook']['sections'], 1) if s.get('more')]
            for fragment in filter(None, borrowed):
                self.assertEqual(body.count(fragment), 1, fragment[:80])
                body = body.replace(fragment, '')
            for sentence in expected:
                self.assertIn(sentence, body)
            self.assertEqual(visible(body), ''.join(visible(s) for s in expected))
            self.assertEqual(re.findall(r'<strong>(.*?)</strong>', body),
                             re.findall(r'<strong>(.*?)</strong>', ''.join(expected)))

    def test_evidence_order(self):
        def fig(n, index=0):
            return build.figure_html(FIGURES['playbook', n][index], 'zh')

        ordered = [fig(1), 'id="tpl-1"', 'class="steps"', 'class="tpl-thesis"', 'id="tpl-2"', fig(2),
                   'id="tpl-3"', fig(3), pb.CHAPTERS[2]['decisions'][0]['title'], fig('3b'), 'id="tpl-more"',
                   'id="tpl-4"', fig(7), 'id="try"', pb.CHAPTERS[3]['decisions'][0]['title'],
                   'id="tpl-5"', fig(9), fig(9, 1), fig(9, 2), 'id="tpl-6"', 'class="tpl-reflect"', fig(10)]
        for html in self.samples:
            positions = [html.index(item) for item in ordered]
            self.assertEqual(positions, sorted(positions))

    def test_parts_and_accessible_comparison(self):
        for route, html in self.routes:
            if not route.startswith('sample/parts-'):
                continue
            for part in ('glance', 'thesis', 'decisions', 'compare', 'evidence'):
                self.assertEqual(html.count(f'data-component="{part}"'), 1)
            fragment = html.split('data-component="compare">')[1].split('</figure>')[0]
            page = Page(fragment)
            slider, = page.find('input')
            self.assertEqual(slider['type'], 'range')
            self.assertFalse({'disabled', 'hidden', 'inert'} & slider.keys())
            self.assertNotEqual(slider.get('tabindex'), '-1')
            self.assertEqual(slider['aria-label'], '改版前 / 改版后')
            self.assertIn('50%', slider['aria-valuetext'])
            self.assertIn('示例：两张 PlayBook 界面，只为演示拖动', visible(fragment))
            self.assertNotIn('tpl-compare__stage--ready', fragment)
            self.assertNotIn('hidden', fragment.split('<input')[0])
            first, second = page.find('img')
            self.assertNotEqual(first['src'], second['src'])
            for img in (first, second):
                self.assertTrue(img['alt'].strip())
                self.assertTrue(img['src'].startswith('/assets/work/playbook/'))
            self.assertEqual((first['width'], first['height']), (second['width'], second['height']))
            self.assertLess(fragment.rindex('<img '), fragment.index('<input '))
        css = (build.OUT / 'tpl.css').read_text(encoding='utf-8')
        self.assertIn('input:focus-visible', css)
        self.assertIn('touch-action: pan-y', css)
        self.assertIn('.tpl-compare__stage--ready img + img', css)


if __name__ == '__main__':
    unittest.main()
