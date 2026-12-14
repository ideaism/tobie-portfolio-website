"""Generate the bilingual static site into dist/.

  python3 tools/prepare_assets.py   # only when source images change
  python3 build.py

Content: cases.py (case text), figures.py (evidence), prototypes.py (demos).
Design system: docs/design-system.md, implemented in dist/styles.css.
"""
from pathlib import Path
from html import escape
import hashlib, json, re

from cases import CASES
from figures import FIGURES, PROV
from prototypes import section_demo
import writing
import pc_story
import story, story_pb

STORY = {('playbook', 'zh'): story_pb}

ROOT = Path(__file__).parent
OUT = ROOT / 'dist'
MANIFEST = json.loads((OUT / 'assets' / 'work' / 'manifest.json').read_text(encoding='utf-8'))
LEGACY = json.loads((ROOT / 'assets.json').read_text(encoding='utf-8'))          # exploration images
LINKEDIN = 'https://www.linkedin.com/in/yucheng-feng-18a9b0375/'
def _site_email():
    """联系区的邮箱（2026-11-28 本人定）：不写在代码里，从环境变量 SITE_EMAIL 读，由本人在每台电脑上自己设一次。
    Windows 上刚用 setx 设好、还没重开的程序看不到新变量，所以再到「用户环境变量」里找一次。
    没设就停下：不能让线上联系区变成空的。"""
    import os
    v = os.environ.get('SITE_EMAIL', '').strip()
    if not v and os.name == 'nt':
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as k:
                v = str(winreg.QueryValueEx(k, 'SITE_EMAIL')[0]).strip()
        except OSError:
            v = ''
    v = v.strip('<>"\' ')   # 照 README 的「<你的邮箱>」连尖括号一起设进去了也认
    if not v:
        raise SystemExit('build.py：没有找到环境变量 SITE_EMAIL（联系区的邮箱）。请本人自己设一次，见 README.md「Build and check」。')
    return v

EMAIL = _site_email()
VERSION = '20261214a'    # 样式表或脚本改了就要换这个号，不然访客的浏览器会继续用旧的缓存
SITE = 'https://www.tobiefeng.com'       # 线上地址，必须带 www；canonical、分享卡片、站点地图都用它

def t(zh, en, lang): return zh if lang == 'zh' else en
def T(pair, lang): return pair[0] if lang == 'zh' else pair[1]
def url(slug, lang): return ('/en' if lang == 'en' else '') + ('/' if not slug else f'/work/{slug}/')

def img(name, alt, cls='', lazy=True):
    w, h = MANIFEST[name]
    attrs = f' class="{cls}"' if cls else ''
    if lazy:
        attrs += ' loading="lazy" decoding="async"'
    return f'<img src="/assets/work/{name}.webp" width="{w}" height="{h}" alt="{escape(alt)}"{attrs}>'

def legacy_img(name, alt, cls=''):
    w, h = LEGACY[name]
    c = f' class="{cls}"' if cls else ''
    return f'<img src="/assets/{name}.webp"{c} width="{w}" height="{h}" alt="{escape(alt)}" loading="lazy" decoding="async">'

# 2026-11-25（作品集理解成本优化方案第 1 批）：首页次按钮照点进去实际能做的事写，不再五个都叫「亲手试原型」
TRY_TEXT = {'qingju': ['交互流程演示', 'Interactive flow'], 'smt': ['查看组件状态表', 'See the component states']}
def try_text(slug):
    return TRY_TEXT.get(slug, ['亲手试原型', 'Try the prototype'])

def frame_label(name, prov_text, prov_cls='', project='explore', extra=''):
    prov = f'<span class="prov {prov_cls}">{prov_text}</span>' if prov_text else ''    # 来源小标签不显示时整个不出（见 prov_shown）
    return (f'<div class="frame-label" style="--project:var(--p-{project})"><span class="frame-label__name"><span>{name}</span></span>'
            f'{extra}{prov}</div>')


# 2026-11-18 卡 20261118-021 本人「同意」（交接单 8b 第 5 条）：图上的来源小标签只留必要的——团队 UI、生成插画两种、
# 按项目记录绘制、提交稿 / 原稿对比 / 回看。下面四类是本人自己的图，图注里已经说了是什么，不显示；figures.py 里的数据照旧留着。
PROV_HIDDEN = {'original', 'wire', 'research', 'photo'}
def prov_shown(key):
    return (['', ''], '') if key in PROV_HIDDEN else PROV[key]


# ------------------------------------------------------------------ shell
def head(title, desc, lang, path, pair=True, theme='#ECF0ED', extra='', body_cls=''):
    other = ('/en' + path) if lang == 'zh' else (path[3:] or '/')
    zh_path, en_path = (path, other) if lang == 'zh' else (other, path)
    # pair=False（2026-12-02）：只有一种语言的页，不写指向另一种语言的 hreflang
    alternates = f'''<link rel="alternate" hreflang="zh-CN" href="{SITE}{zh_path}">
<link rel="alternate" hreflang="en" href="{SITE}{en_path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en_path}">
''' if pair else ''
    return f'''<!doctype html>
<html lang="{'zh-CN' if lang == 'zh' else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<script>(function(){{var m=/^(ai|ux|fin)\\./.exec(location.hostname);if(m)document.documentElement.setAttribute('data-track',m[1])}})()</script>
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="{theme}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tobie · Yucheng Feng">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_GB'}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/share-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{alternates}<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230E2A27'/%3E%3Ccircle cx='32' cy='32' r='12' fill='%23F7775F'/%3E%3C/svg%3E">
<link rel="preload" href="/assets/fonts/AtkinsonHyperlegibleNext-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={VERSION}">
<script src="/site.js?v={VERSION}" defer></script>
<script src="/prototype.js?v={VERSION}" defer></script>
{extra}</head>
<body{f' class="{body_cls}"' if body_cls else ''}>
'''

def topbar(lang, path, current='', home_page=False):
    """全站唯一的顶栏（2026-12-14 统一，预览分支 preview/topbar-unify）：首页、案例页、文章页都调它，样子只有一套（styles.css 第 5 节）。
    一条 69px 的透明条吸在顶上，里面三颗深色胶囊：左品牌、正中导航（四项）、右语言钮；860 以下导航收进「菜单」。
    current='work'：案例页「作品」亮（aria-current="page"）。home_page=True：首页，锚点写成 #work 这种本页锚点、
    「跳到正文」跳到首屏介绍（#intro），导航带 data-spy，site.js 按滚到哪一区点亮哪一项（aria-current="location"）。"""
    other = ('/en' + path) if lang == 'zh' else (path[3:] or '/')
    home = url('', lang)
    base = '' if home_page else home
    # 顺序跟首页上几个区块的先后一致（作品、关于、探索、联系），这样往下滚时亮的那一项是从左到右走的。
    links = [('work', t('作品', 'Work', lang), f'{base}#work'), ('about', t('关于', 'About', lang), f'{base}#about'),
             ('explore', t('探索', 'Explorations', lang), f'{base}#explorations'), ('contact', t('联系', 'Contact', lang), '#contact')]
    nav = ''.join(f'<a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>' for key, label, href in links)
    return f'''<a class="skip" href="{'#intro' if home_page else '#main'}">{t('跳到正文', 'Skip to content', lang)}</a>
<header class="topbar" data-component="Top bar"><div class="topbar__inner">
 <a class="brand" href="{home}" aria-label="Tobie — {t('首页', 'home', lang)}"><span class="brand__dot" aria-hidden="true"></span>Tobie<span class="brand__sub">Yucheng Feng · 冯渝程</span></a>
 <nav class="nav" id="nav" aria-label="{t('主导航', 'Main', lang)}"{' data-spy' if home_page else ''}>{nav}</nav>
 <div class="topbar__end"><a class="topbar__lang" href="{other}" lang="{'en' if lang == 'zh' else 'zh-CN'}" hreflang="{'en' if lang == 'zh' else 'zh-CN'}">{t('EN', '中文', lang)}</a><button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false">{t('菜单', 'Menu', lang)}</button></div>
</div></header>
'''

def footer(lang, top='#main'):
    """top：「回到顶部」指向哪里。首页的 #main 在首屏后面，首页传 '#top'（修改单第 1 轮 F1），其他页面不变。"""
    return f'''<footer class="contact" id="contact" data-component="Contact">
 <div class="wrap">
  <div class="contact__grid">
   <div>
    <span class="label">{t('一起聊聊', 'Let’s talk', lang)}</span>
    <h2>{t('写邮件，<br>或加微信。', 'Email me,<br>or find me on WeChat.', lang)}</h2>
    <a class="contact__mail" href="mailto:{EMAIL}">{EMAIL} <span aria-hidden="true">↗</span></a>
    <div class="contact__links">
     <span class="contact__wechat">{t('微信 beijixinfei', 'WeChat beijixinfei', lang)}</span>
     <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a>
     <a href="/assets/Yucheng-Feng-Portfolio.pdf" target="_blank" rel="noopener">{t('PDF 作品集', 'Portfolio PDF', lang)} ↗</a>
     <a href="{top}">{t('回到顶部', 'Back to top', lang)} ↑</a>
    </div>
   </div>
   <div class="contact__penguins">{img('fridge/penguin-duo', t('Commons Fridge 项目中我设计的两只企鹅角色', 'The two penguin characters I designed for The Commons Fridge', lang))}</div>
  </div>
  <div class="footer-row">
   <span>© 2026 Yucheng Feng (Tobie)</span>
   <span>{t('字体 Atkinson Hyperlegible——为易读性而设计', 'Set in Atkinson Hyperlegible, a typeface designed for legibility', lang)}</span>
   <button type="button" class="structure-toggle" aria-pressed="false" style="color:#9FB7B1"><i aria-hidden="true"></i>{t('显示页面结构', 'Show page structure', lang)}</button>
  </div>
 </div>
</footer>
<dialog class="lightbox" aria-label="{t('放大查看', 'Enlarged image', lang)}"><button type="button" class="lightbox__close">{t('关闭', 'Close', lang)} ×</button><div class="lightbox__inner"><img alt=""><p></p><a target="_blank" rel="noopener">{t('打开原图', 'Open the image file', lang)} ↗</a></div></dialog>
</body>
</html>
'''


# ------------------------------------------------------------------ home
PROJECTS = [
 # 2026-11-17 新增第五个案例（交接单 05-agent-matrix/portfolio/handoff.md 第 0 节；标题是卡 20261115-002 选的 A）
 {'slug': 'agent-matrix', 'project': 'matrix', 'name': 'Agent Matrix', 'year': '2026',
  'type': ['个人项目 · 多 agent 协作', 'Personal project · Multi-agent workflow'],
  # 2026-11-25 重讲（交接单第 13 节，卡 20261125-001）：标题换成新标题的后半句（卡 20261124-012 选 A），摘要直接用新导语
  # 2026-12-10 按三版重排（预览分支 preview/am-regroup）：标题跟着案例头换，仍取后半句；英文没经本人看过
  'title': ['一组 AI 干活，要我定的事写成一张卡。', 'A group of AI agents does the work, and what needs my decision comes to me as a card.'],
  # 2026-12-10（做法单 07 小改 1）：首页只用 deck 的前两句，「它前后改了三版，下面一版讲一个重点。」只在案例页上
  # 2026-12-11 全站复审电脑端第一轮（首页 3）：中文卡补一句结果，数是案例页 brief「结果」里现成的（到 12 月 10 日走过 386 张卡）；英文没动
  'summary': [CASES['agent-matrix']['deck'][0].split('它前后改了三版')[0] + '到 12 月 10 日，这套流程走过 386 张卡。', CASES['agent-matrix']['deck'][1].split(' The setup went through')[0]],
  # 2026-12-11 全站复审电脑端第一轮（首页 2、9，选 A）：卡上的药丸标签换成一行「看点」，接住导语「五个项目，各看一件事」；英文是导语原句拆过来的
  'look': ['磨合人和 AI 之间的认知偏差', 'how I close the gap between how people and AI understand the same work'],
  # 2026-11-25 封面换成四个机器人连到审核中心（卡 20261125-007 选 A），标签跟着换
  # 2026-11-30 封面换成 AM-2b（卡 20261130-007 选 A）：没有生成的插画了，来源标签从 cover-ill 换回 original（不显示）
  'label': ['Agent Matrix · 四个模型交卡，一个人拍板', 'Agent Matrix · four models raise cards, one person decides'], 'prov': 'original'},
 {'slug': 'qingju', 'project': 'qingju', 'name': 'Qingju · 青桔', 'year': '2021',
  'type': ['青桔（滴滴）商业委托 · 训练营结项', 'Commercial brief from Qingju (DiDi) · Programme capstone'],
  'title': ['把成长奖励接到骑行上。', 'Make growth part of the ride.'],
  'summary': ['把“提高活跃度”的业务目标，变成围绕休闲骑行的发现、记录与奖励。我们从研究一路做到高保真方案，获大赛最佳方案奖。', 'An engagement brief turned into discovery, memories and rewards around leisure riding. We carried it from research to a high-fidelity proposal that won the competition’s Best Proposal Award.'],
  'look': ['把“活跃”拆成阶段和指标', 'how I broke “engagement” down into stages and metrics'],
  'label': ['青桔 · 寻宝地图与路线讨论圈，2021', 'Qingju · treasure map and route discussion, 2021'], 'prov': 'cover-ill'},
 {'slug': 'playbook', 'project': 'playbook', 'name': 'PlayBook', 'year': '2023–24',
  'type': ['创业团队 · 创作者平台', 'Startup · creator platform'],
  'title': ['创作者配的规则，粉丝要看得懂。', 'Creator-made rules that fans can follow.'],   # 2026-12-11 卡 20261211-001 第 2 题本人选换
  'summary': ['创作者在 Studio 里配规则，粉丝在 App 里做任务、收集、合成。我做了 Studio 的 UX 和 UI、App 的 UX。演示原型被用在投资人路演里，项目获得投资。', 'Creators set up rules in Studio; fans complete missions, collect and craft in the App. I did Studio’s UX and UI and the App’s UX. The prototypes were used in investor pitches, and the project secured investment.'],
  'look': ['两端产品的取舍', 'the trade-offs between two connected products'],
  'label': ['PlayBook · Studio 活动页 + App 首页与任务页', 'PlayBook · Studio campaign page + App home and missions'], 'prov': 'original'},
 {'slug': 'smt', 'project': 'smt', 'name': 'Industrial Securities · 兴业 SMT', 'year': '2022–23',
  'type': ['在职项目 · 证券桌面软件', 'In-house · securities software'],
  'title': ['按业务拆分交易软件的组件。', 'Let business meaning set component boundaries.'],
  'summary': ['参与兴业证券 SMT 5.0 交易系统改造，已开发上线。我和同事一起拆分业务单元，我负责组件、状态和使用规范，再用它们参与绘制交易、行情等页面。同期做的适老化方案被公司采纳为通用投标提案。', 'Part of the redesign of Industrial Securities’ SMT 5.0 trading system, which was built and launched. With colleagues I broke the product into business units; I was responsible for the components, states and usage rules, then used them to help design trading and market-data screens. My age-friendly proposal from the same period became the company’s standard pitch for bids.'],
  'look': ['上线的证券交易系统', 'a securities trading system that went live'],
  'label': ['兴业 SMT · 项目卡', 'Industrial Securities SMT · project card'], 'prov': 'cover-gen'},
 {'slug': 'commons-fridge', 'project': 'fridge', 'name': 'The Commons Fridge', 'year': '2026',
  'type': ['硕士毕业设计', 'MA final project'],
  'title': ['给合租的共用冰箱设计协调工具。', 'Coordinating a shared-flat fridge.'],
  'summary': ['五次生活习惯访谈之后，我放弃了“所有东西都登记”，只在几个需要协调的时刻帮忙：看见物品，了解归属，再决定能做什么。多租户版已在五人合租里试用，附可运行的原型。', 'After five interviews about household habits, I dropped “log everything” and helped only at the few moments that need coordinating: see the item, understand ownership, then decide what you may do. The multi-tenant version has been trialled in a five-person shared flat, and comes with a working prototype.'],
  'look': ['从访谈一路做到能用的产品', 'a product taken from interviews all the way to use'],
  'label': ['The Commons Fridge · 黏土厨房与 3D 小样', 'The Commons Fridge · clay kitchen and the 3D prototype'], 'prov': 'cover-ill'},   # 2026-11-30 封面换成 CF-1（卡 20261130-007）
]

# 首页「精选作品」和案例页底部「下一个项目」的先后顺序。改顺序只改这一行。
# 2026-11-17 本人定（卡 20261115-049 第 2 版选 C）：PlayBook → 兴业 SMT → 冰箱 → 青桔。
# PlayBook 最前是 11-16 说的，后面三个照 11-15 选的先后。Agent 矩阵 2026-11-17 进来，放第一个（卡 20261115-003 选 A）。
PROJECT_ORDER = ['agent-matrix', 'playbook', 'smt', 'commons-fridge', 'qingju']
PROJECTS.sort(key=lambda p: PROJECT_ORDER.index(p['slug']))

def collage(slug, lang):
    """Compositions made only of original screens and photos."""
    if slug == 'qingju':
        # 2026-11-16（本人定）：封面用团队高保真，不用低保真线框。
        # 2026-11-18（卡 20261118-013 第 3 版选 A = Q1）：生成的公园骑行地图铺底，上面正着立两屏真界面，看得清；
        # 本人另外要求加上单车和藏宝图宝箱（从生成的黏土图里抠出来，tools/cut_gen_clay.py）。
        # 地图、单车、宝箱是 Figma AI 生成的装饰，不是项目成果；两屏界面是团队高保真原图，只缩放、转一点角度。
        # 2026-11-30（卡 20261130-007 选 A = QJ-1）：换成分格拼贴，整张从 Figma 稿导出。左格是同一张生成地图铺底、上面正着立寻宝地图那屏；
        # 右上是路线讨论圈那屏和三只宝箱（宝库原图 qingju/team-vault 里裁的圆）；右下是同一张生成的单车和宝箱。界面只裁切缩放，不改色。
        return flat_cover(f'qingju/cover-grid-{lang}', '#E4F3EA',
                          t('封面拼贴：左边是公园骑行地图插画，上面立着寻宝地图的手机界面；右上是路线讨论圈界面和三只不同等级的宝箱；右下是一辆青绿色单车、一箱金币和一张藏宝图的插画',
                            'Cover collage: on the left, the treasure-map phone screen over an illustrated park cycling map; top right, the route discussion screen with three tiers of treasure chest; bottom right, an illustration of a teal bike, a chest of coins and a treasure map', lang))
    if slug == 'playbook':
        # 2026-11-17（本人定，卡 20261117-020 选 A）：深色舞台，一叠真实界面斜着往后排开，鼠标移上去散开一点。
        # 界面只斜放，不改颜色和内容。Studio 活动页是本人做的，三屏 App 是团队的成品。
        # 2026-11-18 本人要求：手机压在 Studio 页面上面。（先写的在下面：Studio 页面放第一个）
        phone = 'aspect-ratio:390/844;object-fit:cover;object-position:top'
        def piece(name, alt, i, style, cls=''):
            return img(name, alt, ('stage__item ' + cls).strip()).replace('<img', f'<img style="--i:{i};{style}"')
        return ('<div class="collage collage--stage" style="--bg:#15100F;--glow:249,87,87">'
                '<span class="stage__word" aria-hidden="true">PlayBook</span><div class="stage__stack">'
                + piece('playbook/studio-campaign', t('PlayBook Studio 活动页', 'PlayBook Studio campaign page', lang), 0, 'left:4%;top:32%;width:60%')
                + piece('playbook/team-inventory', t('PlayBook App 物品库（成品界面）', 'PlayBook App inventory (finished UI)', lang), 3, f'left:83%;top:15%;width:17.5%;{phone}', 'collage__phone')
                + piece('playbook/team-home', t('PlayBook App 首页（成品界面）', 'PlayBook App home (finished UI)', lang), 2, f'left:69%;top:19%;width:18.5%;{phone}', 'collage__phone')
                + piece('playbook/team-mission', t('PlayBook App 任务页（成品界面）', 'PlayBook App mission page (finished UI)', lang), 1, f'left:54%;top:24%;width:19.5%;{phone}', 'collage__phone')
                + '</div></div>')
    if slug == 'smt':
        # 2026-11-18（卡 20261118-017 本人改选 S1）：设计中心项目卡。浅蓝底、三色小标签、大标题、一句副标题、
        # 左下一行「我做了什么」，右边一个玻璃质感的 3D 图标（Figma AI 生成：交易窗口 + K 线，只当装饰）。不放界面截图，不放关怀版。
        chips = ''.join(f'<span class="cover-chip">{c}</span>' for c in
                        (['2022–23', '桌面端', '组件与规范'] if lang == 'zh' else ['2022–23', 'Desktop', 'Components & specs']))
        long = '' if lang == 'zh' else ' cover-title--long'
        return ('<div class="collage collage--idcard" style="--bg:#EEF5FF">'
                + f'<div class="cover-chips" aria-hidden="true">{chips}</div>'
                + f'<p class="cover-title{long}" aria-hidden="true">{t("兴业 SMT", "Industrial Securities SMT", lang)}</p>'
                + f'<p class="idcard__sub" aria-hidden="true">{t("按业务拆分交易软件的组件", "Let business meaning set component boundaries", lang)}</p>'
                + '<p class="idcard__credit" aria-hidden="true">' + img('tobie/face', t('冯渝程', 'Yucheng Feng', lang), 'idcard__face')
                + t('组件设计、使用规范与维护', 'Component design, specifications & maintenance', lang) + '</p>'
                + img('gen/smt-icon-window', t('插画：玻璃质感的交易窗口 3D 图标，里面是 K 线', 'Illustration: a glassy 3D trading-window icon with a candlestick chart', lang), 'idcard__icon')
                + '</div>')
    if slug == 'commons-fridge':
        # 2026-11-18（卡 20261118-013 第 3 版选 A = F1）：生成的插画铺底（贴满冰箱贴的冰箱门，一只手拿手机碰门上的小贴片），
        # 左边立一屏原型首页；本人另外要求加一只小企鹅（项目里的企鹅原图，当贴纸）。
        # 插画是 Figma AI 生成的装饰，不是项目成果；原型界面和企鹅是原图，只缩放、转一点角度。
        # 2026-11-24：手机里换成 3D 小样首页后，画面角上已经有严肃那只企鹅；原来叠在手机右下的开心企鹅贴纸（fridge/penguin-add）拿掉，一个画面只放一只
        # 2026-11-30（卡 20261130-007 选 A = CF-1）：换成「企鹅开冰箱」，整张从 Figma 稿导出。左边是 Codex 生成的黏土厨房（3D 小样的定妆图 k1-a，
        # 严肃那只企鹅踩着小凳开冰箱）；右边深绿底上立一屏 3D 小样原图（fridge/3d-other-on-my-shelf，小满的果酱在我的层），旁边两件小样里的食物图（鸡蛋、奶酪）。
        # 手机界面角上还有小样自带的小企鹅，本人在卡上选 A 时同意留着。界面只缩放，不改色。两枚标签画在图里，中英各一张。
        return flat_cover(f'fridge/cover-kitchen-{lang}', '#2D4B39',
                          t('封面：左边是黏土风格的厨房插画，一只企鹅踩着小凳打开塞满食物的共享冰箱；右边手机上是 3D 小样的画面，小满的果酱放在我的层，底下的卡片写着放了 4 天',
                            'Cover: on the left, a clay-style kitchen illustration with a penguin on a stool opening a shared fridge full of food; on the right, a phone showing the 3D prototype — Xiaoman’s jam on my shelf, with a card saying it has been there 4 days', lang))
    return ''

def flat_cover(name, bg, alt):
    """整张封面是一张图（2026-11-30，卡 20261130-007）：Figma 稿按 1600×1050 的比例导出，和 .collage 的 16/10.5 一样，铺满不裁。"""
    w, h = MANIFEST[name]
    return (f'<div class="collage" style="--bg:{bg};aspect-ratio:{w}/{h}">'
            + img(name, alt).replace('<img', '<img style="left:0;top:0;width:100%;border-radius:0;box-shadow:none"')
            + '</div>')

def matrix_cover(lang):
    """Agent Matrix 封面（2026-11-30，卡 20261130-007 本人选 A = AM-2b「四路汇成一张卡 · 浅色版」）：整张从 Figma 稿导出。
    左边四个模型的名字各连一条线、线上各有一张在路上的小卡，汇到中间手机里的审核中心示例页（原图 agent-matrix/review-demo-poster-phone，
    只缩放）；手机上「通过」那颗按钮再连到右边本人的头像，下面写「一个人拍板」。没有生成的插画，没有官方模型 logo。
    审核中心只有中文界面，中英文页的手机里都是中文；两枚小标（通过 / 一个人拍板）画在图里，所以中英各一张。
    11-25 那张四个机器人的（cover-robots，卡 20261125-007）换下来了，文件没删。"""
    return flat_cover(f'agent-matrix/cover-flow-{lang}', '#F1F3F8',
                      t('示意图：Claude、Gemini、Codex、DeepSeek 四个模型各交一张卡，汇到中间手机上的审核中心页面；页面上的「通过」连到右边一个人的头像，下面写着“一个人拍板”',
                        'Diagram: four models — Claude, Gemini, Codex and DeepSeek — each send a card to the review center open on a phone in the middle; its Approve button is wired to one person on the right, labelled “One person decides”', lang))

def cover(slug, lang):
    """首页卡片和案例页顶部的封面入口。Agent Matrix 单独写在 matrix_cover()，其余四张走 collage()。"""
    return matrix_cover(lang) if slug == 'agent-matrix' else collage(slug, lang)

def has_try(slug):
    """这个案例有没有可以亲手试的演示（页面里有没有 #try 这个锚点）。没有的案例不出「试原型」的按钮。"""
    return any('id="try"' in section_demo(slug, n + 1, 'zh') for n in range(len(CASES[slug]['sections'])))

# 「我怎么工作」五步：首页 3D 版的五行列表（h3-steps），每行右边一个 3D 小物件（METHOD_PROPS）。
# 原首页自画像上能碰的五个物件和两个 MBTI 小人（PORTRAIT_SPOTS / PORTRAIT_MBTI）2026-12-09 随旧头像交互一起删了，见 docs/design-system.md「首页 3D 首屏」。
METHOD = [
    (['看清情境', 'Read the context'], ['冰箱：五次生活习惯访谈，先看大家已有的做法', 'Fridge: five interviews about household habits, starting from what people already do']),
    (['问清卡在哪', 'Ask why it hurts'], ['PlayBook：需求文档列了九个回来的理由，我先抓排第一的那个', 'PlayBook: the requirements listed nine reasons to come back; I started with the first']),
    (['选定关键决定', 'Pick the decision'], ['青桔：我提出从休闲骑行切入', 'Qingju: I proposed starting from leisure riding']),
    (['把规则画出来', 'Draw the rule'], ['兴业 SMT：信用交易下单板，一个组件 13 个变体', 'SMT: the margin order panel, one component with 13 variants']),
    (['做出原型，再请人检验', 'Prototype, then test'], ['冰箱：放进五人合租试用，告诉室友四五天后就有人开始用', 'Fridge: trialled in a five-person flat; people started using it four or five days after I told them']),
]

# 2026-11-18（卡 20261118-022 第 2 版选 A）：按网址给不同岗位看不同首屏。
# 同一份网站绑 www / ai / ux / fin 四个网址；大标题和按钮都不换，只换标题上面的小字（面向的岗位）
# 和标题下那句话里例子的顺序。'www' 是现在的样子，也是没开脚本、或网址不认识时的样子。
TRACKS = {
    'www': (['产品与体验设计', 'Product & experience design'],
            ['从创作者工具、证券软件，到走廊尽头那台共享冰箱。', 'in creator tools, securities software and the shared fridge down the hall.']),
    'ai': (['AI 产品经理', 'AI product manager'],
           ['从给一组 AI agent 用的审核系统、创作者工具，到证券软件和走廊尽头那台共享冰箱。', 'in a review system for a team of AI agents, creator tools, securities software and the shared fridge down the hall.']),
    'ux': (['交互设计', 'Interaction design'],
           ['从创作者工具、走廊尽头那台共享冰箱，到证券软件。', 'in creator tools, the shared fridge down the hall and securities software.']),
    'fin': (['金融产品设计', 'Financial product design'],
            ['从证券软件、创作者工具，到走廊尽头那台共享冰箱。', 'in securities software, creator tools and the shared fridge down the hall.']),
}

# 卡 20261118-023 本人在聊天里说「按 C 改吧」：作品列表也跟着岗位排。规则：那句话里提到的项目按同样的顺序排在前面，
# 没提到的按 www 的顺序跟在后面。ai 版刚好和 www 一样，所以不写。
TRACK_ORDER = {
    'ux': ['playbook', 'commons-fridge', 'smt', 'agent-matrix', 'qingju'],
    'fin': ['smt', 'playbook', 'commons-fridge', 'agent-matrix', 'qingju'],
}
assert all(sorted(v) == sorted(PROJECT_ORDER) for v in TRACK_ORDER.values())
# 只给首页作品卡 h3 用：没有标点的中文标题在词和词之间放 <wbr>，配合 keep-all 只在这里折行；别处（案例页标题、aria-label、meta）仍用 PROJECTS 里的原字符串
CARD_TITLE_ZH = {
    'smt': '按业务拆分<wbr>交易软件的组件。',
    'commons-fridge': '给合租的共用冰箱<wbr>设计协调工具。',
    'qingju': '把成长奖励<wbr>接到骑行上。',
}
# 紧跟在作品列表后面的一小段脚本：页面一边读一边执行，所以在第一次画出来之前就排好了，读屏和 Tab 顺序也跟着变。
WORK_ORDER_JS = ('<script>(function(){var o=' + json.dumps(TRACK_ORDER, separators=(',', ':')) +
                 "[document.documentElement.getAttribute('data-track')],w=document.currentScript.previousElementSibling;"
                 "if(o&&w)o.forEach(function(s){var e=w.querySelector('[data-slug=\"'+s+'\"]');if(e)w.appendChild(e)})})()</script>")
def track_text(i, lang):
    return ''.join(f'<span class="trk" data-t="{k}">{T(v[i], lang)}</span>' for k, v in TRACKS.items())

# ------------------------------------------------------------------ home（2026-12-08 试做「3D 首屏」版，预览分支 preview/3d-hero）
# 做法单：worktrees/portfolio-3d-hero-brief/做法单.md。样式 dist/home3d.css、脚本 dist/home3d.js，只在首页引入；
# 新样式全部挂在 <body class="home3d"> 下面，别的页面不受影响。页面上的字全部从下面原样搬，只有这几个英文展示大字是新的（GIANT）。
# 首屏那个按正常大小写写、CSS 转大写（读屏不会逐字母念）；它不是标题，h1 是下面原首页那句话（修改单第 1 轮 A6）。
# explore：2026-12-09 口味第 6 件（用户选的），「课程与实验」段头也用巨字；中英文页都用英文导航里的 Explorations。
GIANT = {'hero': 'Hi, I’m Tobie', 'work': 'WORK', 'how': 'HOW I WORK', 'about': 'ABOUT ME', 'explore': 'EXPLORATIONS'}

# 3D 半身像和五个小物件：换图只改这里。图先放进 sources/home3d/，在 tools/prepare_assets.py 的 JOBS 里已登记，
# 跑 `python tools/prepare_assets.py tobie/bust home3d/prop-compass …` 导出后，manifest 里有了就自动用上；没有就先用旧头像顶着、小物件留空位。
HERO_BUST = 'tobie/bust'
# 2026-12-10 卡 20261210-003：半身像换成 2.5D 视差形象。深度图、法线图都导出了，首页就引 dist/avatar3d.js 把它画成会转的；
# 少一张就只放静态图（img 本来就在，脚本开不了 WebGL 时也退回它）。三张图同一个画框，换图要一起换（tools/prepare_assets.py 的 MAPS）。
HERO_MAPS = {'depth': 'tobie/bust-depth', 'normal': 'tobie/bust-normal'}
HERO_25D = HERO_BUST in MANIFEST and all(n in MANIFEST for n in HERO_MAPS.values())
HERO_BUST_FALLBACK = ('tobie/avatar', ['Tobie 的插画自画像：戴眼镜、穿牛仔外套，周围是指南针、问号、灯泡、Figma 与 ChatGPT 图标',
                                       'Tobie’s illustrated self-portrait: glasses and a denim jacket, surrounded by a compass, a question mark, a light bulb and the Figma and ChatGPT logos'])
PROPS = {'compass': 'home3d/prop-compass', 'question': 'home3d/prop-question', 'bulb': 'home3d/prop-bulb',
         'pen': 'home3d/prop-pen', 'sparkle': 'home3d/prop-sparkle'}
METHOD_PROPS = ['compass', 'question', 'bulb', 'pen', 'sparkle']          # 「我怎么工作」五行，顺序同 METHOD
ABOUT_PROPS = [('compass', 'tl'), ('bulb', 'tr'), ('question', 'bl'), ('sparkle', 'br')]   # 「关于」四角

# 图带（做法单 3.2）：五个项目各 4 张，两行各一半，相邻两张不是同一个项目。{lang} 换成当前语言。
# 封面里有 AI 生成插画的（冰箱、青桔两张）不进图带：图带是装饰、不带来源标签，那两张只在下面的作品卡里出现（带「生成插画」标签）。
BAND = [
    ['agent-matrix/cover-flow-{lang}', 'playbook/ui-craft-quick', 'smt/screen-asset-home', 'fridge/3d-home', 'qingju/team-route',
     'agent-matrix/review-demo-poster-phone', 'playbook/studio-campaign', 'smt/daton-holdings-standard', 'fridge/photo-fridge', 'qingju/hifi-phone-map'],
    ['playbook/studio-remix-fan-challenges-1200', 'qingju/team-memory-list', 'smt/screen-quick-order', 'fridge/3d-other-on-my-shelf', 'agent-matrix/review-demo-poster',
     'playbook/ui-market-search', 'qingju/team-treasure-map', 'smt/daton-order-limit', 'fridge/photo-touch', 'agent-matrix/fig-daily-cards-{lang}'],
]


def prop_img(key, cls):
    """3D 小物件：图到位前是一个同尺寸的空位（装饰，读屏跳过）。"""
    name = PROPS[key]
    if name in MANIFEST:
        return img(name, '', f'h3-prop {cls}').replace('<img ', '<img aria-hidden="true" ', 1)
    return f'<span class="h3-prop h3-prop--empty {cls}" aria-hidden="true"></span>'


def hero_bust(lang):
    if HERO_BUST in MANIFEST:
        return img(HERO_BUST, '', 'h3-bust__img', lazy=False).replace('<img ', '<img aria-hidden="true" fetchpriority="high" ', 1)
    name, alt = HERO_BUST_FALLBACK
    return img(name, T(alt, lang), 'h3-bust__img h3-bust__img--placeholder', lazy=False).replace('<img ', '<img fetchpriority="high" ', 1)


def bust_maps():
    """2.5D 形象的两张贴图地址，写在 .h3-bust 上给 avatar3d.js 读；save() 时和图片一样盖上内容号。"""
    if not HERO_25D:
        return ''
    return ''.join(f' data-{k}="/assets/work/{n}.webp"' for k, n in HERO_MAPS.items())


def giant(word, cls='', decorative=True):
    """巨字：英文展示词，普通块（不是标题）。段标题旁边的是装饰，读屏跳过（旁边有真正的 h2）；首屏那个读屏照读。"""
    aria = ' aria-hidden="true"' if decorative else ''
    return f'<p class="h3-giant{" " + cls if cls else ""}"{aria}><span lang="en">{word}</span></p>'


# 修改单第 1 轮 H4：半身像和五件小物件是 AI 生成的，用站里已有的来源标签原文（figures.py 的 cover-gen「生成插画 / AI illustration」）。
def gen_prov(lang, cls):
    return f'<span class="prov {cls}">{T(PROV["cover-gen"][0], lang)}</span>'


def band_img(name):
    """图带用小一档的图（tools/prepare_assets.py --band 导出的 band/…，高 560）；没导出时退回原图。"""
    small = 'band/' + name
    return img(small if small in MANIFEST else name, '').replace('<img ', '<img aria-hidden="true" ', 1)


def home(lang):
    path = url('', lang)
    bust_name = HERO_BUST if HERO_BUST in MANIFEST else HERO_BUST_FALLBACK[0]
    # 首屏半身像预加载（修改单第 1 轮 H8）：地址和 <img> 一样，save() 时一起盖上同一个内容号
    extra = (f'<link rel="preload" as="image" href="/assets/work/{bust_name}.webp" fetchpriority="high">\n'
             f'<link rel="stylesheet" href="/home3d.css?v={VERSION}">\n'
             f'<script src="/home3d.js?v={VERSION}" defer></script>\n'
             + (f'<script src="/avatar3d.js?v={VERSION}" defer></script>\n' if HERO_25D else ''))
    h = head(t('Tobie 冯渝程 — 产品与体验设计', 'Tobie (Yucheng Feng) — Product & experience design', lang),
             t('把复杂的系统，设计得让人看得懂。精选 Agent Matrix、PlayBook、兴业 SMT、The Commons Fridge 与青桔项目，附基于原始界面的可操作原型。',
               'I make complex systems understandable. Selected work — Agent Matrix, PlayBook, Industrial Securities SMT, The Commons Fridge and Qingju — with prototypes you can try, built from the original screens.', lang),
             lang, path, theme='#0C0C0C', extra=extra, body_cls='home3d')
    # ---------- 3.1 首屏
    # 「跳到正文」在首页跳到首屏的介绍文字（修改单第 1 轮 F1），「回到顶部」到 #top
    # 2026-12-14（顶栏统一）：首屏里那行 .h3-nav 换成全站同一个 topbar()；首屏上边多留的位置在 home3d.css「顶栏」一段，首屏其他东西位置不变
    h += topbar(lang, path, home_page=True) + f'''<header class="h3-hero" id="top" data-component="Hero 3D">
 {giant(GIANT['hero'], 'h3-hero__title h3-enter', decorative=False)}
 <div class="h3-hero__stage">
  <div class="h3-bust h3-enter" data-magnet{bust_maps()}><span class="h3-bust__glow" aria-hidden="true"></span><div class="h3-bust__body">{hero_bust(lang)}</div>{gen_prov(lang, 'h3-bust__prov') if HERO_BUST in MANIFEST else ''}</div>
 </div>
 <div class="h3-hero__foot">
  <div class="h3-hero__copy h3-enter" id="intro" tabindex="-1">
   <p class="h3-hero__path"><span class="h3-hero__pathin"><span>{track_text(0, lang)}</span><span>{t('英国南安普顿', 'Southampton, UK', lang)}</span></span></p>
   <h1 class="h3-hero__line">{t('把复杂的系统，<br>设计得让人看得懂。', 'I make complex systems understandable.', lang)}</h1>
   <p class="h3-hero__lead">{t('2021 年起，我把产品背后的结构，和人们在其中做出的决定连接起来——', 'Since 2021 I have connected the structure behind a product to the decisions people make inside it — ', lang)}{track_text(1, lang)}</p>
  </div>
  <div class="h3-hero__ctas h3-enter">
   <a class="h3-btn" href="#work"><span>{t('看作品', 'See the work', lang)} <span aria-hidden="true">↓</span></span></a>
   <a class="h3-ghost" href="/assets/Yucheng-Feng-Portfolio.pdf" target="_blank" rel="noopener">{t('PDF 作品集', 'Portfolio PDF', lang)}</a>
  </div>
 </div>
</header>
<main id="main">
'''

    # ---------- 3.2 图带（装饰）
    rows = ''
    for n, row in enumerate(BAND):
        one = ''.join(band_img(name.format(lang=lang)) for name in row)
        rows += f'<div class="h3-band__row" data-dir="{1 if n == 0 else -1}">{one * 3}</div>'
    h += f'<section class="h3-band" aria-hidden="true" data-band>{rows}</section>\n'

    # ---------- 3.3 作品：叠卡
    h += f'''
<section class="h3-work" id="work"><div class="wrap">
 <div class="h3-head h3-in">{giant(GIANT['work'])}<h2>{t('精选作品', 'Selected work', lang)}</h2><p>{t('五个项目，各看一件事。', 'Five projects, one thing to look for in each.', lang)}</p></div>
 <div class="h3-stack" data-stack>'''
    for p in PROJECTS:
        prov_text, prov_cls = prov_shown(p['prov'])
        # 2026-12-11（首页 2、9）：药丸标签换成一行「看点」
        look = f'<p class="h3-card__look"><span>{t("看点：", "Look for: ", lang)}</span>{T(p["look"], lang)}</p>'
        try_link = f'<a class="h3-card__try" href="{url(p["slug"], lang)}#try">{T(try_text(p["slug"]), lang)}</a>' if has_try(p['slug']) else ''
        h += f'''
  <div class="h3-stack__item" data-slug="{p['slug']}">
   <article class="h3-card h3-in" data-component="Work card">
    <div class="h3-card__main">
     <div class="h3-card__head"><span class="h3-card__num" aria-hidden="true"></span><p class="h3-card__meta"><span class="h3-card__name" style="--project:var(--p-{p['project']})">{p['name']}</span><span>{p['year']} · {T(p['type'], lang)}</span></p></div>
     <h3><a href="{url(p['slug'], lang)}">{CARD_TITLE_ZH.get(p['slug'], T(p['title'], lang)) if lang == 'zh' else T(p['title'], lang)}</a></h3>
     <div class="h3-card__copy"><p>{T(p['summary'], lang)}</p>{look}</div>
     <div class="h3-card__actions"><a class="h3-pill" href="{url(p['slug'], lang)}">{t('阅读案例', 'Read the case', lang)} <span aria-hidden="true">→</span></a>{try_link}</div>
    </div>
    <div class="h3-card__visual work-item__visual frame-block">{frame_label(T(p['label'], lang), T(prov_text, lang), prov_cls, p['project'])}<a href="{url(p['slug'], lang)}" tabindex="-1" aria-label="{t('阅读案例：', 'Read the case: ', lang)}{p['name']}"><div class="frame">{cover(p['slug'], lang)}</div></a></div>
   </article>
  </div>'''
    h += '\n </div>' + WORK_ORDER_JS + '\n</div></section>'

    # ---------- 3.4 我怎么工作
    steps = ''.join(f'''
  <li class="h3-step h3-in" style="--d:{n * .05:.2f}s"><span class="h3-step__num" aria-hidden="true"></span><span class="h3-step__text"><b>{T(a, lang)}</b><small>{T(b, lang)}</small></span>{prop_img(METHOD_PROPS[n], 'h3-step__prop')}</li>'''
                    for n, (a, b) in enumerate(METHOD))
    h += f'''
<section class="h3-how" id="how"><div class="wrap">
 <div class="h3-head h3-head--left h3-in">{giant(GIANT['how'])}<h2>{t('我怎么工作', 'How I work', lang)}</h2></div>
 <ol class="h3-steps" data-component="Method list">{steps}
 </ol>
 {f'<p class="h3-how__prov">{gen_prov(lang, "")}</p>' if all(PROPS[k] in MANIFEST for k in METHOD_PROPS) else ''}
</div></section>'''

    # ---------- 3.5 关于
    corners = ''.join(prop_img(key, f'h3-corner h3-corner--{pos}') for key, pos in ABOUT_PROPS)
    note = t('我喜欢从人的行为出发，把模糊的需求拆开，再把它们变成人能理解、能掌控的系统。', 'I start from how people actually behave, untangle what they need, and give complex systems a shape people can understand and control.', lang)
    h += f'''
<section class="h3-about" id="about">
 <div class="h3-about__hero">
  {corners}
  <div class="h3-about__center">
   <div class="h3-head h3-in">{giant(GIANT['about'])}<h2>{t('好奇，<br>也在意细节。', 'Curious by nature.<br>Careful by design.', lang)}</h2></div>
   <p class="h3-chars" data-chars>{note}</p>
   <a class="h3-btn h3-in" href="#contact"><span>{t('一起聊聊', 'Let’s talk', lang)}</span></a>
  </div>
  {gen_prov(lang, 'h3-about__prov') if all(PROPS[k] in MANIFEST for k, _ in ABOUT_PROPS) else ''}
 </div>
 <div class="wrap h3-about__more">
  <div class="h3-about__text h3-in">
  <p>{t('我是冯渝程，也叫 Tobie。2021 年起做过法律类 App、证券交易软件和创作者平台的交互与产品设计，直接对接过券商客户和创业团队。现在在南安普顿大学读 MA Communication Design，2026 年 12 月毕业。我会用研究、线框、组件规范和可运行的原型，把一个决定讲清楚。', 'I’m Yucheng Feng, also known as Tobie. Since 2021 I have designed interactions and product flows for a legal services app, securities trading software and a creator platform, working directly with brokerage clients and a startup team. I am finishing an MA in Communication Design at the University of Southampton in December 2026. I use research, wireframes, component specs and working prototypes to make a decision clear.', lang)}</p>
  </div>
  <dl class="spec h3-in">
   <div><dt>{t('关注方向', 'Focus', lang)}</dt><dd>{t('需求分析与拆解、用户研究、交互与原型 · 证券交易软件、创作者工具、AI 协作流程', 'Requirements analysis, user research, interaction & prototyping · Securities trading software, creator tools, AI collaboration workflows', lang)}</dd></div>
   <div><dt>{t('经历', 'Experience', lang)}</dt><dd>{t('2023.10 – 2024.05 · PlayBook · 产品设计（远程兼职）<br>2022.02 – 2023.03 · 武汉优品楚鼎科技有限公司 · 交互设计师<br>2021.06 – 2021.09 · 武汉牛晓法科技有限公司 · UX 设计师', 'Oct 2023 – May 2024 · PlayBook · Product Designer (part-time, remote)<br>Feb 2022 – Mar 2023 · Wuhan Youpin Chuding Technology · Interaction Designer<br>Jun – Sep 2021 · Wuhan Niuxiaofa Technology · UX Designer', lang)}</dd></div>
   <div><dt>{t('教育', 'Education', lang)}</dt><dd>{t('南安普顿大学 · MA Communication Design（2025.09 – 2026.12）<br>湖北美术学院 · 产品设计 本科（2017.09 – 2021.06）', 'University of Southampton · MA Communication Design (Sep 2025 – Dec 2026, expected)<br>Hubei Institute of Fine Arts · BA Product Design (Sep 2017 – Jun 2021)', lang)}</dd></div>
   <div><dt>{t('工具', 'Toolkit', lang)}</dt><dd>Figma · ProtoPie · HTML/CSS/JS {t('原型', 'prototypes', lang)} · {t('AI 辅助原型与视觉探索', 'AI-assisted prototyping and visual exploration', lang)}</dd></div>
   <div><dt>{t('语言', 'Languages', lang)}</dt><dd>{t('中文（母语）· 英文（工作语言）', 'Chinese (native) · English (working)', lang)}</dd></div>
   <div><dt>{t('所在地', 'Based in', lang)}</dt><dd>{t('英国南安普顿', 'Southampton, UK', lang)}</dd></div>
   <div><dt>{t('工作许可', 'Right to work', lang)}</dt><dd>{t('英国 Graduate 签证，可直接入职，不需要担保', 'UK Graduate visa; can start directly, no sponsorship needed', lang)}</dd></div>
   <div><dt>{t('到岗', 'Availability', lang)}</dt><dd>{t('2026 年 12 月 31 日起', 'From 31 December 2026', lang)}</dd></div>
  </dl>
 </div>
</section>'''

    # ---------- 3.6 课程与实验
    explorations = [
        ('cctv', ['批判性设计', 'Critical design'], ['让看不见的监控被看见', 'Making the invisible visible'],
         ['用伦敦与温彻斯特的交互地图，探索“被看见”与“看回去”的权力关系。', 'An interactive map of London and Winchester exploring the power of being watched — and of looking back.'], 'https://project2-yuchengfeng.vercel.app/', ['可访问网页', 'Live site']),
        ('quantified-card', ['数据可视化', 'Data visualisation'], ['情绪，也有自己的地理', 'The geography of a feeling'],
         ['把个人状态、城市与时间连起来，用 28 种状态的虚拟形象重新阅读一年的情绪记录。', 'Linking personal states, cities and time, with a 28-state avatar as a way to reread a year of mood records.'], 'https://macd-yuchengfeng-kmiz.vercel.app/', ['可访问网页', 'Live site']),
        ('wuhan', ['城市研究', 'Urban research'], ['重新阅读江汉路', 'Reading Jianghan Road'],
         ['从建筑、城市记忆与人的行为出发，绘制一条街道在不同时代留下的痕迹。', 'A counter-map of one Wuhan street: its architecture, its memory and the everyday behaviour it holds.'], '/assets/Jianghan-Road-Study.pdf', ['PDF', 'PDF']),
    ]
    h += f'''
<section class="h3-explore" id="explorations"><div class="wrap">
 <div class="h3-explore__head h3-head h3-head--left h3-in">{giant(GIANT['explore'])}<h2>{t('课程与实验', 'Explorations', lang)}</h2><p>{t('硕士课程里的交互与数据实验。三个都和“地图”有关——我习惯把系统画成可以走进去的地方。', 'Interaction and data experiments from my MA. All three are maps — I tend to draw a system as a place you can walk into.', lang)}</p></div>
 <div class="explore-grid">'''
    for image, label, title, desc, link, kind in explorations:
        h += f'''
  <article class="explore h3-in"><a href="{link}" target="_blank" rel="noopener" class="frame-block">{frame_label(T(label, lang), T(kind, lang), '', 'explore')}<div class="frame">{legacy_img(image, T(title, lang))}</div></a>
   <h3>{T(title, lang)}</h3><p>{T(desc, lang)}</p><a class="link-arrow" href="{link}" target="_blank" rel="noopener">{t('打开', 'Open', lang)} <span aria-hidden="true">↗</span></a></article>'''
    h += '\n </div>\n</div></section>\n</main>\n'
    return h + footer(lang, top='#top')


# ------------------------------------------------------------------ case
CASE_HERO = {
    'agent-matrix': ('original', ['Agent Matrix · 四个模型交卡，一个人拍板', 'Agent Matrix · four models raise cards, one person decides']),   # 2026-11-30 和 PROJECTS 一起换（卡 20261130-007）
    'qingju': ('cover-ill', ['青桔 · 寻宝地图与路线讨论圈 · 2021', 'Qingju · treasure map and route discussion · 2021']),
    'playbook': ('original', ['PlayBook · Studio 活动页 + App 首页与任务页', 'PlayBook · Studio campaign page + App home and missions']),
    'smt': ('cover-gen', ['兴业 SMT · 项目卡', 'Industrial Securities SMT · project card']),
    'commons-fridge': ('cover-ill', ['The Commons Fridge · 黏土厨房与 3D 小样', 'The Commons Fridge · clay kitchen and the 3D prototype']),
}

# 案例页页头顶上那行渐变巨字（2026-12-08，做法单-子页面第 3 条）：项目的英文短名，纯装饰（aria-hidden），兴业 SMT 的大通 tab 不另加。
# 这是案例页唯一新增的可见文字。
CASE_GIANT = {'agent-matrix': 'AGENT MATRIX', 'playbook': 'PLAYBOOK', 'smt': 'SMT', 'commons-fridge': 'COMMONS FRIDGE', 'qingju': 'QINGJU'}

BRIEF_LABELS = [['问题', 'Problem'], ['我的关键决定', 'Key decisions'], ['结果', 'Outcome']]   # 案例开头三行摘要（2026-11-16）
# 决策块（2026-11-16）：section 上的可选键 'decision'，四行，每行 [zh, en]；沿用开头摘要的细线表格样式，放在正文之后、图之前
DECISION_LABELS = [['问题', 'Problem'], ['考虑过的方案', 'Alternative considered'], ['为什么没选', 'Why not'], ['结果', 'Outcome']]

# 2026-12-10 第二轮（Agent Matrix 项目汇报厚度，预览分支 preview/am-regroup，做法单 side-session-notes/.../10-第二轮做法单.md 第 3 节）：
# 每版正文下面：版本概览（四格，沿用 .case-spec）。决策记录、迭代日志第二轮是折叠，第三轮换成下面的 decisions_html。
# 没有这几个键的章节一个字都不变
# 第三轮文字（14-第三轮做法单-文字.md 第 2 节）：四格改成产品评审的四问
OVERVIEW_LABELS = [['谁在用、什么场景', 'Who uses it, and where'], ['要解决的问题', 'The problem to solve'], ['我的判断', 'My call'], ['怎么算做成', 'What counts as done']]

# 2026-12-10 第三轮（预览分支 preview/am-regroup，做法单 side-session-notes/.../13-第三轮做法单-交互.md）：
# 决策记录不再是一条一个折叠，换成一个「左边选、右边看」的部件（decisions_html），迭代日志并进它的最后一项「其他改动 · N 条」。
# 页面上先是平铺的（每个决定带日期和短标题，一个接一个，迭代日志表排最后）：没开脚本、打印都是这样；
# site.js [data-decisions] 加上 .is-tabs 才变成左栏选、右栏看（窄屏是吸顶的横滑选择条）。只有一个决定的那一节（04）不出左栏。
# 字段名、标签都在这里，cases.py 里只写内容。每个决定：date、short、tag、call、signal、quote（一句或几句本人原话）、evidence_note + evidence（「查到的」，最多四个小数字）、
# options（每项 key、text、then 一句后果、rec、picked）、options_note、stats、result、table、open、next（「引出」：带出了后面哪一步）、roles
DECISION_FIELDS = {'signal': ['信号', 'Signal'], 'evidence': ['查到的', 'What the data showed'], 'options': ['选项', 'Options'], 'result': ['结果', 'Outcome'],
                   'open': ['遗留', 'Still open'], 'next': ['引出', 'Led to']}
RECORD_TAGS = {'reject': ['我打回', 'Rejected'], 'nonrec': ['我选了非推荐项', 'Chose non‑recommended'], 'chose': ['我在选项里定', 'Chose among options'],
               'approved': ['照建议通过', 'Approved as proposed'], 'need': ['我提的需求', 'My request']}

def overview_html(rows, lang):
    """版本概览：四格一行（≤860 两格、≤520 一格，跟案例头事实卡同一套 .case-spec）"""
    return ('<dl class="case-spec case-overview" data-component="Version overview">'
            + ''.join(f'<div><dt>{T(k, lang)}</dt><dd>{T(v, lang)}</dd></div>' for k, v in zip(OVERVIEW_LABELS, rows)) + '</dl>')

def mini_table(tb, lang, cls=''):
    """细线小表（决策记录里的线上统计、迭代日志、04 的两张表）：tb = {'cols': [[zh, en]…], 'rows': [[[zh, en]…]…], 'note': [zh, en]}。
    ≤520 宽每行竖排，每格前面带列名（styles.css .case-table）"""
    head = ''.join(f'<th scope="col">{T(c, lang)}</th>' for c in tb['cols'])
    cell = lambda c, v: f'<td data-k="{escape(T(c, lang))}"{"" if T(v, lang) else " class=\"is-empty\""}>{T(v, lang)}</td>'   # 空格（日志的「结果」记录里没有）窄屏不出列名
    body = ''.join('<tr>' + ''.join(cell(c, v) for c, v in zip(tb['cols'], r)) + '</tr>' for r in tb['rows'])
    note = f'<p class="case-table__note">{T(tb["note"], lang)}</p>' if tb.get('note') else ''
    return f'<div class="case-table{" " + cls if cls else ""}"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>{note}'

def decision_panel(d, lang, pid):
    """右栏的一个决定：标签 + 结论一句（最大），下面 信号（本人原话单独一行引语）/ 选项（一排小卡：Claude 推荐描边、我选的实底加勾）/
    结果（最多两个大数字 + 一两句）/ 遗留（浅一档），末尾分工小字。没有的块不出"""
    L = lambda k: T(DECISION_FIELDS[k], lang)
    row = lambda k, body, cls='': f'<div class="decision__row{" decision__row--" + cls if cls else ""}"><dt>{L(k)}</dt><dd>{body}</dd></div>'
    rows = ''
    sig = f'<p>{T(d["signal"], lang)}</p>' if d.get('signal') else ''
    qs = d.get('quote') or []
    for q in (qs if qs and isinstance(qs[0], list) else [qs] if qs else []):
        sig += f'<blockquote class="decision__quote"><p>{T(q, lang)}</p></blockquote>'
    if sig:
        rows += row('signal', sig, 'signal')
    # 第四段（2026-12-10）：宽屏（≥1100）照「一页纸」排：信号 | 查到的（没有就放结果的大数字）/ 选项通栏 / 结果两列 | 遗留、引出 / 统计表通栏。
    # 窄屏照旧一列，styles.css 用 order 排回 信号 → 查到的 → 选项 → 结果 → 遗留 → 引出
    stats = ('<dl class="decision__stats">' + ''.join(f'<div><dt>{T(s["label"], lang)}</dt><dd>{T(s["num"], lang)}</dd></div>' for s in d['stats'][:2]) + '</dl>') if d.get('stats') else ''
    side = ''
    if d.get('evidence'):
        ev = f'<p class="decision__note">{T(d["evidence_note"], lang)}</p>' if d.get('evidence_note') else ''
        ev += ('<dl class="decision__evidence">' + ''.join(f'<div><dd>{T(e["num"], lang)}</dd><dt>{T(e["label"], lang)}</dt></div>' for e in d['evidence'][:4]) + '</dl>')
        if d.get('evidence_after'):   # 查到的数下面那句结论跟着数走，不放进选项
            ev += f'<p class="decision__after">{T(d["evidence_after"], lang)}</p>'
        rows += row('evidence', ev, 'evidence'); side = 'evidence'
    elif stats:
        rows += row('result', stats, 'stats'); side = 'stats'
    opts = ''
    if d.get('options_note'):   # 第三轮：说明在前（多以「：」引出下面的选项）
        opts += f'<p class="decision__note">{T(d["options_note"], lang)}</p>'
    if d.get('options'):
        def opt(o):
            key = f'<b class="decision__key">{o["key"]}</b>' if o.get('key') else ''
            rec = o.get('rec')
            rec = f'<span class="decision__rec">{T(rec, lang) if isinstance(rec, list) else t("Claude 推荐", "Claude recommended", lang)}</span>' if rec else ''
            mine = f'<span class="decision__mine"><span class="decision__tick" aria-hidden="true"></span>{t("我选的", "My pick", lang)}</span>' if o.get('picked') else ''
            then = f'<span class="decision__then">{T(o["then"], lang)}</span>' if o.get('then') else ''
            badges = f'<span class="decision__badges">{rec}{mine}</span>' if rec or mine else ''
            return (f'<li class="decision__opt{" is-picked" if o.get("picked") else ""}">{key}'
                    f'<span class="decision__optbody"><span class="decision__opttext">{T(o["text"], lang)}</span>{then}</span>{badges}</li>')
        n = len(d['options'])
        opts += f'<ul class="decision__opts decision__opts--{min(n, 3)}">' + ''.join(opt(o) for o in d['options']) + '</ul>'
    if opts:
        rows += row('options', opts, 'options')
    res = stats if side != 'stats' else ''
    if d.get('result'):
        res += f'<p>{T(d["result"], lang)}</p>'
    if res:
        rows += row('result', res, 'result' + (' is-cont' if side == 'stats' else ''))
    if d.get('open'):
        rows += row('open', f'<p>{T(d["open"], lang)}</p>', 'open')
    if d.get('next'):
        rows += row('next', f'<p>{T(d["next"], lang)}</p>', 'next')
    if d.get('table'):
        tb = f'<p class="decision__tabletitle">{T(d["table"]["title"], lang)}</p>' if d['table'].get('title') else ''
        tb += mini_table(d['table'], lang, 'case-table--stats')
        rows += f'<div class="decision__row decision__row--table"><dt aria-hidden="true"></dt><dd>{tb}</dd></div>'
    flags = ' '.join(['has-side' if side else 'no-side', 'has-open' if d.get('open') else '', 'has-next' if d.get('next') else ''])
    roles = f'<p class="decision__roles">{T(d["roles"], lang)}</p>' if d.get('roles') else ''
    tag = f'<span class="chip decision__tag">{T(RECORD_TAGS[d["tag"]], lang)}</span>' if d.get('tag') else ''
    return (f'<article class="decision__panel" id="{pid}" data-panel>'
            f'<p class="decision__flat"><span class="decision__date">{T(d["date"], lang)}</span>{T(d["short"], lang)}</p>'
            f'<div class="decision__head">{tag}<h4 class="decision__call">{T(d["call"], lang)}</h4></div>'
            f'<dl class="decision__rows {flags.strip()}">{rows}</dl>{roles}</article>')

def decisions_html(s, lang, uid):
    """一版的决策记录部件。uid 用来拼面板和左栏按钮的 id（同一页中英各一份，不会撞）"""
    ds = s.get('decisions', [])
    cl = s.get('changelog')
    items = [(T(d['date'], lang), T(d['short'], lang), decision_panel(d, lang, f'{uid}-p{j}')) for j, d in enumerate(ds)]
    if cl:
        n = len(cl['rows'])
        body = mini_table({'cols': [['日期', 'Date'], ['改了什么', 'What changed'], ['起因', 'Why'], ['结果', 'Result']], 'rows': cl['rows'], 'note': cl.get('note')}, lang, 'case-table--log')
        name = t(f'其他改动 · {n} 条', f'Other changes · {n}', lang)
        items.append(('', name, f'<article class="decision__panel decision__panel--log" id="{uid}-p{len(ds)}" data-panel>'
                                f'<p class="decision__flat">{name}</p><div class="decision__head"><h4 class="decision__call">{t("这一版还改了什么", "What else changed in this version", lang)}</h4></div>'
                                f'<div class="decision__scroll">{body}</div></article>'))
    if not items:
        return ''
    title = f'<h3 class="case-then decision-title">{t("决策记录", "Decision log", lang)}</h3>'
    if len(items) == 1:
        return title + f'<div class="decision decision--single">{items[0][2]}</div>'
    tabs = ''.join(f'<button type="button" class="decision__tab{" decision__tab--log" if cl and j == len(items) - 1 else ""}" id="{uid}-t{j}" role="tab" aria-controls="{uid}-p{j}" aria-selected="false" tabindex="-1">'
                   + (f'<span class="decision__date">{date}</span>' if date else '') + f'<span class="decision__short">{short}</span></button>'
                   for j, (date, short, _) in enumerate(items))
    pager = (f'<div class="decision__pager"><button type="button" class="decision__step" data-step="-1"><span aria-hidden="true">‹ </span>{t("上一个", "Previous", lang)}</button>'
             f'<span class="decision__count" aria-hidden="true"></span>'
             f'<button type="button" class="decision__step" data-step="1">{t("下一个", "Next", lang)}<span aria-hidden="true"> ›</span></button></div>')
    return (title + f'<div class="decision" data-decisions data-default="{s.get("decisions_open", 0)}" data-component="Decision log">'
            f'<div class="decision__side"><div class="decision__rail" role="tablist" aria-orientation="vertical" aria-label="{t("决策记录", "Decision log", lang)}">{tabs}</div>'
            f'<p class="decision__who">{t("方案多数由 Claude 起草；我提需求、打回、在选项里选。", "Claude drafts most of the plans; I set the brief, send work back and choose among the options.", lang)}</p></div>'
            f'<div class="decision__panels">' + ''.join(p for _, _, p in items) + f'{pager}</div></div>')

def records_html(s, lang, uid='dl'):
    """一节的决策记录部件 + 04 的表（'decisions'、'changelog'、'tables'、'coda'），接在正文和图后面、注释前面"""
    h = decisions_html(s, lang, uid)
    for tb in s.get('tables', []):
        h += f'<h3 class="case-then">{T(tb["title"], lang)}</h3>' + mini_table(tb, lang)
    if s.get('coda'):
        h += f'<div class="prose"><p>{T(s["coda"], lang)}</p></div>'
    return h

CASE_TITLES = {   # conclusion headlines, aligned with the PDF deck
    'agent-matrix': ['一组 AI 干活，要我定的事写成一张卡。', 'A group of AI agents does the work, and what needs my decision comes to me as a card.'],   # 2026-12-10 按三版重排（预览分支），和 PROJECTS 一起换；之前是卡 20261124-012 选 A 的标题；PDF 里还没有这个案例
    'qingju': ['把成长奖励接到骑行上。', 'Connect cycling rewards to the reasons people ride.'],
    'playbook': ['创作者配的规则，粉丝要看得懂。', 'Creator-made rules that fans can follow.'],   # 2026-12-11 卡 20261211-001；PDF 第 7 页还没跟（PDF 那件 s13 一起改）
    'smt': ['按业务拆分交易软件的组件。', 'Make a securities interface reusable.'],
    'commons-fridge': ['给合租的共用冰箱设计协调工具。', 'Coordinating a shared-flat fridge.'],
}

def pin_layer(pins):
    """2026-11-26（理解成本优化第 2 批第 6 条）：图上的编号小圆点。pins 是 [(编号, x%, y%)]，坐标按套着它的那个框算。
    只是标记，读屏跳过（说明在下面的 pin_notes 里）。"""
    return ('<span class="pin-layer" aria-hidden="true">'
            + ''.join(f'<span class="pin" data-pin="{n}" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in pins) + '</span>')

def pin_notes(notes, lang):
    """每个编号一行说明；鼠标移上或键盘聚焦一行，图上同号的圆点放大（site.js），系统开了「减少动效」就只变色不放大（styles.css）。"""
    return ('<ol class="pin-notes">'
            + ''.join(f'<li data-pin="{n}" tabindex="0"><span class="pin">{n}</span><span>{T(s, lang)}</span></li>' for n, s in enumerate(notes, 1)) + '</ol>')

def fold(summary, body, cls=''):
    """2026-11-26：正文里的一行折叠（「看全部 5 版」「看当年的录屏」），样子和行为沿用「更多系统模块」那几行：
    点开后标题行吸在顶栏下面，从下面收起时页面回到这一行（site.js 的 .case-module 处理）。里面的图和视频点开前不加载。"""
    return (f'<details class="case-module case-module--fold{" " + cls if cls else ""}"><summary><span class="case-module__name">{summary}</span>'
            f'<span class="case-module__mark" aria-hidden="true"></span></summary><div class="case-module__body">{body}</div></details>')

def fold_row(it, body, lang, cls=''):
    """2026-11-28（Agent Matrix 做法单 03节拆短）：带横向小图的一行折叠（组件表「Thumb row」）。收着时左边一张横向小图（装饰，读屏跳过），
    中间三样（'name' 短名、'quote' 加粗一句、'sub' 下面一句；'quote' 可以没有），右边一句提示（'hint'，点开后换成「收起」）加圆圈加号。
    点开后小图收掉，这一行吸在顶栏下面，点它收起回到这一行（和「更多系统模块」同一套 .case-module 样式和 site.js）。里面的图点开前不加载。"""
    th = it.get('thumb')
    if isinstance(th, (list, tuple)):
        th = th[1] if lang == 'en' else th[0]
    thumb = ('<span class="case-module__thumb">' + img(th, '').replace('<img ', '<img aria-hidden="true" ', 1) + '</span>') if th else ''
    quote = f'<strong class="case-module__quote">{T(it["quote"], lang)}</strong>' if it.get('quote') else ''
    sub = f'<span class="case-module__title">{T(it["sub"], lang)}</span>' if it.get('sub') else ''
    name_cls = ' case-module__name--small' if quote else ''
    return (f'<details class="case-module case-module--thumb case-module--wide{" " + cls if cls else ""}" data-component="Thumb row"><summary>{thumb}'
            f'<span class="case-module__text"><span class="case-module__name{name_cls}">{T(it["name"], lang)}</span>{quote}{sub}</span>'
            f'<span class="case-module__hint"><span class="case-module__closed">{T(it["hint"], lang)}</span><span class="case-module__open">{t("收起", "Close", lang)}</span>'
            f'<span class="case-module__mark" aria-hidden="true"></span></span></summary><div class="case-module__body">{body}</div></details>')

def more_html(m, lang):
    """图下面挂的那一行折叠（'more'）：旧写法 {'summary', 'fig'} 出一行只有名字的折叠；带 'name' 的出带横向小图的一行（fold_row）"""
    if not m:
        return ''
    if m.get('name'):
        return fold_row(m, figure_html(m['fig'], lang), lang, 'case-module--fold')
    return fold(T(m['summary'], lang), figure_html(m['fig'], lang))

def figure_html(f, lang):
    if f['kind'] == 'tabs':
        # 'tabs'（2026-11-27，PlayBook Remix，卡 20261127-003 方案 A）：几张图一次只看一张，上面一排页签切换。
        # 页签的样子和行为照 Studio 三段演示（styles.css .clips__tabs、prototype.js liveset()）；藏着的图点开前不加载。
        # 'items'：[(页签名 [zh, en], 一张图的配置)]，图的配置和别的图一样（各自带图名、图注）
        tabs = ''.join(f'<button type="button" data-live-tab="{n}" aria-pressed="{str(n == 0).lower()}">{T(lbl, lang)}</button>' for n, (lbl, _) in enumerate(f['items']))
        panels = ''.join(f'<div data-live-panel="{n}"{" hidden" if n else ""}>{figure_html(sub, lang)}</div>' for n, (_, sub) in enumerate(f['items']))
        # 'head'（2026-11-27 第 2 版，卡 20261127-004）：页签上面一行小标题，说这一组是什么（样子照 Studio 演示的 .liveset__head）
        head = f'<span class="label">{T(f["head"], lang)}</span>' if f.get('head') else ''
        row = f'<div class="clips__tabs" role="group" aria-label="{escape(T(f["label"], lang))}">{tabs}</div>'
        top = f'<div class="liveset__head">{head}{row}</div>' if head else row
        return f'<div class="liveset figtabs" data-liveset data-component="Image tabs">{top}{panels}</div>'
    if f['kind'] == 'fold':
        # 'fold'（2026-11-30，整站减负第 3 批）：一行折叠，点开是一张或几张图。{'summary': [zh, en], 'figs': [图配置…]}
        return fold(T(f['summary'], lang), ''.join(figure_html(sub, lang) for sub in f['figs']))
    prov_text, prov_cls = prov_shown(f['prov'])
    # 图名留空（['', '']）、来源标签也不显示时，整行 frame-label 不出（2026-11-23：交接单只给了图注的图）
    has_label = T(f.get('label', ['', '']), lang) or T(prov_text, lang)
    # 'scroll' 的图（2026-11-27 第 2 版，卡 20261127-004：「可上下滑动」压住了表单和正文）：提示挪到图名那一行右边，不盖界面
    # 2026-12-10（设计审查库试审「滚动卡住」）：手机上窗口里不滑、点开看整张，提示换成另一句（styles.css 按屏宽二选一）
    hint = (f'<span class="shot-scroll__hint" aria-hidden="true"><span class="shot-scroll__swipe">{t("可上下滑动", "Scroll to see more", lang)}</span>'
            f'<span class="shot-scroll__tap">{t("点开看整张", "Tap to see it all", lang)}</span></span>') if f.get('scroll') else ''
    # 2026-11-27 第 2 版：PlayBook 的提示挪到图名那一行，不压界面；Agent Matrix 归另一条线，先不跟着改
    # 2026-11-29（PM 面试官清单 P1-5）：Agent Matrix 的示例审核卡也跟着挪上去，全站带 'scroll' 的图都不再压界面
    hint_up = hint
    label = frame_label(T(f['label'], lang), T(prov_text, lang), prov_cls, f['project'], hint_up) if has_label else ''
    cap_text = T(f.get('caption', ['', '']), lang)
    cap = f'<figcaption class="frame-caption">{cap_text}</figcaption>' if cap_text else ''    # 图注留空（['', '']）就不出这一行：两条手机条共用后一条的图注时用
    kind = f['kind']
    # 'full'（2026-11-26，PlayBook Remix）：页面上显示的是缩小的那张（'src'），点放大时换成这张大图（site.js 读 data-full）
    full = f' data-full="/assets/work/{f["full"]}.webp"' if f.get('full') else ''
    if kind == 'image':
        # 'flat'：图本身就是页面底色时用，去掉图框的描边和投影，图直接落在页面上（配合 'bg' 把白底也换掉）。没有这个键的图框一个字都不变
        css = ([f'background:{f["bg"]}'] if f.get('bg') else []) + (['box-shadow:none'] if f.get('flat') else [])
        style = f' style="{";".join(css)}"' if css else ''
        pad = ' style="padding:24px"' if f.get('pad') else ''
        width = ' style="max-width:560px"' if f.get('narrow') else ''
        src = f['src_en'] if lang == 'en' and f.get('src_en') else f['src']    # 图里有文字、中英文各导一张时，英文页取 src_en
        if f.get('anat'):
            # 'anat'（2026-11-30，Agent Matrix 02 节，卡 20261130-004 选 A）：解剖图。图在左（占 55%），图上钉编号，右边一栏每个编号一行短注；
            # 窄屏短注排到图下面（styles.css .anat）。编号和短注沿用 pin_layer / pin_notes，指着一行短注，图上同号的圆点放大（site.js）。
            a = f['anat']
            name = escape(T(f['label'], lang))
            return (f'<figure class="figure frame-block" data-pins>{label}<div class="anat"><div class="frame"{style}>'
                    f'<button type="button" class="enlarge" data-enlarge{full} aria-label="{t("放大：", "Enlarge: ", lang)}{name}">{img(src, T(f["label"], lang))}{pin_layer(a["pins"])}</button></div>'
                    f'{pin_notes(a["notes"], lang)}</div>{cap}</figure>')
        if f.get('scroll'):
            # 'scroll'（2026-11-17，PlayBook 09 节）：比 16:9 高的整页稿放进一个 16:9 的窗口，图按窗口宽度整张显示，
            # 超出的部分在窗口里上下滑动看（滚动只靠 CSS；site.js 只管滑到底以后把提示藏起来）。
            # 窗口可以 Tab 聚焦、方向键滚动；放大按钮挪到窗口右下角，点开仍是整张图。没有这个键的图一个字都不变
            # 'fixed'（2026-11-17 第 3 版，卡 20261117-017 本人：「侧边栏都是固定的，不要让侧边栏也一起滑动」）：
            # 原图里固定不动的界面（顶部条、左侧菜单、右侧栏），按原图像素写 {'of': 原图宽, 'top': 顶部条高, 'left': 左侧栏宽, 'right': 右侧栏宽}。
            # 做法：同一张图再叠一层不滑的，用 clip-path 只露出这几块；滑的那张在它下面，最顶上时两层像素重合，看不出拼缝。
            # 图不新增文件，数字只在 figures.py 里，样式只读这里算出的几个百分比。
            fixed, extra, vars_ = f.get('fixed'), '', []
            if fixed:
                iw, ih = MANIFEST[src]
                of = fixed['of']
                pw = lambda k: fixed.get(k, 0) / of * 100                    # 占图宽的百分比
                ph = lambda k: fixed.get(k, 0) / of * iw / ih * 100          # 占图高的百分比（clip-path 的上下按图高算）
                l, r, tp = f'{pw("left"):.4f}%', f'{100 - pw("right"):.4f}%', f'{ph("top"):.4f}%'
                clip = f'polygon(0 0,100% 0,100% 100%,{r} 100%,{r} {tp},{l} {tp},{l} 100%,0 100%)'
                vars_ = [f'--fix-l:{pw("left"):.4f}%', f'--fix-r:{pw("right"):.4f}%']
                over = lambda cls, st: img(src, '', cls).replace('<img ', '<img aria-hidden="true" ', 1).replace(f'class="{cls}"', f'class="{cls}" style="{st}"', 1)
                # 2026-11-25（卡 20261126-005 本人打回：「滑动时顶部要贴在顶部」「右边上方留在上面」，界面不一定只是左右两栏）：
                # 'sticky'：原界面里贴着顶栏跟着走的一栏（比如审核中心看卡页右边那栏），按原图像素写 {'x': [左, 右], 'y': [上, 下], 'at': 贴住时离窗口顶多远}。
                #   再叠一层同一张图，只露出这一栏（往上多露 at − top 那一条空白，盖住滑过去的那一份）；site.js 把窗口滑了多少写进 --st，
                #   这一层先跟着往上走，走到 at 就停住（CSS 里 translateY(max(-滑动距离, 停住的位置))）。
                # 'bottom'：贴在底边不动的一条（比如审核中心的决定栏），从原图最底下量的高度；'fade'：这一条最上面渐隐的那一段（决定栏上沿是渐变的）。
                sticky = ''
                for s in fixed.get('sticky', []):
                    (x0, x1), (y0, y1), at = s['x'], s['y'], s['at']
                    hp = lambda v: v / of * iw / ih * 100
                    ins = f'inset({hp(y0 - max(at - fixed.get("top", 0), 0)):.4f}% {100 - x1 / of * 100:.4f}% {100 - hp(y1):.4f}% {x0 / of * 100:.4f}%)'
                    sticky += over('shot-scroll__fixed shot-scroll__sticky', f'clip-path:{ins};--dy:{hp(at - y0):.4f}%')
                extra = sticky + (over('shot-scroll__fixed', f'clip-path:{clip}') if any(fixed.get(k) for k in ('top', 'left', 'right')) else '')
                if fixed.get('bottom'):
                    b, fd = ph('bottom'), ph('fade')
                    mask = f'linear-gradient(to bottom,transparent {100 - b:.4f}%,#000 {100 - b + fd:.4f}%)'
                    extra += over('shot-scroll__fixed shot-scroll__fixed--b', f'-webkit-mask-image:{mask};mask-image:{mask}')
                    vars_.append(f'--fix-b:{fixed["bottom"] / of * 16 / 9 * 100:.4f}%')   # 占窗口高的百分比（窗口是 16:9）
            if vars_:
                css = css + vars_
                style = f' style="{";".join(css)}"'
            name = escape(T(f['label'], lang))
            return (f'<figure class="figure frame-block"{width}>{label}<div class="frame shot-scroll{" shot-scroll--fixed" if fixed else ""}" data-scroll-shot{style}>'
                    f'<div class="shot-scroll__view" tabindex="0" role="region" aria-label="{name}{t("（可上下滑动）", " (scroll to see more)", lang)}">{img(src, T(f["label"], lang))}</div>{extra}'
                    f'{"" if hint_up and label else hint}</div>'    # 没挪到图名行的，提示照旧在窗口左下角
                    # 放大按钮（2026-12-05，卡 20261204-006）：从窗口里挪到窗口后面，图注前面。窗口裁掉超出的部分（overflow:hidden），
                    # 按钮留在里面圆钮就出不去。按钮本身 0 高、和窗口一样宽：不开 zoom-below 时圆钮照旧落在窗口右下角，
                    # 开了（styles.css .zoom-below .shot-scroll__zoom）落在图注那一行右边，不压图。site.js 从 figure 里找图
                    f'<button type="button" class="enlarge shot-scroll__zoom" data-enlarge{full} aria-label="{t("放大：", "Enlarge: ", lang)}{name}"></button>{cap}</figure>')
        # 'pins' / 'notes'（2026-11-30，整站减负第 3 批）：单图也能钉编号，编号说明在图下面、图注上面；没有这两个键的图一个字都不变。
        pins = pin_layer(f['pins']) if f.get('pins') else ''
        notes = pin_notes(f['notes'], lang) if f.get('notes') else ''
        return (f'<figure class="figure frame-block{" pins-dense" if len(f.get("pins") or []) > 5 else ""}"{" data-pins" if notes else ""}{width}>{label}<div class="frame"{style}><button type="button" class="enlarge" data-enlarge{full} aria-label="{t("放大：", "Enlarge: ", lang)}{escape(T(f["label"], lang) or cap_text)}"><div{pad}>'
                f'{img(src, T(f["label"], lang) or cap_text)}</div>{pins}</button></div>{notes}{cap}</figure>' + more_html(f.get('more'), lang))   # 没有图名的图，用图注当 alt；'more'（2026-11-28）：单图下面也能挂一行折叠
    if kind == 'emotion':
        # 'emotion'（2026-12-01，冰箱 01 节，卡 20261201-013 选 C）：六个阶段一张情绪图，B、D 亮，A、C 退后；短句在图上，窄屏换成编号、排到图下面。
        # 线按原数过每个节点（单调三次插值，不会冲过头）；svg 拉伸铺满，点和字是网页元素，字号不跟着缩（styles.css .emo）。
        X = lambda j: (j + .5) / 6 * 100
        Y = lambda v: 10 + (2 - v) * 20
        def path(vs):
            dl = [vs[j + 1] - vs[j] for j in range(5)]
            m = [dl[0]] + [0 if dl[j - 1] * dl[j] <= 0 else 2 * dl[j - 1] * dl[j] / (dl[j - 1] + dl[j]) for j in range(1, 5)] + [dl[4]]
            dx = 100 / 18
            return f'M{X(0):.2f},{Y(vs[0]):.2f}' + ''.join(f'C{X(j) + dx:.2f},{Y(vs[j] + m[j] / 3):.2f} {X(j + 1) - dx:.2f},{Y(vs[j + 1] - m[j + 1] / 3):.2f} {X(j + 1):.2f},{Y(vs[j + 1]):.2f}' for j in range(5))
        ln = ''.join(f'<path class="emo__l emo__l--{k}" d="{path(vs)}"/>' for k, vs in f['lines'])
        dots = ''.join(f'<i class="emo__dot emo__dot--{k}" style="left:{X(j):.2f}%;top:{Y(v)}%"></i>' for k, vs in f['lines'] for j, v in enumerate(vs))
        heads = ''.join(f'<span{" class=is-low" if j == 4 else ""}>S{j}</span>' for j in range(1, 7))
        ends = ''.join(f'<span class="emo__end emo__end--{k}" style="top:{Y(vs[-1])}%">' + (img(f'fridge/persona-{k}', T(f['names'][k], lang)) if k in 'bd' else '') + f'<b>{k.upper()}</b><em>{T(f["names"][k], lang)}</em></span>' for k, vs in f['lines'])
        ticks = ''.join(f'<span class="emo__tick" style="top:{Y(v)}%">{n}</span>' for v, n in ((2, '+2'), (0, '0'), (-2, '-2')))
        notes = ''.join(f'<li class="emo__note emo__note--{k}"><b>{T(h1, lang)}</b>{"<span>" + T(tx, lang) + "</span>" if T(tx, lang) else ""}</li>' for k, h1, tx in f['notes'])
        pins_ = ''.join(f'<i class="emo__pin emo__pin--{k}" aria-hidden="true">{n}</i>' for n, (k, _, _) in enumerate(f['notes'], 1))
        alt = t('六个阶段的情绪分：', 'Emotional score by stage: ', lang) + t('；', '; ', lang).join(f'{k.upper()} ' + ' '.join(f'{v:+d}' if v else '0' for v in vs) for k, vs in sorted(f['lines']))
        return (f'<figure class="figure frame-block" data-component="Emotion curves">{label}<div class="frame"><div class="emo"><div class="emo__head" aria-hidden="true">{heads}</div>'
                f'<div class="emo__plot"><span class="emo__zero"></span><svg viewBox="0 0 100 100" preserveAspectRatio="none" role="img" aria-label="{escape(alt)}">{ln}</svg>{dots}{ticks}{ends}{pins_}</div>'
                f'<ol class="emo__notes">{notes}</ol></div></div>{cap}</figure>') + more_html(f.get('more'), lang)
    if kind == 'cards':
        # 'cards'（2026-12-01，冰箱 01 / 03 / 05 节，卡 20261201-008 批注）：几件并列的事各一张站内白卡：图（可以没有）、一句标题、一句说明。
        # 'n' 桌面几列；窄屏有图两列、没图一列（styles.css .figcards）。'stand'：图底贴一条细线（半身人像站在线上，看不出截断）。图不放大。
        cells = ''.join(f'<li class="figcard">{img(i["src"], T(i["title"], lang)) if i.get("src") else ""}<div class="figcard__text"><strong>{T(i["title"], lang)}</strong><p>{T(i["text"], lang)}</p></div></li>' for i in f['items'])
        cls = ('' if any(i.get('src') for i in f['items']) else ' figcards--text') + (' figcards--stand' if f.get('stand') else '')
        return f'<figure class="figure frame-block" data-component="Figure cards">{label}<ul class="figcards{cls}" style="--n:{f["n"]}">{cells}</ul>{cap}</figure>' + more_html(f.get('more'), lang)
    if kind == 'phones':
        # 一条手机条里有三种格子，都不放大（显示宽度不超过原图宽度，.claude/agents/walkthrough.md R1、R3）：
        #   'items'    整屏截图：套 390:844 竖屏框，长图只露一屏高，点开看全图。
        #   'partials' 弹窗、卡片这类局部图：不套竖屏框、不裁切，按原比例完整显示，在格子里上下居中；不带放大按钮
        #              （放大图标会盖住弹窗里的按钮）；带它的手机条在窄屏上改成上下排（styles.css）。
        #   'whole'    和手机一样宽、但高度不是一屏的图（比一屏长很多的整页稿、比一屏短的半屏）：不套竖屏框，
        #              按原比例整张显示，顶对齐，带放大按钮。
        # 'partials' 和 'whole' 的条目可以带第三项：它在这一排里的位置（从 0 数）；不写就排在最后。
        # 'stack'：窄屏一列上下排（横图带编号，两列会挤得编号叠在一起）。
        # 'round'：{图名: 原图里的圆角半径（像素）}，只给 partials：截下来的卡片四角是背景，按圆角切掉，投影跟着圆角走。
        # 'cap'：{图名: 显示宽度上限（CSS 像素）}，2 倍图用它把上限定在 1 倍宽度；不写就是导出图的宽度。
        # 'pins' / 'notes'（2026-11-26）：见 figures.py ('playbook', '4b') 上面的说明；没有这两个键的手机条一个字都不变
        cap_w = lambda src: f.get('cap', {}).get(src, MANIFEST[src][0])
        pins = f.get('pins', {})
        pl = lambda src: pin_layer(pins[src]) if src in pins else ''
        zoom = lambda lbl: f'<button type="button" class="enlarge" data-enlarge aria-label="{t("放大：", "Enlarge: ", lang)}{escape(T(lbl, lang))}">'
        def rimg(src, lbl):
            r, (w, h) = f.get('round', {}).get(src), MANIFEST[src]
            html = img(src, T(lbl, lang))
            return html.replace('<img ', f'<img style="border-radius:{r / w * 100:.2f}%/{r / h * 100:.2f}%" ', 1) if r else html
        part = lambda src, lbl: f'<span class="pin-box">{img(src, T(lbl, lang))}{pl(src)}</span>' if src in pins else rimg(src, lbl)
        cells = [f'<figure>{zoom(lbl)}{img(src, T(lbl, lang), "screen")}{pl(src)}</button><figcaption>{T(lbl, lang)}</figcaption></figure>' for src, lbl in f['items']]
        extra = [(pos[0] if pos else len(f['items']) + 99, f'<figure class="partial" style="max-width:{cap_w(src)}px">{part(src, lbl)}<figcaption>{T(lbl, lang)}</figcaption></figure>') for src, lbl, *pos in f.get('partials', [])]
        extra += [(pos[0] if pos else len(f['items']) + 99, f'<figure class="whole" style="max-width:{cap_w(src)}px">{zoom(lbl)}{img(src, T(lbl, lang))}{pl(src)}</button><figcaption>{T(lbl, lang)}</figcaption></figure>') for src, lbl, *pos in f.get('whole', [])]
        for pos, cell in sorted(extra, key=lambda e: e[0]):
            cells.insert(pos, cell)
        items = ''.join(cells)
        notes = pin_notes(f['notes'], lang) if f.get('notes') else ''
        return f'<figure class="figure frame-block"{" data-pins" if notes else ""}>{label}<div class="frame frame--canvas"><div class="phone-strip{" phone-strip--stack" if f.get("stack") else ""}" style="--n:{f["n"]}">{items}</div></div>{notes}{cap}</figure>' + more_html(f.get('more'), lang)   # 'more'（2026-11-30，第 3 批）：手机条下面也能挂一行折叠
    if kind == 'duo':
        # 'duo'（2026-11-26，PlayBook 04「两大三小」）：两张大图并排、同高、各自整张显示，带放大按钮。
        # 行高取两张原图里矮的那张的原高（不放大任何一张），各张按宽高比分宽（flex-grow = 该高度下的宽）；整行最宽不超过这个宽度。
        # 窄屏（≤640px）一行一张。'more'：下面一行折叠，里面是完整的那条图（点开前不加载）。
        # 2026-11-28（Agent Matrix 03 节）：items 每项可带第三个元素 src_en（英文页用）；'pins' {图名: [(编号, x%, y%)]} / 'notes'：图上编号和下面的说明，同手机条
        items = [(it[2] if lang == 'en' and len(it) > 2 and it[2] else it[0], it[1]) for it in f['items']]
        h = min(MANIFEST[src][1] for src, _ in items)
        ws = [MANIFEST[src][0] * h / MANIFEST[src][1] for src, _ in items]
        pins = f.get('pins', {})
        cells = ''.join(f'<figure style="flex:{w:.1f} 1 0"><button type="button" class="enlarge" data-enlarge aria-label="{t("放大：", "Enlarge: ", lang)}{escape(T(lbl, lang))}">{img(src, T(lbl, lang))}{pin_layer(pins[src]) if src in pins else ""}</button><figcaption>{T(lbl, lang)}</figcaption></figure>'
                        for (src, lbl), w in zip(items, ws))
        more = more_html(f.get('more'), lang)
        notes = pin_notes(f['notes'], lang) if f.get('notes') else ''
        # 'max'（2026-11-27 第 2 版，卡 20261127-004）：整行（含内边距）最宽多少 px，比原高那一行窄时整行等比缩；没有这个键的 duo 一个字都不变
        mw = f'calc({sum(ws):.0f}px + {len(ws) - 1} * var(--s-5) + 2 * var(--s-6))'
        mw = f'min({mw}, {f["max"]}px)' if f.get('max') else mw
        return (f'<figure class="figure frame-block"{" data-pins" if notes else ""}>{label}<div class="frame frame--canvas"><div class="duo" style="max-width:{mw}">{cells}</div></div>{notes}{cap}</figure>{more}')
    if kind == 'compare':
        # 'compare'（2026-11-28，Agent Matrix 03 节，组件表「Before/after」）：两张同尺寸的图叠在一个框里，框的比例锁成原图比例；
        # 「改之后」那张从左边裁掉 --pos，中间一条竖线和圆形拖柄。左上「改之前」、右上「改之后」两个按钮把线推到头。
        # 拖柄的键盘和读屏靠叠在上面的一个看不见的 range（site.js [data-compare]）；手机上竖着滑照常滚页面（touch-action: pan-y）。不带放大按钮
        pick = lambda pair: pair[1] if lang == 'en' and pair[1] else pair[0]
        b, af = pick(f['before']), pick(f['after'])
        w, hh = MANIFEST[b]
        tb, ta = (T(x, lang) for x in f['tags'])
        pos = f.get('start', 46)
        return (f'<figure class="figure frame-block">{label}<div class="frame frame--canvas"><div class="compare" data-compare data-component="Before/after" style="--pos:{pos}%;aspect-ratio:{w}/{hh}">'
                f'{img(b, tb, "compare__img")}<span class="compare__after">{img(af, ta, "compare__img")}</span>'
                f'<input class="compare__range" type="range" min="0" max="100" step="1" value="{pos}" aria-valuetext="{pos}%" aria-label="{t("拖动比较改之前和改之后", "Drag to compare before and after", lang)}">'
                f'<span class="compare__line" aria-hidden="true"><span class="compare__knob"></span></span>'
                f'<button type="button" class="compare__tag compare__tag--before" data-to="100">{tb}</button><button type="button" class="compare__tag compare__tag--after" data-to="0">{ta}</button>'
                f'</div></div>{cap}</figure>')
    if kind == 'pair':
        (wsrc, wl), (psrc, pl) = f['wide'], f['phone']
        return (f'<figure class="figure frame-block">{label}<div class="frame frame--canvas"><div class="phone-strip phone-strip--pair" style="grid-template-columns:3fr 1fr;align-items:center">'
                f'<figure><button type="button" class="enlarge" data-enlarge aria-label="{escape(T(wl, lang))}">{img(wsrc, T(wl, lang))}</button><figcaption>{T(wl, lang)}</figcaption></figure>'
                f'<figure><button type="button" class="enlarge" data-enlarge aria-label="{escape(T(pl, lang))}">{img(psrc, T(pl, lang), "screen")}</button><figcaption>{T(pl, lang)}</figcaption></figure></div></div>{cap}</figure>')
    if kind == 'stack':
        # 'stack'（2026-11-23，Agent Matrix 07 节）：几张很扁的横条图（13:1）上下排，每张下面一行小字说是哪张；并排的话字会缩到看不清
        # 放大按钮挪到图下面那行的右边（styles.css .stack .enlarge::after），不盖住扁图上的按钮和字；小字留空时那一行照样留着放按钮；没有小字的图用图注当 alt
        # 每张图的显示宽度不超过导出图的宽度（不放大，和手机条的 partials / whole 一样）：2026-11-24 起 02 节的看板截图只有 667 宽，不加这条会被拉到整栏宽、发虚
        # 2026-11-25（Agent Matrix 03 节）：items 每项可带第三个元素 src_en，英文页用它；没有就沿用中文图。max-width 取实际选中那张的宽度
        # 2026-11-27 第 2 版（PlayBook 04 转折，卡 20261127-004）：items 里可以有一项 {'row': [(图, 小字), …], 'w': 每张最宽 px}，几张窄图并排成一行、居中
        pick = lambda it: it[2] if lang == 'en' and len(it) > 2 and it[2] else it[0]
        # 2026-11-29（卡 20261129-005，Gemini 初审）：并排那行的图要等高。宽高比不一样（PlayBook 04 两屏 780×2712 / 780×2666）时，
        # 各张按宽高比分宽（flex-grow 正比于 宽/高），最宽不超过 'w' 和原图宽，行高就一样了；宽高比相同的行不受影响
        # 2026-11-29（PM 面试官清单 P2-8）：'alts' = {图: (替代文字 [中, 英], 短名 [中, 英])}。有它的图，alt 用各自那条，放大按钮念短名；没有的照旧用小字或图注
        alts = f.get('alts', {})
        alt_of = lambda src, lbl: T(alts[src][0], lang) if src in alts else (T(lbl, lang) or cap_text)
        name_of = lambda src, lbl: T(alts[src][1], lang) if src in alts else (T(lbl, lang) or cap_text)
        cell = lambda src, lbl, w, grow='': (f'<figure style="max-width:{w}px{grow}"><button type="button" class="enlarge" data-enlarge aria-label="{t("放大：", "Enlarge: ", lang)}{escape(name_of(src, lbl))}">{img(src, alt_of(src, lbl))}</button>'
                                    f'<figcaption>{T(lbl, lang)}</figcaption></figure>')
        aspect = lambda src: MANIFEST[src][0] / MANIFEST[src][1]
        def row_html(it):
            top = max(aspect(src) for src, _ in it['row'])
            h = min(min(it['w'], MANIFEST[src][0]) / aspect(src) for src, _ in it['row'])   # 这一行能做到的最大共同高度
            return ''.join(cell(src, lbl, round(h * aspect(src), 1), f';flex:{aspect(src) / top:.4f} 1 0') for src, lbl in it['row'])
        # 2026-12-10 第二轮（Agent Matrix 01 飞书两张）：row 带 'wrap': True 的，≤640 宽改回上下排（styles.css .stack__row--wrap）
        rows = ''.join(f'<div class="stack__row{" stack__row--wrap" if it.get("wrap") else ""}">{row_html(it)}</div>' if isinstance(it, dict)
                       else cell(pick(it), it[1], MANIFEST[pick(it)][0]) for it in f['items'])
        # 'cap_hidden'（2026-11-28，Agent Matrix 01 节）：图注已经写在外面那一行折叠里，下面不再出一遍；图注照样当 alt
        return f'<figure class="figure frame-block">{label}<div class="frame frame--canvas"><div class="stack">{rows}</div></div>{"" if f.get("cap_hidden") else cap}</figure>'
    if kind == 'anims':
        # 'anims'（2026-11-23，冰箱 07 节）：小样录屏（动态 WebP），不放大，不带放大按钮；每张自己的图注写在下面。
        # 'rows' 每行几张：同一行等高、顶对齐——行高取这一行里最矮那张的原高，各张按宽高比分宽（flex-grow = 该高度下的宽），
        # 整行最宽不超过这个宽度，所以不会放大；放不下就整行等比缩，不换行。手机上三张那行排成 2+1（styles.css .anims__row--3）
        def anim_row(row):
            h = min(MANIFEST[src][1] for src, _ in row)
            ws = [MANIFEST[src][0] * h / MANIFEST[src][1] for src, _ in row]
            cells = ''.join(f'<figure style="flex:{w:.1f} 1 0">{img(src, T(lbl, lang))}<figcaption>{T(lbl, lang)}</figcaption></figure>'
                            for (src, lbl), w in zip(row, ws))
            return f'<div class="anims__row anims__row--{len(row)}" style="max-width:calc({sum(ws):.0f}px + {len(row) - 1} * var(--s-5))">{cells}</div>'
        rows = ''.join(anim_row(row) for row in f['rows'])
        return f'<figure class="figure frame-block">{label}<div class="frame frame--canvas"><div class="anims">{rows}</div></div>{cap}</figure>'
    if kind == 'penguins':
        items = ''.join(f'<figure>{img(src, T(lbl, lang)).replace("<img", "<img style=\"box-shadow:none;border-radius:0;max-width:150px;margin:auto\"")}<figcaption style="text-align:center">{T(lbl, lang)}</figcaption></figure>' for src, lbl in f['items'])
        return f'<figure class="figure frame-block">{label}<div class="frame" style="background:#F6F1E6"><div class="phone-strip" style="--n:4">{items}</div></div>{cap}</figure>'
    return ''

def _section_inner(s, key, n, lang):
    """一节的正文、表、决策块、注释、步骤卡、图和原型；n 是这一节在 c['sections'] 里的位置（从 1 起），也是 figures.py 和 section_demo 的键。"""
    i = 0 if lang == 'zh' else 1
    h = ''
    paras = [f'<p>{para[i]}</p>' for para in s['text']]
    box = 'outcome' if s.get('outcome') else 'prose'
    figs = FIGURES.get((key, n), [])
    # 'folds'（2026-11-28，Agent Matrix 03、04 节）：几行带横向小图的折叠（fold_row），每行点开是 figures.py (key, 'fig') 的图，
    # 可带 'body' 一段字接在图后面。'at': 'rows' 紧跟细线表，'end' 跟在注释后面。没有这个键的章节一个字都不变
    fl = s.get('folds')
    folds = ('<div class="case-folds">' + ''.join(fold_row(it, ''.join(figure_html(f, lang) for f in FIGURES.get((key, it['fig']), []))
                                                     + (f'<div class="prose"><p>{it["body"][i]}</p></div>' if it.get('body') else ''), lang)
                                            for it in fl['items']) + '</div>') if fl else ''
    slots = 'demo_after' in s or any('after' in f for f in figs)
    if slots:
        # 按段落挂图（2026-12-10，Agent Matrix 按三版重排）：图带 'after': k、小原型用这一节的 'demo_after': k，接在正文第 k 段后面；
        # 'feature' 那一行和标了 'at_feature' 的图也接在它的第 after 段后面。同一处先图后小原型。注释放在这一节最后。没有这两个键的章节一个字都不变
        ft = s.get('feature')
        run = []
        for k, para in enumerate(paras, 1):
            run.append(para)
            here = ''
            if k == 1 and s.get('overview'):
                here += overview_html(s['overview'], lang)
            if ft and ft['after'] == k:
                r = ft['row']
                here += f'<div class="ba-lead"><p class="label">{r[0][i]}</p><p class="ba-lead__quote"><strong>{r[1][i]}</strong></p><p>{r[2][i]}</p></div>'
                here += ''.join(figure_html(f, lang) for f in figs if f.get('at_feature'))
            here += ''.join(figure_html(f, lang) for f in figs if f.get('after') == k)
            if s.get('demo_after') == k:
                here += section_demo(key, n, lang)
            if here:
                h += f'<div class="{box}">{"".join(run)}</div>{here}'
                run = []
        if run:
            h += f'<div class="{box}">{"".join(run)}</div>'
        h += records_html(s, lang, f'dec{n}')
        if 'insight' in s:
            h += f'<div class="note" data-component="Tobie’s note"><span class="note__face" aria-hidden="true"></span><div><div class="note__who">{t("Tobie 的注释", "Tobie’s note", lang)}</div><p class="note__text">{s["insight"][i]}</p></div></div>'
        return h
    if 'feature' in s:
        # 'feature'（2026-11-28，Agent Matrix 03 节）：正文第 after 段后面一小段（小标签、加粗的原话、改了什么）和标了 'at_feature' 的图，再接后面的正文
        k = s['feature']['after']
        r = s['feature']['row']
        lead = f'<div class="ba-lead"><p class="label">{r[0][i]}</p><p class="ba-lead__quote"><strong>{r[1][i]}</strong></p><p>{r[2][i]}</p></div>'
        h += (f'<div class="{box}">{"".join(paras[:k])}</div>{lead}' + ''.join(figure_html(f, lang) for f in figs if f.get('at_feature'))
              + f'<div class="{box}">{"".join(paras[k:])}</div>')
        figs = [f for f in figs if not f.get('at_feature')]
    elif 'rows' in s:
        # 'rows'（2026-11-17，Agent Matrix 06 节）：一张几行的细线表，插在正文第 after 段后面，沿用开头摘要和决策块的样式。
        # 每行 [左边小标签, 加粗的一句, 下面一句]，都是 [zh, en]。没有这个键的章节一个字都不变
        k = s['rows']['after']
        table = ('<dl class="case-brief case-decision" data-component="Rows">'
                 + ''.join(f'<div><dt>{r[0][i]}</dt><dd><strong>{r[1][i]}</strong><br>{r[2][i]}</dd></div>' for r in s['rows']['items']) + '</dl>')
        h += f'<div class="{box}">{"".join(paras[:k])}</div>{table}{folds if fl and fl["at"] == "rows" else ""}<div class="{box}">{"".join(paras[k:])}</div>'
    else:
        h += f'<div class="{box}">{"".join(paras)}</div>'
    decision = lambda rows: '<dl class="case-brief case-decision" data-component="Decision">' + ''.join(f'<div><dt>{T(k, lang)}</dt><dd>{v[i]}</dd></div>' for k, v in zip(DECISION_LABELS, rows)) + '</dl>'
    if 'decision' in s:
        if 'decision_title' in s:   # 'decision_title'（2026-12-11，PlayBook 03）：第一个决策块上面的小标题，和 'then' 的小标题同一个样式
            h += f'<h3 class="case-then">{s["decision_title"][i]}</h3>'
        h += decision(s['decision'])
    if 'insight' in s:
        h += f'<div class="note" data-component="Tobie’s note"><span class="note__face" aria-hidden="true"></span><div><div class="note__who">{t("Tobie 的注释", "Tobie’s note", lang)}</div><p class="note__text">{s["insight"][i]}</p></div></div>'
    if fl and fl['at'] == 'end':
        h += folds
    if 'steps' in s:
        h += '<div class="steps">' + ''.join(f'<div class="step"><span class="label label--teal">{st[0][i]}</span><h3>{st[1][i]}</h3><p>{st[2][i]}</p></div>' for st in s['steps']) + '</div>'
    h += ''.join(figure_html(f, lang) for f in figs if f.get('before_demo'))   # 'before_demo'（2026-11-23）：紧跟正文的图，放在原型前面
    h += section_demo(key, n, lang)
    h += ''.join(figure_html(f, lang) for f in figs if not f.get('before_demo'))
    # 'then'（2026-11-26，PlayBook 04）：同一节里接着的一段：小标题 + 决策块 + 图（figures.py 的键 (key, 'fig')）。没有这个键的章节一个字都不变
    for sub in s.get('then', []):
        h += f'<h3 class="case-then">{sub["title"][i]}</h3>'
        if 'decision' in sub:
            h += decision(sub['decision'])
        h += ''.join(figure_html(f, lang) for f in FIGURES.get((key, sub['fig']), []))
    if 'external' in s:
        h += f'<p style="margin-top:24px"><a class="link" href="{s["external"][0]}" target="_blank" rel="noopener">{s["external"][1][i]}</a></p>'
    return h

def eras_html(e, anchor, lang):
    """三版一览（2026-12-10，Agent Matrix 按三版重排，做法单 07 第三节 A）：一个小标题，三段时间线，每段整块是链到 #section-1..3 的真链接
    （平滑滚动靠 html{scroll-behavior:smooth}，减少动效时全站已改成直接跳；没有 JS 也照样能点）。每段四行：版名、时间、当时卡在哪、这一版的重点。
    宽屏三段横排，一条线穿过三个圆点；窄屏竖排，线在左边（styles.css .eras）。"""
    i = 0 if lang == 'zh' else 1
    items = ''.join(
        f'<li class="eras__item"><a class="eras__link" href="#{anchor}-{n}"><span class="eras__dot" aria-hidden="true"></span>'
        f'<span class="eras__name">{name[i]}</span><span class="eras__time">{when[i]}</span>'
        f'<span class="eras__k">{e["k_stuck"][i]}</span><span class="eras__stuck">{stuck[i]}</span>'
        f'<span class="eras__k">{e["k_focus"][i]}</span><strong class="eras__focus">{focus[i]}</strong></a></li>'
        for n, (name, when, stuck, focus) in enumerate(e['items'], 1))
    return (f'<section class="eras" aria-labelledby="eras-{lang}" data-component="Three versions"><h2 class="eras__title" id="eras-{lang}">{e["title"][i]}</h2>'
            f'<ol class="eras__list">{items}</ol></section>')

def case_layout(c, key, lang, anchor='section'):
    """目录 + 正文。c 是一份案例内容（CASES[slug]，或它 'tabs' 里的一个 tab）；
    key 是 figures.py 和 section_demo 的键名（案例 slug 或 tab id）；anchor 是各节锚点的前缀（section-1、daton-section-1）。
    'more'（2026-11-25，PlayBook，作品集理解成本优化方案第 1 批）：带这个键的几节连在一起，收进一节「更多系统模块」，
    每节一行折叠（<details>），不编号、不进目录（目录只有一条「更多系统模块」）。编号只数主线的节；没有 'more' 的案例编号、锚点和以前一样。"""
    i = 0 if lang == 'zh' else 1
    secs = c['sections']
    more_name = t('更多系统模块', 'More modules', lang)
    h = f'''
<div class="case-layout">
 <nav class="toc" aria-label="{t('本页目录', 'On this page', lang)}"><span class="toc__title label">{t('目录', 'Contents', lang)}</span>'''
    # 2026-12-10（Agent Matrix 按三版重排，预览分支）：原来正文最上面的「一张卡走一圈」(#how) 挪进 04 节正文后面（prototypes.py section_demo），
    # 目录里那一行「+ 怎么搭的」跟着去掉。原来的位置换成「三版一览」（c['eras']，下面 eras_html），它本身就是三个锚点，不进目录
    num = 0
    for n, s in enumerate(secs):
        if s.get('more'):
            if n == 0 or not secs[n - 1].get('more'):
                h += f'<a href="#{anchor}-more"><span>+</span>{T(c["more_toc"], lang) if c.get("more_toc") else more_name}</a>'
            continue
        num += 1
        label = re.sub(r'^\d+\s*/\s*', '', s['label'][i])
        h += f'<a href="#{anchor}-{num}"><span>{num:02d}</span>{label}</a>'
    h += '</nav>\n <article class="case-body">'
    if c.get('eras'):
        h += '\n' + eras_html(c['eras'], anchor, lang)
    num = 0; k = 0
    for n, s in enumerate(secs):
        if s.get('more'):
            if n == 0 or not secs[n - 1].get('more'):
                # 'more_title'（2026-12-11，PlayBook）：折叠区的大标题换成一句结论，原来的「更多系统模块」退成上面一行小标签；目录里照旧
                mt = c.get('more_title')
                head = f'<p class="label label--teal">+ · {more_name}</p><h2>{mt[i]}</h2>' if mt else f'<h2>{more_name}</h2>'
                h += f'\n<section class="case-section case-more" id="{anchor}-more" data-component="More modules">{head}<div class="case-more__list">'
            k += 1
            # 'thumb'（2026-11-26，第 2 批第 3 条）：收着时这一行左边的关键屏缩略图（装饰，alt 留空：右边就是名字和那句话）
            thumb = ('<span class="case-module__thumb">' + img(s["thumb"], "").replace('<img ', '<img aria-hidden="true" ', 1) + '</span>') if s.get('thumb') else ''   # decorative: the row's name says what it is
            h += (f'\n<details class="case-module{" case-module--thumb" if thumb else ""}" id="{anchor}-more-{k}"><summary>{thumb}<span class="case-module__name">{s["label"][i]}</span>'
                  f'<span class="case-module__title">{s["title"][i]}</span><span class="case-module__mark" aria-hidden="true"></span></summary>'
                  f'<div class="case-module__body">{_section_inner(s, key, n + 1, lang)}</div></details>')
            if n == len(secs) - 1 or not secs[n + 1].get('more'):
                h += '</div></section>'
            continue
        num += 1
        label = re.sub(r'^\d+\s*/\s*', '', s['label'][i])
        h += f'\n<section class="case-section" id="{anchor}-{num}"><p class="label label--teal">{num:02d} · {label}</p><h2>{s["title"][i]}</h2>'
        if 'sub' in s:   # 'sub'（2026-11-24）：标题下面一行小号灰字，不是正文；没有这个键的章节一个字都不变
            h += f'<p class="meta case-sub">{s["sub"][i]}</p>'
        h += _section_inner(s, key, n + 1, lang) + '</section>'
    if c.get('source'):   # 没有 Figma 原稿的案例（Agent Matrix）不出这一行
        h += f'''
<p class="source-line">{t('原稿', 'Source', lang)}: <a href="{c['source']}" target="_blank" rel="noopener">{t('Figma 项目文件', 'Figma project file', lang)} ↗</a> · {t('访问遵循原文件的分享权限。', 'Access follows the source file’s sharing settings.', lang)}</p>'''
    h += '''
 </article>
</div>'''
    return h

# 放大圆钮挪到图下面、不压图上的字和编号的案例页（2026-12-01，卡 20261201-008 第 2 版打回）。
# PlayBook、Agent Matrix 2026-12-05 补上（卡 20261204-006），五个案例页都在了
ZOOM_BELOW = ('commons-fridge', 'qingju', 'smt', 'playbook', 'agent-matrix')


def story_page(slug, lang):
    module = STORY[slug, lang]
    path = url(slug, lang)
    def version(name):
        return hashlib.sha1((OUT / name).read_bytes()).hexdigest()[:8]

    extra = (f'<link rel="stylesheet" href="/story.css?v={version("story.css")}">\n'
             f'<script src="/story.js?v={version("story.js")}" defer></script>\n'
             f'<style id="st-theme">{story.theme_css(module.THEME)}</style>\n')
    h = head(T(module.META['title'], lang), T(module.META['desc'], lang), lang, path,
             theme=module.THEME['bg'], extra=extra, body_cls='story')
    h = h.replace('initial-scale=1"', 'initial-scale=1,viewport-fit=cover"', 1)
    h += topbar(lang, path, 'work')
    h += story.render(module, lang, size=lambda n: MANIFEST[n], back_href=url('', lang) + '#work')
    # 保留完整页脚，去掉页脚之后旧看图框的空图片。章节有自己的看图框。
    return h + re.sub(r'<dialog class="lightbox".*?</dialog>\n', '', footer(lang))


def case_page(slug, lang):
    if (slug, lang) in STORY:
        return story_page(slug, lang)
    c = CASES[slug]; i = 0 if lang == 'zh' else 1
    path = url(slug, lang)
    p = next(x for x in PROJECTS if x['slug'] == slug)
    title = T(CASE_TITLES[slug], lang)
    # 2026-12-08（预览分支 preview/3d-subpages，做法单 worktrees/portfolio-3d-subpages-brief/做法单-子页面.md）：
    # 案例页的「壳」接上首页的 3D 首屏：深色顶栏、深色页头（上面一行渐变巨字）、正文装进一张圆角浅色纸、深色「下一个项目」和页脚。
    # 样式在 dist/case3d.css，全部挂在 body.case3d 下面；纸里面的东西原样不动。main 仍带 .wrap（test_zoom_below 认这串），case3d.css 把它放宽成整屏，宽度交给里面的 .wrap。
    # 2026-12-14（顶栏统一）：原来压在浅色纸上变白玻璃胶囊的 case3d.js 去掉了，顶栏全站一个样子、滚动不变（styles.css 第 5 节）。
    extra = f'<link rel="stylesheet" href="/case3d.css?v={VERSION}">\n'
    h = head(f"{p['name']} — {title} — Tobie", c['deck'][i], lang, path, theme='#0C0C0C', extra=extra, body_cls='case3d') + topbar(lang, path, 'work')
    top = giant(CASE_GIANT[slug], 'case-giant')
    facts = ''.join(f'<div><dt>{f[i]}</dt><dd>{f[i + 2]}</dd></div>' for f in c['facts'])
    brief = ''.join(f'<div><dt>{T(k, lang)}</dt><dd>{v[i]}</dd></div>' for k, v in zip(BRIEF_LABELS, c['brief']))
    prov_key, hero_label = CASE_HERO[slug]
    prov_text, prov_cls = prov_shown(prov_key)
    # 没有可试演示的案例（Agent Matrix）不出「直接试原型」，「从头读」当主按钮
    start = f'<a class="btn{" btn--ghost" if has_try(slug) else ""}" href="#section-1">{t("从头读", "Read from the start", lang)}</a>'
    actions = (f'<a class="btn" href="#try">{T(try_text(slug), lang) if slug in TRY_TEXT else t("直接试原型", "Try the prototype", lang)} <span aria-hidden="true">↓</span></a>' if has_try(slug) else '') + start
    back = f'<a class="back" href="{url("", lang)}#work">← {t("全部作品", "All work", lang)}</a>'
    tabs = c.get('tabs')
    if tabs:
        # 'tabs'（2026-11-18，卡 030，只有 smt 用）：页面顶部一排 tab，返回链接挪到 tab 上面；第一个 tab 是案例本身（上面这些键），
        # 后面的 tab 各有自己的开头和章节。没开 JS 时 tab 是跳到各块的链接，几块从上往下排着都能读；site.js 把它变成真正的 tab。
        links = ''.join(f'<a class="case-tabs__tab" id="tab-{tb["id"]}" href="#{tb["id"]}" data-tab="{tb["id"]}">{T(tb["name"], lang)}</a>' for tb in tabs)
        # 2026-12-09（口味卡第 2 件）：「← 全部作品」挪到巨字上面（原来在 tab 条里、tab 上面）；两个 tab 名留在巨字下面。
        # 键盘 Tab 和读屏都按源码先后走，所以真的把 HTML 换了先后，不靠样式挪
        h += f'''<main id="main" class="wrap{" zoom-below" if slug in ZOOM_BELOW else ""}">
<div class="case-top case-top--tabs"><div class="wrap">
{back}
{top}
<div class="case-tabs" data-component="Case tabs">
 <div class="case-tabs__list" data-tablist>{links}</div>
</div>
</div></div>
<div class="case-tab" id="{tabs[0]['id']}" data-tabpanel>
<div class="case-top"><div class="wrap">
<header class="case-head">'''
    else:
        # 2026-12-09（口味卡第 2 件）：「← 全部作品」挪到巨字上面（原来在 header 里、巨字下面）
        h += f'''<main id="main" class="wrap{" zoom-below" if slug in ZOOM_BELOW else ""}">
<div class="case-top"><div class="wrap">
{back}
{top}
<header class="case-head">'''
    h += f'''
 <p class="label path" style="--project:var(--p-{p['project']})"><span>{p['name']}</span><span>{p['year']}</span><span>{T(p['type'], lang)}</span></p>
 <h1>{title}</h1>
 <p class="lead">{c['deck'][i]}</p>
 <dl class="case-brief" data-component="Case brief">{brief}</dl>
 <dl class="case-spec" data-component="Spec table">{facts}</dl>
</header>
</div></div>
<div class="case-paper"><div class="wrap">
<div class="case-hero frame-block reveal">{frame_label(T(hero_label, lang), T(prov_text, lang), prov_cls, p['project'])}<div class="frame">{cover(slug, lang)}</div>
 <div class="case-hero__actions">{actions}</div></div>'''
    h += case_layout(c, slug, lang) + '\n</div></div>'
    for tb in (tabs or [])[1:]:
        # 后面的 tab：开头和第一个 tab 同样的样子（标题、导语、三行摘要、事实卡），不放封面。
        # 一页只能有一个 h1，所以标题用 h2，样式和 h1 一样。各节锚点带 tab id 前缀，节号从 01 重新数。
        tfacts = ''.join(f'<div><dt>{f[i]}</dt><dd>{f[i + 2]}</dd></div>' for f in tb['facts'])
        tbrief = ''.join(f'<div><dt>{T(k, lang)}</dt><dd>{v[i]}</dd></div>' for k, v in zip(BRIEF_LABELS, tb['brief']))
        h += f'''
</div>
<div class="case-tab" id="{tb['id']}" data-tabpanel>
<div class="case-top"><div class="wrap">
<header class="case-head">
 <h2 class="case-head__title">{tb['title'][i]}</h2>
 <p class="lead">{tb['deck'][i]}</p>
 <dl class="case-brief" data-component="Case brief">{tbrief}</dl>
 <dl class="case-spec" data-component="Spec table">{tfacts}</dl>
</header>
</div></div>
<div class="case-paper"><div class="wrap">''' + case_layout(tb, tb['id'], lang, f"{tb['id']}-section") + '\n</div></div>'
    if tabs:
        h += '\n</div>'
    idx = [x['slug'] for x in PROJECTS].index(slug)
    nxt = PROJECTS[(idx + 1) % len(PROJECTS)]
    h += f'''
<div class="case-next"><div class="wrap"><a class="next" href="{url(nxt['slug'], lang)}"><span><span class="label">{t('下一个项目', 'Next project', lang)}</span><span class="next__name">{nxt['name']}</span></span><span class="next__arrow" aria-hidden="true">→</span></a></div></div>
</main>
'''
    return h + footer(lang)


# 文章页（2026-12-02，卡 20261202-004、006）。默认不生成：整站部署会把 dist/ 整个带上，长文没过以前 dist/ 里不能有它。
# 现在只能这样看：python tools/preview_writing.py <长文.md>（现排现看，不写文件）。
# 长文过了以后：正文放到 articles/trust-levels.md，ARTICLE_LIVE 改成 True。没过的正文不要放进这个公开仓库。
# 只有中文、哪一页都不链它、不进 sitemap；有英文版以后再成对。
ARTICLE_LIVE = False
ARTICLE = {'route': 'writing/trust-levels', 'text': ROOT / 'articles' / 'trust-levels.md', 'date': '2026 年 12 月'}

def article_page(md):
    a = writing.render(md)
    h = head(f"{a['title']} — Tobie", a['lead'], 'zh', f"/{ARTICLE['route']}/", pair=False)
    h = h.replace('</head>', f'<style>{writing.CSS}</style></head>')
    # 没有英文页：顶栏照中文首页的写法，EN 按钮就指到 /en/
    return h + topbar('zh', '/') + f'''<main id="main" class="article">
<article class="article__col">
<a class="back" href="/">← 首页</a>
<h1>{escape(a['title'])}</h1>
<div class="article__meta">冯渝程 · {ARTICLE['date']} · 约 {a['minutes']} 分钟</div>
{a['html']}
</article>
</main>
''' + footer('zh')

def check_article_ready(md):
    m = writing.DRAFT_MARKS.search(md)
    if m:
        raise SystemExit(f'build.py：文章里还有「{m.group(0)}」，是草稿，不能生成到 dist/。')


# 2026-12-02（本人说「加上并部署」）：线上图片缓存一年，同名换图老访客看不到新图。页面里的图片地址都带上这张图内容的号，
# 图变了号才变，没变的图照旧用缓存。地址里有 {草案}{物品} 这种占位的算不出内容，用 VERSION。
# 分享卡片（og:image，带域名的地址）不加；styles.css 里直接写的几张也没加。
IMG_URL = re.compile(r'(?<![\w./-])/assets/([\w./{}-]+\.(?:webp|png|jpe?g|gif|svg))(?![\w?])')
def img_version(m):
    rel = m.group(1)
    f = OUT / 'assets' / rel
    if '{' in rel:
        v = VERSION
    elif f.is_file():
        v = hashlib.sha1(f.read_bytes()).hexdigest()[:8]
    else:
        return m.group(0)      # 没有这张图：不加，交给 verify.py 报
    return f'{m.group(0)}?v={v}'


def stamp_images(html):
    return IMG_URL.sub(img_version, html)

def save(route, html):
    html = stamp_images(html)
    if route not in {url(slug, lang).strip('/') for slug, lang in STORY}:
        html = pc_story.attach(route, html, PROJECTS, PROJECT_ORDER, TRACK_ORDER)
    p = OUT / route / 'index.html'
    p.parent.mkdir(parents=True, exist_ok=True)
    # 明确写 UTF-8 和 \n：Windows 上不指定的话会按系统编码写、并把换行改成 \r\n
    p.write_text(html, encoding='utf-8', newline='\n')

def sitemap():
    """站点地图：每页一条，带中英文互指。"""
    rows = []
    for slug in [''] + [p['slug'] for p in PROJECTS]:
        zh, en = SITE + url(slug, 'zh'), SITE + url(slug, 'en')
        alt = (f'<xhtml:link rel="alternate" hreflang="zh-CN" href="{zh}"/>'
               f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>')
        rows += [f' <url><loc>{zh}</loc>{alt}</url>', f' <url><loc>{en}</loc>{alt}</url>']
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + '\n'.join(rows) + '\n</urlset>\n')

if __name__ == '__main__':
    for lang in ('zh', 'en'):
        save('' if lang == 'zh' else 'en', home(lang))
        for p in PROJECTS:
            save(('en/' if lang == 'en' else '') + 'work/' + p['slug'], case_page(p['slug'], lang))
    if ARTICLE_LIVE:
        text = ARTICLE['text'].read_text(encoding='utf-8')
        check_article_ready(text)
        save(ARTICLE['route'], article_page(text))
    (OUT / 'sitemap.xml').write_text(sitemap(), encoding='utf-8', newline='\n')
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8', newline='\n')
    print(f'Built {2 + 2 * len(PROJECTS)} pages, sitemap.xml and robots.txt.')
