"""文章页（2026-12-02，卡 20261202-004、006）：把一篇 Markdown 排成一栏正文。页面外壳（顶栏、页脚）在 build.py 的 article_page()。

只认这篇文章用到的写法：# 标题、## / ### 小标题、段落、- 和 1. 列表、| 表格、> 小字说明、**粗体**、网址、【待核对…】。
第一段正文之前的 > 是给自己看的版本说明，不上页面。
"""
from html import escape
from pathlib import Path
import re

CSS = (Path(__file__).parent / 'writing.css').read_text(encoding='utf-8')
CHARS_PER_MINUTE = 400      # 阅读时长：正文汉字数 ÷ 400，四舍五入
DRAFT_MARKS = re.compile(r'待核对|发之前要|没发到任何地方')   # 还带着这些字样的是草稿，不能上线


def inline(s):
    s = escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(https?://[^\s】|，。）]+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', s)
    return re.sub(r'【(待核对[^】]*)】', r'<span class="todo">【\1】</span>', s)


def table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    hdr, body = cells[0], cells[2:]
    wide = len(hdr) >= 4       # 4 列起手机上放不下，表格自己左右滑；能滑的框要能用键盘聚焦
    h = ('<div class="tbl tbl--wide" role="region" tabindex="0" aria-label="表格，可左右滑动">' if wide else '<div class="tbl">') + '<table><thead><tr>'
    h += ''.join(f'<th scope="col">{inline(c)}</th>' for c in hdr) + '</tr></thead><tbody>'
    for r in body:
        h += '<tr>'
        for c in r:
            if re.fullmatch(r'https?://\S+', c):     # 整格是一个网址：只写「原文 ↗」
                h += f'<td><a href="{escape(c)}" target="_blank" rel="noopener" aria-label="原文：{escape(r[1])}">原文 ↗</a></td>'
            else:
                h += f'<td>{inline(c)}</td>'
        h += '</tr>'
    return h + '</tbody></table></div>'


def render(md):
    """返回 {'title', 'lead', 'html', 'minutes'}；lead 是第一个小标题之前的最后一段，给 <meta description> 用。"""
    lines = md.splitlines()
    out, shown, title, lead, i = [], [], '', '', 0
    while i < len(lines):
        ln = lines[i]
        i += 1
        if not ln.strip():
            continue
        if ln.startswith('# '):
            title = ln[2:].strip()
        elif ln.startswith('> '):
            if out:
                out.append(f'<p class="cap">{inline(ln[2:].strip())}</p>')
                shown.append(ln)
        elif ln.startswith('### '):
            out.append(f'<h3>{inline(ln[4:])}</h3>')
            shown.append(ln)
        elif ln.startswith('## '):
            out.append(f'<h2>{inline(ln[3:])}</h2>')
            shown.append(ln)
        elif ln.startswith('|'):
            rows = [ln]
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(lines[i])
                i += 1
            out.append(table(rows))
            shown += rows
        elif re.match(r'- |\d+\. ', ln):
            tag, items = ('ul' if ln.startswith('- ') else 'ol'), [ln]
            while i < len(lines) and re.match(r'- |\d+\. ', lines[i]):
                items.append(lines[i])
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(re.sub(r"^(- |[0-9]+[.] )", "", x))}</li>' for x in items) + f'</{tag}>')
            shown += items
        else:
            out.append(f'<p>{inline(ln)}</p>')
            shown.append(ln)
            if not any(x.startswith('<h2>') for x in out):
                lead = ln.strip()
    hans = len(re.findall(r'[一-鿿]', ''.join(shown)))
    return {'title': title, 'lead': lead, 'html': '\n'.join(out), 'minutes': max(1, round(hans / CHARS_PER_MINUTE))}
