"""独立的中文案例样板和部件一览。"""

from html import escape

import build
import pc_pb
import prototypes
import tpl_pb as pb
from cases import CASES
from figures import FIGURES


def glance(text, cells):
    grid = ''.join(f'<div><dt>{value}</dt><dd>{note}</dd></div>' for value, note in cells)
    return f'''<section class="tpl-glance" data-component="glance">
<h2 class="tpl-label">一眼看完</h2>
<p>{text}</p>
<dl>{grid}</dl>
</section>'''


def thesis(text):
    return f'<p class="tpl-thesis" data-component="thesis">{text}</p>'


def decisions(items):
    cards = ''.join(
        f'<li><span class="tpl-number">{item.get("number", n):02d}</span>'
        f'<strong>{item["title"]}</strong><p>{item["reason"]}</p></li>'
        for n, item in enumerate(items, 1))
    return f'<ol class="tpl-decisions" data-component="decisions">{cards}</ol>'


def compare(before, after, labels, caption):
    """两张原图先按文档顺序展示，控件就绪后才叠放。"""
    if build.MANIFEST[before] != build.MANIFEST[after]:
        raise ValueError('拖动对比需要两张同尺寸的图')
    return f'''<figure class="tpl-compare" data-component="compare">
<div class="tpl-compare__stage">
{build.img(before, labels[0])}
{build.img(after, labels[1])}
<input type="range" min="0" max="100" value="50" aria-label="改版前 / 改版后" aria-valuetext="改版前 50%，改版后 50%">
<span class="tpl-compare__line" aria-hidden="true"><span class="compare__knob"></span></span>
</div>
<figcaption class="frame-caption">{escape(caption)}</figcaption>
</figure>'''


def evidence(html, look):
    return f'''<div class="tpl-evidence" data-component="evidence">
<p class="tpl-look"><span class="tpl-label">看什么</span>{look}</p>
{html}
</div>'''


def anchor(title, figure_html, principles):
    points = ''.join(f'<li><span class="tpl-number">{n:02d}</span>{point}</li>'
                     for n, point in enumerate(principles, 1))
    return f'''<section class="tpl-anchor" data-component="anchor">
<header><p class="tpl-label">一图看懂</p><h2>{title}</h2></header>
{figure_html}
<ol>{points}</ol>
</section>'''


def reflect(blocks):
    rows = ''.join(f'<div><h3>{title}</h3><p>{text}</p></div>' for title, text in blocks)
    return f'<div class="tpl-reflect" data-component="reflect">{rows}</div>'


def _page(name, theme, heading, content):
    if theme not in ('dark', 'light'):
        raise ValueError('样板外观只支持 dark 和 light')
    version = build.VERSION
    extra = ''
    if theme == 'dark':
        extra = (f'<link rel="stylesheet" href="/case3d.css?v={version}">\n'
                 f'<script src="/case3d.js?v={version}" defer></script>\n')
    # 两版都用 styles.css 中的案例页页脚和深色顶栏配色。单语页面的语言入口同文章页。
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{escape(name)} — Tobie</title>
<link rel="stylesheet" href="/styles.css?v={version}">
<script src="/site.js?v={version}" defer></script>
<script src="/prototype.js?v={version}" defer></script>
{extra}<link rel="stylesheet" href="/tpl.css?v={version}">
<script src="/tpl.js?v={version}" defer></script>
</head>
<body class="tpl tpl--{theme} case3d">
{build.topbar('zh', '/', 'work')}
<main id="main" class="wrap zoom-below">
<div class="case-top"><div class="wrap">
<a class="back" href="/#work">← 全部作品</a>
{build.giant(build.CASE_GIANT['playbook'], 'case-giant')}
<header class="case-head">{heading}</header>
</div></div>
<div class="case-paper"><div class="wrap">
{content}
</div></div>
{_next_project('playbook')}
</main>
{build.footer('zh')}'''


def _next_project(slug):
    projects = build.PROJECTS
    idx = [p['slug'] for p in projects].index(slug)
    nxt = projects[(idx + 1) % len(projects)]
    return f'''<div class="case-next"><div class="wrap"><a class="next" href="{build.url(nxt['slug'], 'zh')}"><span><span class="label">下一个项目</span><span class="next__name">{nxt['name']}</span></span><span class="next__arrow" aria-hidden="true">→</span></a></div></div>'''


def _heading(slug):
    project = next(p for p in build.PROJECTS if p['slug'] == slug)
    facts = ''.join(f'<div><dt>{f[0]}</dt><dd>{f[2]}</dd></div>' for f in CASES[slug]['facts'])
    first, second = pb.HEADER['title']
    return f'''
<p class="label path" style="--project:var(--p-{project['project']})"><span>{project['name']}</span><span>{project['year']}</span><span>{project['type'][0]}</span></p>
<h1>{first}<span class="tpl-accent">{second}</span></h1>
<p class="lead">{pb.HEADER['deck']}</p>
<dl class="case-spec" data-component="Spec table">{facts}</dl>'''


def _pc_copy(html):
    # 只对原案例借来的步骤卡和折叠行换字，避免误改新稿里复用的整句。
    for old, new in pc_pb.REPLACE:
        html = html.replace(old, new)
    return html


def _steps(n):
    steps = CASES['playbook']['sections'][n - 1]['steps']
    cards = ''.join(f'<div class="step"><span class="label label--teal">{label[0]}</span>'
                    f'<h3>{title[0]}</h3><p>{text[0]}</p></div>' for label, title, text in steps)
    return _pc_copy(f'<div class="steps">{cards}</div>')


def _more(title):
    rows = []
    for n, section in enumerate(CASES['playbook']['sections'], 1):
        if not section.get('more'):
            continue
        thumb = build.img(section['thumb'], '').replace('<img ', '<img aria-hidden="true" ', 1)
        rows.append(f'''<details class="case-module case-module--thumb" id="tpl-more-{len(rows) + 1}">
<summary><span class="case-module__thumb">{thumb}</span><span class="case-module__name">{section['label'][0]}</span><span class="case-module__title">{section['title'][0]}</span><span class="case-module__mark" aria-hidden="true"></span></summary>
<div class="case-module__body">{build._section_inner(section, 'playbook', n, 'zh')}</div>
</details>''')
    return f'''<section class="tpl-more case-more" id="tpl-more" data-component="more">
<p class="tpl-label">更多 App 设计</p><h2>{title}</h2>
<div class="case-more__list">{_pc_copy(''.join(rows))}</div>
</section>'''


def _figures(n):
    return [build.figure_html(f, 'zh') for f in FIGURES['playbook', n]]


def _chapter(n, chapter, first_decision):
    parts = [f'<section class="tpl-chapter case-section" id="tpl-{n}">',
             f'<p class="tpl-label">{n:02d} — {chapter["topic"]}</p>',
             f'<h2>{chapter["title"]}</h2>']
    if 'blocks' in chapter:
        parts.append(reflect(chapter['blocks']))
        parts.extend(_figures(chapter['figure']))
        parts.append(prototypes.section_demo('playbook', chapter['demo'], 'zh'))
    else:
        parts.extend(f'<p class="tpl-text">{text}</p>' for text in chapter['paragraphs'])
        if 'before' in chapter:
            parts.extend(_figures(chapter['before']))
        if 'steps' in chapter:
            media = [_steps(chapter['steps'])]
        elif 'demo' in chapter:
            media = [prototypes.section_demo('playbook', chapter['demo'], 'zh')]
        else:
            media = _figures(chapter['figure'])
        parts.append(evidence(media[0], chapter['look']))
        parts.extend(media[1:])
    if 'thesis' in chapter:
        parts.append(thesis(chapter['thesis']))
    if 'decisions' in chapter:
        cards = [dict(item, number=i) for i, item in enumerate(chapter['decisions'], first_decision)]
        parts.append(decisions(cards))
    if 'after' in chapter:
        parts.extend(_figures(chapter['after']))
    parts.append('</section>')
    if 'more' in chapter:
        parts.append(_more(chapter['more']))
    return '\n'.join(parts)


def sample_page(slug, theme):
    if slug != 'playbook':
        raise ValueError('目前只有 PlayBook 样板')
    # site.js 只跟踪 .case-section。折叠区不单列，展开时仍高亮第三章。
    links = ['<a href="#tpl-overview"><span></span>概览</a>']
    chapters = []
    first_decision = 1
    for n, chapter in enumerate(pb.CHAPTERS, 1):
        links.append(f'<a href="#tpl-{n}"><span>{n:02d}</span>{chapter["topic"]}</a>')
        chapters.append(_chapter(n, chapter, first_decision))
        first_decision += len(chapter.get('decisions', []))
    content = f'''<div id="tpl-overview" class="tpl-overview case-section">
{glance(**pb.GLANCE)}
{anchor(pb.ANCHOR['title'], ''.join(_figures(pb.ANCHOR['figure'])), pb.ANCHOR['principles'])}
</div>
<div class="case-layout">
<nav class="tpl-toc toc" aria-label="本页目录">{''.join(links)}</nav>
<article class="case-body">{''.join(chapters)}</article>
</div>'''
    return _page('PlayBook — ' + ''.join(pb.HEADER['title']), theme, _heading(slug), content)


def parts_page(theme):
    title = pb.PARTS['title']
    first, second, third = pb.CHAPTERS[:3]
    content = f'''<div class="tpl-parts case-body">
{glance(**pb.GLANCE)}
{thesis(first['thesis'])}
{decisions(third['decisions'])}
{compare(**pb.PARTS['compare'])}
{evidence(_figures(second['figure'])[0], second['look'])}
</div>'''
    return _page(title, theme, f'<h1>{title}</h1>', content)


def routes():
    themes = ('dark', 'light')
    samples = [(f'sample/playbook-{theme}', sample_page('playbook', theme)) for theme in themes]
    parts = [(f'sample/parts-{theme}', parts_page(theme)) for theme in themes]
    return samples + parts
