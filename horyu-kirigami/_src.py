"""src/raw*.txt（ページの印つきの翻刻）から src/本文N.txt（¶で段落を分けたもの）を作る。
図の行とページの印は除く。行末が「、」のときは、次の行とつなぐ。"""
import pathlib, re
D = pathlib.Path(__file__).parent
# 各回の始まりの文字列
CUT = ['○法流伝授切紙類集　第一', '○西大寺流走人盗賊足留', '○法流伝授切紙類集　第二', '○朝暮例時次第', '○法流伝授切紙類集　第三', '○法流伝授切紙類集　第四']
lines = []
for f in sorted((D / 'src').glob('raw*.txt')):
    for l in f.read_text(encoding='utf-8').split('\n'):
        if not l.strip() or re.match(r'\[p\d+[上下]\]', l) or l.startswith('［図'):
            continue
        if lines and lines[-1].endswith(('、', '口ヘ')):
            lines[-1] += l
        else:
            lines.append(l)
text = '¶'.join(lines)
pos = [text.index(c) for c in CUT] + [len(text)]
for i in range(len(CUT)):
    part = text[pos[i]:pos[i + 1]].strip('¶')
    if i + 1 < len(CUT) or len(part) > 0:
        (D / f'src/本文{i + 1}.txt').write_text(part + '\n', encoding='utf-8', newline='\n')
        print(i + 1, len(part))
