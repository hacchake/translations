"""draft の {{冒頭句}} を、src の該当箇所（次の {{}} の直前まで）の原文引用に置きかえる"""
import pathlib, re, sys
n = sys.argv[1]
src = next(pathlib.Path('src').glob(f'{n}_*.txt')).read_text('utf8')
p = pathlib.Path('draft', f'{n}.md')
d = p.read_text('utf8')
ms = re.findall(r'\{\{(.+?)\}\}', d)
pos, at = [], 0
for m in ms:
    i = src.find(m, at)
    assert i >= 0, m
    pos.append(i); at = i + len(m)
pos.append(len(src))
for k, m in enumerate(ms):
    seg = src[pos[k]:pos[k + 1]].strip()
    q = '\n>\n'.join('> ' + l.strip() for l in seg.split('\n') if l.strip())
    d = d.replace('{{' + m + '}}', f'**原文**\n\n{q}\n\n**現代語訳**', 1)
p.write_text(d, 'utf8')
print(len(ms), 'ok')
