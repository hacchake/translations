"""標準入力の [コマ右/左] 区画で draft の同じ区画を差し替え、二度読みの記録に足す。
使い方: py kae.py a|b < 新しい読み   （画像を開いて照合した半丁だけに使うこと）"""
import re, sys, pathlib
d = pathlib.Path(__file__).parent; kan = sys.argv[1]
f = d / f'draft-{kan}.txt'; s = f.read_bytes().decode('utf8').replace('\r\n', '\n')
new = sys.stdin.buffer.read().decode('utf8').replace('\r\n', '\n')
rec = d / 'nidoyomi.txt'; log = rec.read_text('utf8') if rec.exists() else '# 画像を開いて照合した半丁（二度読み済み）\n'
for m in re.finditer(r'^\[(\d+[右左])\]\n(.*?)(?=^\[|\Z)', new, re.S | re.M):
    k, body = m[1], m[2].rstrip('\n') + '\n'
    pat = re.compile(r'^\[' + k + r'\]\n(.*?)(?=^\[|\Z)', re.S | re.M)
    old = pat.findall(s)
    if len(old) != 1: sys.exit(f'{k}: 区画が{len(old)}個')
    s = pat.sub(lambda _: f'[{k}]\n{body}', s)
    print(k, '〔?〕', old[0].count('〔?'), '→', body.count('〔?'))
    if f'{kan}{k}\n' not in log: log += f'{kan}{k}\n'
f.write_bytes(s.encode('utf8')); rec.write_bytes(log.encode('utf8'))
