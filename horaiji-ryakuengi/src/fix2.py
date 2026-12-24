# 段落をまたぐ「」『』を、段落ごとに閉じ、つぎの段落で開きなおす
import re
from pathlib import Path
R=Path(__file__).parent.parent
C={'「':'」','『':'』'}
import sys
for n in map(int,sys.argv[1:]):
    st=[]
    for f in sorted((R/f'part{n}').glob('t?.txt')):
        s=f.read_text(encoding='utf-8')
        def g(m):
            global st
            b=m[2]; pre=''.join(st)
            for ch in b:
                if ch in C: st.append(ch)
                elif ch in '」』':
                    assert st and C[st[-1]]==ch,(n,b[:60],st,ch); st.pop()
            return m[1]+pre+b+''.join(C[x] for x in reversed(st))+m[3]
        s=re.sub(r'(==訳\n)(.*?)(\n==解)',g,s,flags=re.S); f.write_text(s,encoding='utf-8',newline='\n')
    print(n,'残り',st)
