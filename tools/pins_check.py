#!/usr/bin/env python3
"""编号钉核对记录：图换了、钉动了，没人重新核对就报错。

为什么有这个（2026-12-01，信任系统卡 20261201-004 第 ② 件）：
PlayBook App 部分把线框换成成品图时，编号钉沿用了旧线框的坐标，连着两版指错地方
（卡 20261129-005）。钉指得对不对机器看不出，但「底下的图换了、钉没人重新看过」查得出。

查什么：figures.py 里每张带编号钉的图（'pins'、'anat' 里的 'pins'），和 docs/pins-checked.json 里
记下的「图文件指纹 + 钉的坐标」比。没有记录、图变了、钉变了，都算没核对。
不查什么：钉是不是指对了地方（靠人看、靠 AI 初审）；prototypes.py 里可点原型的钉（底下是代码画的界面，不是图）。

用法（都在 portfolio-web/ 下跑）：
  python tools/pins_check.py                          # 列出没核对的，有就退出码 1
  python tools/pins_check.py --confirm 图名 [图名…]   # 在 1440 和 390 原大截图上逐个看过钉以后，记下「已核对」
  python tools/pins_check.py --confirm 图名 --note "钉 2 挪到下栏栏头"
没有「全部确认」：每张都要写出图名（可以一次写几张），是为了让人真的去看那一张。
发布检查（tools/publish.sh check 的单元测试那一步）会经 tests/test_pins.py 跑这道检查。
"""
import argparse
import datetime
import hashlib
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / 'docs' / 'pins-checked.json'
ASSETS = ROOT / 'dist' / 'assets' / 'work'
HOW = '在 portfolio-web/ 下跑：python tools/pins_check.py --confirm {name}'


def norm(pins):
    """[(编号, x%, y%)] → 排好序的 [[编号, x, y]]，数字统一成小数，写 88 和 88.0 算一样。"""
    return sorted([int(n), float(x), float(y)] for n, x, y in pins)


def collect(figures):
    """figures.py 的 FIGURES → {图名: 这张图上所有的钉}。折叠、页签、「更多」里的图也算。"""
    found = {}

    def put(name, pins):
        if name and pins:
            found.setdefault(name, []).extend(norm(pins))

    def walk(f):
        kind = f.get('kind')
        if kind == 'fold':
            for sub in f.get('figs', []):
                walk(sub)
            return
        if kind == 'tabs':
            for _, sub in f.get('items', []):
                walk(sub)
            return
        if isinstance(f.get('more'), dict) and f['more'].get('fig'):
            walk(f['more']['fig'])
        pins = f.get('pins')
        if isinstance(pins, dict):                       # 手机条、并排图：{图名: [钉]}
            for name, p in pins.items():
                put(name, p)
        elif pins:                                       # 单图：钉叠在 src 上，英文页叠在 src_en 上
            put(f.get('src'), pins)
            put(f.get('src_en'), pins)
        if isinstance(f.get('anat'), dict):              # 解剖图
            put(f.get('src'), f['anat'].get('pins'))
            put(f.get('src_en'), f['anat'].get('pins'))

    for entries in figures.values():
        for f in entries:
            walk(f)
    return {name: sorted(p) for name, p in found.items()}


def file_sha(name, assets=ASSETS):
    """页面上真用的那张图（dist/assets/work/<图名>.webp）的指纹；图不在返回 None。"""
    p = assets / f'{name}.webp'
    if not p.is_file():
        return None
    return hashlib.sha256(p.read_bytes()).hexdigest()


def problems(pinned, record, sha_of=file_sha):
    """返回 [(图名, 哪里不对)]。pinned 来自 collect()，record 是 pins-checked.json 的内容。"""
    out = []
    for name in sorted(pinned):
        sha = sha_of(name)
        rec = record.get(name)
        if sha is None:
            out.append((name, '图上有编号钉，但 dist/assets/work/ 里找不到这张图（先跑 python build.py 或 tools/prepare_assets.py）'))
        elif rec is None:
            out.append((name, '图上有编号钉，但没有核对记录（新加的钉）'))
        elif rec.get('sha256') != sha:
            out.append((name, f'图换过了（上次核对是 {rec.get("checked") or "建记录时的存量"}），钉还没在新图上重新核对'))
        elif norm(rec.get('pins', [])) != pinned[name]:
            out.append((name, f'钉的位置或个数改过了（上次核对是 {rec.get("checked") or "建记录时的存量"}），还没重新核对'))
    return out


def load_record(path=RECORD):
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding='utf-8'))


def save_record(record, path=RECORD):
    path.write_text(json.dumps(record, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')


def confirm(names, pinned, record, note='', today=None, sha_of=file_sha):
    """把点名的几张图记成已核对。返回 (新的记录, 出错的话)。有一张不对就一张都不记。"""
    today = today or datetime.date.today().isoformat()
    errors = []
    for name in names:
        if name not in pinned:
            errors.append(f'{name}：figures.py 里这张图上没有编号钉（图名要写全，像 playbook/ui-barter-1to1）')
        elif sha_of(name) is None:
            errors.append(f'{name}：dist/assets/work/ 里找不到这张图')
    if errors:
        return record, errors
    new = dict(record)
    for name in names:
        new[name] = {'sha256': sha_of(name), 'pins': pinned[name], 'checked': today}
        if note:
            new[name]['note'] = note
    for name in [n for n in new if n not in pinned]:     # 钉已经撤掉的图，记录跟着清掉
        del new[name]
    return new, []


def current():
    return collect(runpy.run_path(str(ROOT / 'figures.py'))['FIGURES'])


def report(found):
    lines = [f'编号钉核对：{len(found)} 张图没核对。']
    for name, why in found:
        lines.append(f'  ✗ {name}：{why}')
        lines.append(f'    先在 1440 和 390 原大截图上逐个看这张图的钉（指的东西对不对、压没压字），看过了再{HOW.format(name=name)}')
    return '\n'.join(lines)


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, 'reconfigure'):
            s.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description='编号钉核对记录')
    ap.add_argument('--confirm', nargs='+', metavar='图名', help='这几张图的钉已经在原大截图上逐个看过')
    ap.add_argument('--note', default='', help='这次核对改了什么（可不写）')
    a = ap.parse_args(argv)
    pinned, record = current(), load_record()
    if a.confirm:
        new, errors = confirm(a.confirm, pinned, record, a.note)
        if errors:
            print('没记：\n  ' + '\n  '.join(errors))
            return 2
        save_record(new)
        print(f'已记下 {len(a.confirm)} 张图的钉核对过了：{"、".join(a.confirm)}（docs/pins-checked.json）')
        return 0
    found = problems(pinned, record)
    if found:
        print(report(found))
        return 1
    print(f'编号钉核对：{len(pinned)} 张带钉的图都和核对记录对得上。')
    return 0


if __name__ == '__main__':
    sys.exit(main())
