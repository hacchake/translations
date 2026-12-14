# 訳文ファイル（yaku/NN_*.md）と翻刻（draft/honkoku.txt）から、原文・現代語訳・補足を交互に並べた原稿を作る
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
hon = (root/'draft'/'honkoku.txt').read_text(encoding='utf-8').splitlines()
frames, cur = [], None
for ln in hon:
    m = re.match(r'^【(\d+(?:右|左)?)[^】]*】', ln)
    if m:
        cur = [m.group(1), []]; frames.append(cur); continue
    if cur is None or ln.startswith('#'): continue
    cur[1].append(ln)
idx = {f[0]: i for i, f in enumerate(frames)}
used = set()

def genbun(a, b):
    out = []
    for i in range(idx[a], idx[b]+1):
        if i in used: continue
        used.add(i)
        lab, body = frames[i]
        lines = [l for l in body if l.strip()]
        lines = [l for l in lines if not re.match(r'^（.*(続く|→|行を改め|要再確認|ほぼ読めていない).*）$', l)]
        if not lines or all(l.startswith('（白紙') for l in lines): continue
        out.append(f'〔{lab}〕')
        out += lines
    return out

def build(src):
    text = src.read_text(encoding='utf-8')
    parts = re.split(r'^@@ ', text, flags=re.M)[1:]
    md = []
    for p in parts:
        head, body = p.split('\n', 1)
        rng, title = head.split(' ', 1)
        a, b = rng.split('-')
        yaku, _, hosoku = body.partition('%% 補足')
        md.append(f'## {title.strip()}\n')
        g = genbun(a, b)
        if g:
            md.append('### 原文\n')
            md.append('\n\n'.join(g) + '\n')
        md.append('### 現代語訳\n')
        md.append(yaku.strip() + '\n')
        if hosoku.strip():
            md.append('### 補足\n')
            md.append(hosoku.strip() + '\n')
    return '\n'.join(md)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        src = pathlib.Path(f)
        out = root/'build'/(src.stem + '.md')
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(src), encoding='utf-8')
        print(out, out.stat().st_size)
