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
SHELL_PAGES = {k: p for k, p in PAGES.items() if k != ('zh', 'playbook')}
BASE = '527b18b'   # 首页试做稿：这个分支开出来的地方


def at_base(rel):
    """527b18b 那一版的文件；没有 git 或取不到就返回 None（测试跳过）。"""
    try:
        r = subprocess.run(['git', 'show', f'{BASE}:{rel}'], cwd=ROOT, capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


EXPLORE_HEAD_OLD = 'h3-explore__head h3-in"><h2>'
EXPLORE_HEAD_NEW = ('h3-explore__head h3-head h3-head--left h3-in">'
                    '<p class="h3-giant" aria-hidden="true"><span lang="en">EXPLORATIONS</span></p><h2>')
# 2026-12-10 卡 20261210-003：首屏半身像换成 2.5D 形象。放行的只有：多引一个 avatar3d.js（正好一次）、.h3-bust 上两张贴图地址（正好一次）、
# 半身像换了图（内容号和宽高跟着变）。
AVATAR_SCRIPT = re.compile(r'<script src="/avatar3d\.js\?v=\w+" defer></script>\n')
AVATAR_MAPS = re.compile(r' data-depth="/assets/work/tobie/bust-depth\.webp\?v=\w+" data-normal="/assets/work/tobie/bust-normal\.webp\?v=\w+"')
BUST_URL = re.compile(r'/assets/work/tobie/bust\.webp\?v=\w+')
BUST_SIZE_NEW, BUST_SIZE_OLD = 'width="1042" height="1414" alt="" class="h3-bust__img"', 'width="1040" height="1448" alt="" class="h3-bust__img"'


# 2026-12-10（预览分支 preview/am-regroup，做法单 07「Agent Matrix 按三版重排」）：这个案例的正文整个重写了，标题、导语跟着换。
# 案例页的可见文字不再和 527b18b 比；首页只放行这个案例卡片的标题和摘要（换回旧字以后别的地方仍然一个字都不许变）。
AM_REGROUP = 'agent-matrix'
# 2026-12-11（卡 20261211-001 叙事改文案，预览分支 preview/narrative-copy）：PlayBook、兴业 SMT、冰箱、青桔四个案例的正文照本人回答重写，
# 首页的作品集导语、四张卡片的标题和摘要、五个方法行的小字跟着换。这四页正文不再和 527b18b 比；
# 首页把这几处文字换成占位以后和 d7a89b7（改文案前的 main，那一版首页和 527b18b 比是过的）比，别的地方仍然一个字都不许变。
COPY_REWRITE = {'playbook', 'smt', 'commons-fridge', 'qingju'}
COPY_BASE = 'd7a89b7'
COPY_SPOTS = [   # (正则, 中英文各页应命中的次数)
    (re.compile(r'(<h2>(?:精选作品|Selected work)</h2><p>)[^<]*(</p>)'), 1),
    (re.compile(r'(<h3><a href="/(?:en/)?work/playbook/">)[^<]*(</a></h3>)'), 1),   # 卡片标题只换了 PlayBook 一张
    (re.compile(r'(<div class="h3-card__copy"><p>)[^<]*(</p>)'), 5),
    (re.compile(r'(<span class="h3-step__text"><b>[^<]*</b><small>)[^<]*(</small>)'), 5),
    # 2026-12-11 全站复审电脑端第一轮（预览分支 preview/desktop-narrative）：首页 2、9 每张卡的药丸标签换成一行「看点」（中英文结构一起换）；
    # 首页 14「关于」表在所在地后面加一行工作许可。旧页没有这一行，占位时连行一起去掉
    (re.compile(r'(<div class="h3-card__copy"><p>…</p>)(?:<ul class="chips">(?:<li class="chip">[^<]*</li>)*</ul>|<p class="h3-card__look">(?:(?!</p>).)*</p>)(</div>)'), 5),
    (re.compile(r'(<dt>(?:所在地|Based in)</dt><dd>[^<]*</dd></div>\n)(?:   <div><dt>(?:工作许可|Right to work)</dt><dd>[^<]*</dd></div>\n)?(   <div><dt>(?:到岗|Availability)</dt>)'), 1),
]


def copy_spots_out(h, rel):
    """把首页改文案的那几处换成占位；每处命中次数不对就报错（免得正则落空、测试白过）。"""
    for rx, n in COPY_SPOTS:
        h, k = rx.subn(lambda m: m.group(1) + '…' + m.group(2), h)
        assert k == n, (rel, rx.pattern, k)
    return h


def am_home_back(h):
    """首页里 Agent Matrix 卡片的新标题、新摘要换回 527b18b 那一版的字（中英文各一处）。"""
    from build import PROJECTS
    old = at_base('cases.py'), at_base('build.py')
    if None in old:
        return h
    p = next(x for x in PROJECTS if x['slug'] == AM_REGROUP)
    ns = {}
    exec(compile(old[0], 'cases_527b18b', 'exec'), ns)
    old_deck = ns['CASES'][AM_REGROUP]['deck']
    old_title = (['我先设计 AI 怎么问我，再用它改这份作品集。', 'I designed how AI asks me. Then I used it to rework this portfolio.'])
    for new, prev in zip(p['title'] + p['summary'], old_title + old_deck):
        if new in h:
            h = h.replace(new, prev)
    return h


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

    def test_playbook_chinese_story(self):
        h = PAGES['zh', 'playbook'].read_text(encoding='utf-8')
        self.assertIn('<body class="story">', h)
        self.assertNotIn('case3d.css', h)
        self.assertNotIn('case3d.js', h)
        self.assertNotIn('home3d', h)

    def test_class_and_stylesheet_on_shell_pages(self):
        for k, p in SHELL_PAGES.items():
            h = p.read_text(encoding='utf-8')
            self.assertRegex(h, r'<body class="[^"]*\bcase3d\b', k)
            self.assertIn(f'<link rel="stylesheet" href="/case3d.css?v={VERSION}">', h, k)
            self.assertNotIn('home3d', h, k)   # 案例页不引首页的样式和脚本

    def test_giant_word_is_decorative(self):
        for (lang, s), p in SHELL_PAGES.items():
            h = p.read_text(encoding='utf-8')
            g = re.findall(r'<p class="h3-giant case-giant"([^>]*)><span lang="en">([^<]*)</span></p>', h)
            self.assertEqual(len(g), 1, (lang, s))   # 兴业 SMT 的大通 tab 不另加
            self.assertIn('aria-hidden="true"', g[0][0], (lang, s))
            self.assertEqual(g[0][1], WORDS[s], (lang, s))

    def test_one_h1(self):
        for k, p in PAGES.items():
            self.assertEqual(len(re.findall(r'<h1\b', p.read_text(encoding='utf-8'))), 1, k)

    def test_theme_color(self):
        for k, p in SHELL_PAGES.items():
            self.assertIn('<meta name="theme-color" content="#0C0C0C">', p.read_text(encoding='utf-8'), k)

    def test_back_link_above_giant(self):
        """口味卡第 2 件（2026-12-09）：「← 全部作品」在源码里排在巨字前面、直接挂在页头的 .wrap 下（不在 header、tab 条里）；
        SMT 的 tab 条仍在巨字后面。"""
        for (lang, s), p in SHELL_PAGES.items():
            h = p.read_text(encoding='utf-8')
            m = re.search(r'<div class="case-top( case-top--tabs)?"><div class="wrap">\n<a class="back" href="[^"]+">[^<]+</a>\n<p class="h3-giant case-giant"', h)
            self.assertIsNotNone(m, (lang, s))
            self.assertEqual(h.count('class="back"'), 1, (lang, s))
            if s == 'smt':
                self.assertLess(h.index('case-giant'), h.index('case-tabs__list'), (lang, s))

    def test_paper_and_next_wrappers(self):
        for (lang, s), p in SHELL_PAGES.items():
            h = p.read_text(encoding='utf-8')
            self.assertIn('<main id="main" class="wrap zoom-below">', h, (lang, s))
            self.assertEqual(h.count('<div class="case-paper">'), 2 if s == 'smt' else 1, (lang, s))
            self.assertEqual(h.count('<div class="case-next">'), 1, (lang, s))

    def test_visible_text_unchanged_except_giant(self):
        """文案一个字不加不改：和 527b18b 比，可见文字只多了巨字那个词。"""
        for (lang, s), p in PAGES.items():
            if s == AM_REGROUP or s in COPY_REWRITE:
                continue
            old = at_base(p.relative_to(ROOT).as_posix())
            if old is None:
                self.skipTest(f'取不到 {BASE} 的旧文件')
            new = re.sub(r'<p class="h3-giant case-giant".*?</p>', ' ', p.read_text(encoding='utf-8'), flags=re.S)
            # 2026-12-10（设计审查库试审「滚动卡住」）：滑动窗多了手机上才显示的「点开看整张」，这里不算改文案
            new = re.sub(r'<span class="shot-scroll__tap">[^<]*</span>', '', new)
            self.assertEqual(visible_text(new), visible_text(old), (lang, s))

    def test_home_html_unchanged_except_version(self):
        """首页原有结构照旧比对。中文新增的脚本和数据另有独立的内容与版本断言。
        d7a89b7 那一版首页和 527b18b 的比较（巨字 EXPLORATIONS、2.5D 半身像、Agent Matrix 卡片新字）是过的，所以照样管得住壳。"""
        for rel in ('dist/index.html', 'dist/en/index.html'):
            r = subprocess.run(['git', 'show', f'{COPY_BASE}:{rel}'], cwd=ROOT, capture_output=True, timeout=30)
            if r.returncode != 0:
                self.skipTest(f'取不到 {COPY_BASE} 的旧文件')
            old = copy_spots_out(r.stdout.decode('utf-8'), rel)
            new = copy_spots_out((ROOT / rel).read_text(encoding='utf-8'), rel)
            # 2026-12-14 顶栏统一：首页原来的「跳到正文」和首屏里的 .h3-nav 换成和案例页同一个 topbar()；两边都拿掉再比，别处仍然一个字都不许变
            old, k_old = re.subn(r'<a class="skip" href="#intro">[^<]*</a>\n(?:(?!<header class="h3-hero").)*?(?=<header class="h3-hero")', '', old, flags=re.S)
            old, k_nav = re.subn(r'\n?\s*<nav class="h3-nav[ "].*?</nav>', '', old, flags=re.S)
            new, k_new = re.subn(r'<a class="skip" href="#intro">[^<]*</a>\n<header class="topbar".*?</header>\n', '', new, flags=re.S)
            self.assertEqual((k_old, k_nav, k_new), (1, 1, 1), rel)
            if rel == 'dist/index.html':
                # 只接受带内容哈希的新入口和恰好一个 JSON 数据块。
                new, scripts = re.subn(r'<script src="/pc-story\.js\?v=[0-9a-f]{10}" defer></script>\n', '', new)
                new, blocks = re.subn(r'<script type="application/json" id="pc-copy">[^<]*</script>\n', '', new)
                self.assertEqual((scripts, blocks), (1,1))
                new, bumps = re.subn(r'(/(?:site|prototype)\.js\?v=)[0-9a-f]{10}"', r'\g<1>X"', new)
                self.assertEqual(bumps, 2)
            self.assertEqual(no_version(new), no_version(old), rel)

# ---------- 修改单第 1 轮 A1、A2：壳的样式不许写到浅色纸里面去 ----------
SHELL_ANCESTOR = re.compile(r'\.(?:topbar|case-top|case-next|contact)(?![\w-])|\.contact__[\w-]+')   # 页脚自己的 .contact__* 子类，下面另查 HTML 不在纸里
SHELL_ITSELF = {'.case3d', '.case3d main.wrap', '.case3d .case-paper', ':is(.home3d,.case3d)',
                'html:not(.js) .case3d .case-tab+.case-tab'}   # .case-tab 是 SMT 每个 tab 的外壳，纸在它里面
INTO_PAPER_OK = {   # 只有这几条可以写到纸里面：封面块上边距（第 4 条）、封面下面的主按钮（第 7 条，含 B4）
    '.case3d .case-paper .case-hero',
    '.case3d .case-hero__actions .btn:not(.btn--ghost)',
    '.case3d .case-hero__actions .btn:not(.btn--ghost):hover',
    '.case3d .case-paper .case-hero__actions .btn:not(.btn--ghost):hover',
    '.case3d .case-paper .case-hero__actions .btn:not(.btn--ghost)',
}
GIANT_ONLY = {':is(.home3d,.case3d) .h3-giant', ':is(.home3d,.case3d) .h3-giant span'}   # 巨字的类只在页头里用，下面另查 HTML


def css_selectors(css):
    """所有样式规则的选择器（@media 里的也算），逗号拆开、压掉空白。"""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, buf, depth_rule = [], '', 0
    for ch in css:
        if depth_rule:
            depth_rule += (ch == '{') - (ch == '}')
            continue
        if ch == '{':
            pre = buf.strip()
            buf = ''
            if not pre.startswith('@'):
                parts, cur, par = [], '', 0
                for c in pre:
                    par += (c == '(') - (c == ')')
                    if c == ',' and par == 0:
                        parts.append(cur); cur = ''
                    else:
                        cur += c
                parts.append(cur)
                out += [re.sub(r'\s+', ' ', x).strip() for x in parts]
                depth_rule = 1
        elif ch in ';}':
            buf = ''
        else:
            buf += ch
    return out


class Case3DScope(unittest.TestCase):
    def check(self, sels):
        bad = []
        for sel in sels:
            if sel in SHELL_ITSELF or sel in INTO_PAPER_OK or sel in GIANT_ONLY:
                continue
            if '.case-paper' in sel or not SHELL_ANCESTOR.search(sel):
                bad.append(sel)
        self.assertEqual(bad, [], '这些选择器没带壳的祖先，可能选中纸里面的东西')

    def test_case3d_css_selectors_stay_in_shell(self):
        sels = css_selectors((DIST / 'case3d.css').read_text(encoding='utf-8'))
        self.assertGreater(len(sels), 20)   # 2026-12-14 顶栏统一后，顶栏那一大段搬去 styles.css 第 5 节，这里少了二十多条
        self.check(sels)

    def test_styles_section21_case3d_selectors_stay_in_shell(self):
        css = (DIST / 'styles.css').read_text(encoding='utf-8')
        i = css.find('21. 首页 3D 首屏和案例页共用')
        self.assertGreater(i, 0)
        sels = [x for x in css_selectors(css[css.rfind('/*', 0, i):]) if '.case3d' in x]
        self.assertGreater(len(sels), 5)
        self.check(sels)

    def test_giant_capped_at_72(self):
        """口味卡第 1 件（2026-12-09）：巨字封顶 4.5rem（72px），算法不变。"""
        css = (DIST / 'case3d.css').read_text(encoding='utf-8')
        self.assertIn('.case3d .case-top .case-giant{--k:9.4;font-size:min(4.5rem,calc(100cqw / var(--k)))', css)
        self.assertNotIn('min(6rem', css)

    def test_next_project_smaller(self):
        """口味卡第 3 件（2026-12-09）：「下一个项目」的留白、项目名、箭头圆钮都缩小一档。"""
        css = (DIST / 'case3d.css').read_text(encoding='utf-8')
        self.assertIn('.case3d .case-next{padding:48px 0 clamp(56px,4.5vw,64px);', css)
        self.assertIn('font-size:clamp(1.75rem,1rem + 2.4vw,3.25rem)', css)
        self.assertIn('width:clamp(48px,4.5vw,68px);height:clamp(48px,4.5vw,68px);font-size:clamp(18px,1.8vw,26px)', css)

    def test_brief_line_dimmed_and_spec_bottom_gone(self):
        """口味卡第 4 件（2026-12-09）：摘要顶线 28%；事实卡底线按断点去掉。"""
        css = (DIST / 'case3d.css').read_text(encoding='utf-8')
        self.assertIn('.case3d .case-top .case-brief{margin-top:var(--s-6);border-top-color:rgba(215,226,234,.28)}', css)
        self.assertIn('@media (min-width:861px){.case3d .case-top .case-spec>div{border-bottom:0}}', css)
        self.assertIn('@media (min-width:521px) and (max-width:860px){.case3d .case-top .case-spec>div:nth-child(n+3){border-bottom:0}}', css)
        self.assertIn('@media (max-width:520px){.case3d .case-top .case-spec>div:last-child{border-bottom:0}}', css)

    def test_mobile_header_tighter(self):
        """口味卡第 5 件（2026-12-09）：520 以下页头收紧一档；返回链接挪到巨字上面以后，选它的那条照新结构写。"""
        css = (DIST / 'case3d.css').read_text(encoding='utf-8')
        m = re.search(r'@media \(max-width:520px\)\{\n  \.case3d main>\.case-top\{padding-top:12px\}\n(.*?)\n\}', css, re.S)
        self.assertIsNotNone(m)
        self.assertIn('.case3d .case-top>.wrap>.back{margin-bottom:12px}', m.group(1))
        self.assertIn('.case3d .case-top .case-brief{margin-top:24px}', m.group(1))
        self.assertIn('.case3d .case-top :is(.case-brief,.case-spec)>div{padding-top:12px;padding-bottom:12px}', m.group(1))
        self.assertNotIn(':is(.case-head,.case-tabs) .back', css)   # 旧结构的选择器选不中了，不该留着

    def test_mobile_menu_rows(self):
        """口味卡第 6 件（2026-12-09）的圆角行，2026-12-14 顶栏统一后写在 styles.css 第 5 节、三类页面共用：
        860 以下展开成顶栏下面的深色卡片（左右 12、圆角 20、内边距 8），每行 48 高、12 圆角，当前项浅底；
        带 .nav.is-open 的规则都只在 860 以下的媒体查询里，电脑宽度的顶栏一条都不动。"""
        css = (DIST / 'styles.css').read_text(encoding='utf-8')
        for rule in ('.topbar .nav.is-open{grid-column:auto;position:absolute;left:12px;right:12px;top:64px;display:grid;gap:2px;height:auto;padding:8px;border-radius:20px;',
                     '.topbar .nav.is-open a{height:48px;padding:0 14px;border-radius:12px;font-size:1rem}',
                     '.topbar .nav.is-open a[aria-current]{background:rgba(255,255,255,.12);color:#fff}'):
            self.assertIn(rule, css, rule)
        self.assertNotIn('.nav.is-open', (DIST / 'case3d.css').read_text(encoding='utf-8'))   # 案例页不再有自己的一套
        depth, media, bad = 0, [], []
        for m in re.finditer(r'@media([^{]*)\{|\{|\}|([^{}]+)', re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
            if m.group(1) is not None:
                media.append((m.group(1), depth)); depth += 1
            elif m.group(0) == '{':
                depth += 1
            elif m.group(0) == '}':
                depth -= 1
                if media and media[-1][1] == depth:
                    media.pop()
            elif '.nav.is-open' in (m.group(2) or '') and depth == len(media):
                if not any('max-width:860px' in q for q, _ in media):
                    bad.append(m.group(2).strip()[:80])
        self.assertEqual(bad, [])
        self.assertNotIn('.nav.is-open a{border-bottom-color', css)


    def test_checker_catches_the_old_leak(self):
        with self.assertRaises(AssertionError):
            self.check(css_selectors('.case3d .case-brief dt,.case3d .case-spec dt{color:red}'))

    def test_giant_and_footer_classes_never_inside_paper(self):
        for key, p in PAGES.items():
            h = p.read_text(encoding='utf-8')
            for part in re.split(r'class="case-paper"', h)[1:]:
                part = part.split('class="case-next"')[0].split('class="case-tab"')[0]
                self.assertNotIn('h3-giant', part, key)
                self.assertNotIn('case-giant', part, key)
                self.assertNotIn('contact__', part, key)


class UnifiedTopbar(unittest.TestCase):
    """2026-12-14 顶栏统一：首页、案例页、文章页都用 build.topbar() 出同一个顶栏；
    首页不再有 .h3-nav，案例页不再有 .is-pill / case3d.js，滚动不换样子（没有 is-scrolled）。"""

    @staticmethod
    def shape(h):
        """顶栏的结构：标签和 class 的序列（文字、链接地址、aria-current 不算，三类页面这几样本来就不同）。"""
        m = re.search(r'<header class="topbar".*?</header>', h, re.S)
        assert m, '没有顶栏'
        return re.findall(r'<(\w+)[^>]*?(?:class="([^"]*)")?[^>]*>', re.sub(r'\saria-current="[^"]*"', '', m.group(0)))

    def test_same_topbar_on_all_page_types(self):
        home = (DIST / 'index.html').read_text(encoding='utf-8')
        case = (DIST / 'work/playbook/index.html').read_text(encoding='utf-8')
        want = self.shape(case)
        self.assertEqual(self.shape(home), want)
        self.assertEqual(self.shape((DIST / 'en/index.html').read_text(encoding='utf-8')), want)
        for p in PAGES.values():
            self.assertEqual(self.shape(p.read_text(encoding='utf-8')), want, p)
        import build
        art = build.topbar('zh', '/')
        self.assertEqual(self.shape(art), want)   # 文章页（article_page 调的就是这一句）
        self.assertIn("topbar('zh', '/')", Path(build.__file__).read_text(encoding='utf-8'))

    def test_case_pages_light_work(self):
        for p in PAGES.values():
            nav = re.search(r'<nav class="nav".*?</nav>', p.read_text(encoding='utf-8'), re.S).group(0)
            self.assertEqual(re.findall(r'aria-current="(\w+)"', nav), ['page'], p)
            self.assertRegex(nav, r'<a href="/(?:en/)?#work" aria-current="page">')

    def test_home_has_no_h3_nav_and_spies(self):
        for rel in ('index.html', 'en/index.html'):
            h = (DIST / rel).read_text(encoding='utf-8')
            self.assertNotIn('h3-nav', h)
            self.assertEqual(h.count('<header class="topbar"'), 1)
            self.assertIn('data-spy', h)
            self.assertNotIn('aria-current', re.search(r'<nav class="nav".*?</nav>', h, re.S).group(0))   # 首屏不亮，脚本按滚动点亮
        for f in ('home3d.css', 'styles.css', 'site.js'):
            self.assertNotIn('h3-nav', re.sub(r'/\*.*?\*/', '', (DIST / f).read_text(encoding='utf-8'), flags=re.S), f)   # 注释里提到旧名字不算

    def test_no_pill_or_scrolled_state(self):
        self.assertFalse((DIST / 'case3d.js').exists())
        for f in ('styles.css', 'case3d.css', 'home3d.css', 'site.js'):
            t = (DIST / f).read_text(encoding='utf-8')
            for word in ('is-pill', 'is-scrolled', 'nav__lang'):
                self.assertNotIn(word, re.sub(r'/\*.*?\*/', '', t, flags=re.S), (f, word))
        for p in list(PAGES.values()) + [DIST / 'index.html', DIST / 'en/index.html']:
            h = p.read_text(encoding='utf-8')
            self.assertNotIn('is-pill', h, p)
            self.assertNotIn('case3d.js', h, p)

    def test_scroll_margin_fix_kept(self):
        css = (DIST / 'styles.css').read_text(encoding='utf-8')
        self.assertIn('.topbar a,.topbar button{scroll-margin:-96px 0 96px}', css)
        self.assertIn('@media print{', css)
        self.assertRegex(css, r'@media print\{[^}]*\.topbar')


if __name__ == '__main__':
    unittest.main()
