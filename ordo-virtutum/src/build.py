"""units.txt・head.md・kaisetsu.txt・tail.md から note 用原稿と底本テキストを作る"""
import re
from pathlib import Path
H=Path(__file__).resolve().parent; O=H.parent
rd=lambda n:(H/n).read_text(encoding='utf-8')
k={int(m[1]):m[2].strip() for m in re.finditer(r'^@(\d+)\n(.*?)(?=^@|\Z)',rd('kaisetsu.txt'),re.S|re.M)}
out=[rd('head.md').strip()]; src=['Ordo Virtutum','底本: J. B. Pitra, Analecta sacra VIII, Monte Cassino 1882, pp. 457-465 (no. LXIX). Public domain.','']
s=n=0; prev=False
def close():
    if s: out.append(f'### 解説　場面{s}\n\n{k[s]}')
for b in re.split(r'^(?=@[SU] )',rd('units.txt'),flags=re.M):
    if not b.strip(): continue
    if b[1]=='S':
        close(); s+=1; prev=False
        out+=['---','## '+b[3:].strip()]; continue
    n+=1; h,rest=b[3:].split('\n',1); ja,la=h.split('|')
    note=''
    if '\n@N ' in rest: rest,note=rest.split('\n@N ')
    l,j=[x.strip() for x in rest.split('\n=\n')]
    if prev: out.append('---')
    prev=True
    out+=[f'### 発話{n}　{ja}（{la}）',l,j]
    if note: out.append('（注：'+note.strip()+'）')
    src+=[f'[{n}] {la}',l,'']
close(); out+=['---',rd('tail.md').strip()]
(O/'ordo-virtutum-note.md').write_text('\n\n'.join(out)+'\n',encoding='utf-8',newline='\n')
(O/'ordo-virtutum-source.txt').write_text('\n'.join(src),encoding='utf-8',newline='\n')
print(s,'場面',n,'発話',len(k),'解説')
