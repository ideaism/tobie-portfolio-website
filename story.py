"""章节式案例页。主题和各章内容由路由登记的模块提供。"""
from html import escape


SAMPLE_THEMES = {
    'agent-matrix': {
        'bg': '#0E1716', 'surface': '#16211F', 'text': '#E6EFEC',
        'accent': '#3CC6B8', 'accent-2': '#F7775F', 'on-accent': '#0E1716', 'frame': '#2A3A37',
    },
    'smt': {
        'bg': '#F3F5FA', 'surface': '#FFFFFF', 'text': '#0F1B3D',
        'accent': '#3D5FE0', 'accent-2': '#E5484D',
    },
}


def _rgb(color):
    value = color.removeprefix('#')
    if len(value) == 3:
        value = ''.join(c * 2 for c in value)
    if len(value) != 6 or any(c not in '0123456789abcdefABCDEF' for c in value):
        raise ValueError(f'颜色应为三位或六位十六进制色值：{color}')
    return bytes.fromhex(value)


def _luminance(color):
    def linear(channel):
        x = channel / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return sum(w * linear(c) for w, c in zip((0.2126, 0.7152, 0.0722), _rgb(color)))


def contrast(c1, c2):
    """WCAG 的相对亮度对比度。"""
    low, high = sorted((_luminance(c1), _luminance(c2)))
    return (high + 0.05) / (low + 0.05)


def _mix(fg, bg, percent):
    channels = [round((a * percent + b * (100 - percent)) / 100) for a, b in zip(_rgb(fg), _rgb(bg))]
    return '#' + bytes(channels).hex().upper()


def _rgba(color, alpha):
    r, g, b = _rgb(color)
    return f'rgba({r},{g},{b},{alpha})'


def theme_vars(theme):
    bg, surface, text, accent = (theme[k] for k in ('bg', 'surface', 'text', 'accent'))
    panel = _mix(text, bg, 4)
    # 按实际写入页面的整数色值验算，浅色底可能需要再加深两三步。
    # 图注既落在页面底色上，也落在图的浅灰底板（.st-panel）上，两种底都要过 4.5。
    for weight in range(60, 101, 2):
        muted = _mix(text, bg, weight)
        if min(contrast(muted, bg), contrast(muted, panel)) >= 4.5:
            break
    else:
        raise ValueError('正文色与背景色对比度不足 4.5，无法生成可读的图注色')

    colors = {
        'bg': bg, 'surface': surface, 'text': text, 'accent': accent, 'accent-2': theme['accent-2'],
        'on-accent': theme.get('on-accent', '#FFFFFF'), 'frame': theme.get('frame', '#141417'),
        'cover': theme.get('cover', f'linear-gradient(121deg,{theme["accent-2"]},{accent})'),
        'copy': _mix(text, bg, 80), 'muted': muted, 'panel': panel,
        'line': _rgba(text, 0.11), 'callout': _mix(accent, bg, 6),
        'tint': _rgba(accent, 0.09), 'tint-2': _rgba(accent, 0.14),
        'glass': _rgba(surface, 0.72), 'glass-2': _rgba(surface, 0.86),
        'shadow': 'rgba(0,0,0,0.55)', 'cover-shadow': 'rgba(60,0,10,0.42)',
        'overlay': 'rgba(10,10,13,0.93)', 'white': '#FFFFFF',
    }
    return {'--st-' + k: v for k, v in colors.items()}


def theme_css(theme):
    return 'body.story{' + ''.join(f'{k}:{v};' for k, v in theme_vars(theme).items()) + '}'


ICONS = {
    'back': '<path d="M20 12H4m7-7-7 7 7 7"/>',
    'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
    'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
    'cycle': '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
    'bulb': '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    'screens': '<rect x="2" y="4" width="14" height="11" rx="1.5"/><path d="M6 19h6"/><rect x="17" y="8" width="5" height="12" rx="1"/>',
    'review': '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
    'top': '<path d="M12 19V5M6 11l6-6 6 6"/>',
}


def _link(icon, href, label, current=False):
    cls = ' class="st-side__back"' if icon == 'back' else ''
    attrs = ' data-top' if icon == 'top' else ''
    if current:
        attrs += ' class="on" aria-current="true"'
    svg = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg>'
    return f'<a{cls} href="{escape(href)}"{attrs} aria-label="{label}">{svg}<span>{label}</span></a>'


def _picture(pic, text, size, *, phone=False, hero=False):
    name, alt = pic['name'], text(pic['alt'])
    w, h = size(name)
    attrs = '' if hero else ' loading="lazy" decoding="async"'
    pos = pic.get('pos', 'top')
    if phone:
        attrs += f' style="object-position:center {escape(pos)}"'
    image = f'<img src="/assets/work/{escape(name)}.webp" width="{w}" height="{h}" alt="{alt}"{attrs}>'
    cls = 'st-phone' if phone else 'st-dash' if hero else 'st-shot'
    if phone and pos != 'top':
        cls += ' st-mid'  # 从屏幕中段开始显示，上沿渐隐，免得一行字被拦腰切断
    style = ''
    if crop := pic.get('crop'):
        cls += ' st-cut'
        style = (f' style="--st-ratio:{crop["ratio"]:g};--st-scale:{crop["scale"] * 100:g}%;'
                 f'--st-x:{crop["x"]:g}%;--st-y:{crop["y"]:g}%"')
    zoom = text(('放大看：', 'Enlarge: '))
    return (f'<div class="{cls}"{style}><button type="button" class="st-zoom" data-st-zoom '
            f'aria-label="{zoom}{alt}"><span>{image}</span></button></div>')


def _figure(kind, data, text, size):
    anchor = f' id="{escape(data["id"])}"' if data.get('id') else ''
    cls = ' class="st-panel"' if data.get('panel', kind in ('pair', 'phones')) else ''
    caption = text(data['caption']) if data.get('caption') else ''
    if kind == 'phones':
        cells = []
        for pic in data['images']:
            cell = _picture(pic, text, size, phone=True)
            if 'title' in pic:
                cell += f'<b>{text(pic["title"])}</b>'
            if 'small' in pic:
                cell += f'<small>{text(pic["small"])}</small>'
            if 'caption' in pic:
                cells.append(f'<figure>{cell}<figcaption>{text(pic["caption"])}</figcaption></figure>')
            else:
                cells.append(f'<div>{cell}</div>')
        body = f'<div class="st-row st-row--{len(cells)}">{"".join(cells)}</div>'
    elif kind == 'shot':
        body = _picture(data, text, size)
    else:
        hero = kind == 'hero'
        wide = _picture(data['wide'], text, size, hero=hero)
        phone = _picture(data['phone'], text, size, phone=True, hero=hero)
        if hero:
            cls = ' class="st-hero"'
            caption = f'<span>{caption}</span> <span>{text(data["credit"])}</span>'
        layout = 'st-cover' if hero else 'st-pair'
        body = f'<div class="{layout}">{wide}{phone}</div>'
    note = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure{cls}{anchor}>{body}{note}</figure>'


def _block(kind, data, text, size):
    if kind == 'title':
        return f'<h1>{text(data)}<span>.</span></h1>'
    if kind in ('sub', 'intro', 'p'):
        return f'<p class="st-{kind}">{text(data)}</p>'
    if kind in ('h2', 'h3'):
        return f'<{kind}>{text(data)}</{kind}>'
    if kind == 'facts':
        rows = []
        for label, value, note in data:
            small = f'<small>{text(note)}</small>' if note else ''
            rows.append(f'<div><dt>{text(label)}</dt><dd>{text(value)}{small}</dd></div>')
        return f'<dl class="st-facts">{"".join(rows)}</dl>'
    if kind in ('callout', 'result'):
        label, value = data
        return f'<div class="st-{kind}"><b>{text(label)}</b><p>{text(value)}</p></div>'
    if kind in ('hero', 'phones', 'shot', 'pair'):
        return _figure(kind, data, text, size)
    raise ValueError(f'未知的章节内容类型：{kind}')


def render(module, lang, *, size, back_href):
    def text(pair):
        return escape(pair[0 if lang == 'zh' else 1])

    back, top = text(('全部作品', 'All work')), text(('回到顶部', 'Back to top'))
    start = '#' + module.SECTIONS[0]['id']
    nav = [f'<nav class="st-side" aria-label="{text(("本页章节", "Chapters"))}">',
           _link('back', back_href, back), '<hr>']
    main = ['<main id="main" class="st-main">']
    for number, section in enumerate(module.SECTIONS, 1):
        key, name = section['id'], text(section['name'])
        nav.append(_link(section['icon'], '#' + key, name, current=number == 1))
        draft = ''
        if section.get('draft'):
            draft = f'<em class="st-draft">{text(("提纲稿，内容你后续调", "Draft"))}</em>'
        main.append(f'<section class="st-sec" id="{escape(key)}" tabindex="-1">')
        main.append(f'<p class="st-kicker"><b>{number:02d}</b>{name}{draft}</p>')
        main.extend(_block(kind, data, text, size) for kind, data in section['blocks'])
        main.append('</section>')
    nav.extend(['<hr>', _link('top', start, top), '</nav>'])
    main.append(f'<div class="st-end"><a href="{escape(back_href)}">← {back}</a>'
                f'<a href="{escape(start)}" data-top>{top} ↑</a></div>\n</main>')
    dialog = f'''<dialog class="st-box" aria-label="{text(('看大图', 'Image viewer'))}">
 <div class="st-box__view" tabindex="0"></div>
 <p class="st-box__caption" aria-live="polite"></p>
 <div class="st-box__controls">
  <button type="button" data-prev>{text(('上一张', 'Previous'))}</button>
  <span class="st-box__count" aria-live="polite"></span>
  <button type="button" data-next>{text(('下一张', 'Next'))}</button>
  <button type="button" data-close autofocus>{text(('关闭', 'Close'))}</button>
 </div>
</dialog>'''
    return '\n'.join([*nav, *main, dialog, ''])
