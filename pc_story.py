"""中文电脑端的独立稿。仅编译受影响页面的文字差异，保留原图、锚点和演示代码。"""
from html.parser import HTMLParser
import json
from hashlib import sha256
from pathlib import Path
import pc_home, pc_am, pc_pb, pc_smt, pc_fridge, pc_qingju

CASES = {'agent-matrix': pc_am, 'playbook': pc_pb, 'smt': pc_smt,
         'commons-fridge': pc_fridge, 'qingju': pc_qingju}
BREAKPOINT = 1024  # 与 home3d.css 桌面布局相同

class Copy(HTMLParser):
    """在构建期定位可见文案。旧文被改动后必须重新核对，不能悄悄漏掉。"""
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.collect = False
        self.texts = set()
        self.skip = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == 'main': self.collect = True
        if tag in ('script', 'style'): self.skip = True

    def handle_endtag(self, tag):
        if tag == 'main': self.collect = False
        if tag in ('script', 'style'): self.skip = False

    def handle_data(self, value):
        if self.collect and not self.skip and value.strip():
            self.texts.add(value.strip())

    def changed(self, module):
        result = {}
        hits = set()
        for src in sorted(self.texts):
            text = src
            for old,new in module.REPLACE:
                if old in text:
                    hits.add(old)
                    text = text.replace(old,new)
            if src != text:
                result[src] = text
        missing = [a for a,b in module.REPLACE if a not in hits]
        if missing:
            raise ValueError(f'{module.__name__} 请重核原文 {missing}')
        return result

def payload(slug, html, projects, order, tracks):
    names = {p['slug']: p['name'] for p in projects}
    if not slug:
        assert set(pc_home.CARDS) == set(names)
        return dict(leads=pc_home.LEADS, cards=pc_home.CARDS, about=pc_home.ABOUT,
                    methods=pc_home.METHODS)
    module = CASES[slug]
    assert set(module.ORDER) == set(module.LABELS) and len(module.ORDER) == len(module.LABELS)
    assert all(f'id="section-{n}"' in html for n in module.ORDER)
    routes = {}
    for track, route in {'www':order, **tracks}.items():
        dest = route[(route.index(slug)+1) % len(route)]
        routes[track] = ['/work/'+dest+'/', names[dest]]
    return dict(text=Copy(html).changed(module), labels=module.LABELS,
                order=module.ORDER, routes=routes)

def script_version(source):
    # Git 在 Windows 检出时可能把 LF 改为 CRLF。脚本内容不变就沿用同一版本。
    return sha256(source.replace(b'\r\n', b'\n')).hexdigest()[:10]

def attach(route, html, projects, order, tracks):
    """只对六个中文页面加入口。默认 HTML 保留窄屏及无脚本阅读版本。"""
    if route and route not in {'work/'+s for s in CASES}: return html
    data = payload(route.split('/')[-1], html, projects, order, tracks)
    data['width'] = BREAKPOINT
    encoded = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('<',r'\u003c')
    root = Path(__file__).resolve().parent / 'dist'
    def tag(name): return script_version((root/name).read_bytes())
    html = html.replace('</body>',f'<script type="application/json" id="pc-copy">{encoded}</script>\n</body>')
    # 在原组件初始化之前排好 DOM。只给中文文件更新实际修改的脚本版本。
    for name in ('site.js','prototype.js'):
        start = f'<script src="/{name}?v='
        pos = html.index(start) + len(start)
        html = html[:pos] + tag(name) + html[html.index('"',pos):]
    return html.replace('<script src="/site.js?',f'<script src="/pc-story.js?v={tag("pc-story.js")}" defer></script>\n<script src="/site.js?',1)
