"""fr.txt・ja.txt・head.md・kaisetsu.txt・tail.md から note 用原稿と底本テキストを作る"""
import re
from pathlib import Path
H=Path(__file__).resolve().parent; O=H.parent
rd=lambda n:(H/n).read_text(encoding='utf-8')
F=[x.strip() for x in rd('fr.txt').split('\n\n') if x.strip()]; J=[x.strip() for x in rd('ja.txt').split('==')]
assert len(F)==len(J)==25
k=[x.strip() for x in re.split(r'^@\d+\n',rd('kaisetsu.txt'),flags=re.M)[1:]]
SC=[(1,5,'場面1　みなしごと伯母と先生'),(6,10,'場面2　真夜中のミサへ'),(11,16,'場面3　教会の玄関で眠る子ども'),(17,25,'場面4　鞭の約束と、翌朝の奇跡')]
out=[rd('head.md').strip()]; src=['François Coppée, Les Sabots du petit Wolff. Conte de Noël','底本: Œuvres complètes de François Coppée, Prose, t. III, Paris, L. Hébert, 1890, pp. 215-223. Public domain.','']
for (a,b,t),c in zip(SC,k):
    out+=['---','## '+t]
    for n in range(a,b+1):
        if n>a: out.append('---')
        out+=[f'### 段落{n}',F[n-1],J[n-1]]; src+=[f'[{n}]',F[n-1],'']
    out.append(f'### 解説　{t.split("　")[0]}\n\n{c}')
out+=['---',rd('tail.md').strip()]
(O/'coppee-sabots-petit-wolff-note.md').write_text('\n\n'.join(out)+'\n',encoding='utf-8',newline='\n')
(O/'coppee-sabots-petit-wolff-source.txt').write_text('\n'.join(src),encoding='utf-8',newline='\n')
