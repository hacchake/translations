import sys,json
from pathlib import Path
R=Path(__file__).parent.parent
F=json.loads(sys.stdin.read())
bad=0
for f,L in F.items():
    p=R/f; s=p.read_text(encoding='utf-8')
    for a,b in L:
        if s.count(a)!=1: print('不一致',f,s.count(a),a); bad=1; continue
        s=s.replace(a,b)
    p.write_text(s,encoding='utf-8',newline='\n')
print('済',bad)
