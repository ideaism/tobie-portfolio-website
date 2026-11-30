"""首页「数据可视化」课程卡的封面：从原图 sources/work/explore/quantified.webp（1600×900，图里有英文小字）取出大头像和 27 个小人，
原尺寸重排成 3:2，不放大、不改色、一个不少，英文小字不带进来（2026-11-30 整站减负第 3 批）。
用法：python tools/compose_quantified.py"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'sources' / 'work' / 'explore' / 'quantified.webp'
OUT = ROOT / 'dist' / 'assets' / 'quantified-card.webp'
W, H = 1200, 800
BG = (255, 250, 240)                                     # 原图底色 #FFFAF0
BIG = (80, 205, 466, 622)
COLS, ROWS = [521 + 113 * c for c in range(9)], [303, 416, 529]
CELL = 104

src = Image.open(SRC).convert('RGB')
out = Image.new('RGB', (W, H), BG)
big = src.crop(BIG)
out.paste(big, (46, (H - big.height) // 2))
cells = [src.crop((x, y, x + CELL, y + CELL)) for y in ROWS for x in COLS]
left, step, y0 = 486, 112, (H - (4 * 128 + CELL)) // 2
n = 0
for r, count in enumerate((6, 5, 5, 5, 6)):
    x0 = left + (6 - count) * step // 2
    for c in range(count):
        out.paste(cells[n], (x0 + c * step, y0 + r * 128))
        n += 1
assert n == 27
out.save(OUT, 'WEBP', quality=90, method=6)
print(OUT.name, out.size)
