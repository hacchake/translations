"""src/rawN.txt の ［図…］ の行から、その図がある段（上段・下段）を切り出す。
ファイル名は images/p{ページ}{u|d}.jpg。ページの印 [pNNN上] / [pNNN下] で段を決める。"""
import re, pathlib
from PIL import Image
import numpy as np
D = pathlib.Path(__file__).parent
SG = pathlib.Path('C:/Users/sisho/AppData/Local/Temp/claude/s/601174916657/scratchpad/sg')
BOX = {'r': (0, 140, 620, 1145), 'l': (280, 165, 900, 1150)}  # 1/3縮小での本文枠


def frame(p):
    f = (p - 360) // 2 + 197
    return f, ('r' if p % 2 == 0 else 'l')


def cut(p, tier):
    f, h = frame(p)
    im = Image.open(SG / f'{f}{h}.jpg').convert('L')
    x0, y0, x1, y1 = (v * 3 for v in BOX[h])
    a = np.asarray(im.crop((x0, y0, x1, y1)), dtype=float)
    H = a.shape[0]
    lo, hi = int(H * .35), int(H * .65)
    mid = lo + int(np.argmin(a[lo:hi, int(a.shape[1] * .1):int(a.shape[1] * .9)].mean(axis=1)))
    box = (x0, y0, x1, y0 + mid) if tier == '上' else (x0, y0 + mid, x1, y1)
    c = im.crop(box)
    c = c.resize((c.width // 2, c.height // 2))
    out = D / f'images/p{p}{"u" if tier == "上" else "d"}.jpg'
    c.save(out, quality=82)
    return out.name


if __name__ == '__main__':
    seen = set()
    for f in sorted((D / 'src').glob('raw*.txt')):
        cur = None
        for line in f.read_text(encoding='utf-8').split('\n'):
            m = re.match(r'\[p(\d+)(上|下)\]', line)
            if m:
                cur = (int(m[1]), m[2]); continue
            if line.startswith('［図') and cur not in seen:
                seen.add(cur); print(cut(*cur), line)
