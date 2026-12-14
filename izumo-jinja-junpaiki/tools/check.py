# 翻刻のコマのうち、どの訳ブロックにも入っていないものを列挙する
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build
for f in sorted((build.root/'yaku').glob('*.md')):
    build.build(f)
for i,(lab,body) in enumerate(build.frames):
    if i not in build.used and any(l.strip() for l in body):
        print('未使用:', lab, body[0][:30])
