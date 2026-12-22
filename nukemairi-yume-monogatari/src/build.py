import re
from pathlib import Path
H=Path(__file__).parent; R=H.parent; rd=lambda n:(H/n).read_text(encoding='utf-8')
parts=dict(l.split('|',1) for l in rd('parts.txt').strip().split('\n')); sok=dict(l.split('|',1) for l in rd('sokatsu.txt').strip().split('\n'))
out=[rd('head.md').rstrip()+'\n']; tr=['抜參夢物語　翻刻（京都大学附属図書館所蔵 谷村文庫 1-05/ヌ/1、RB00009170、明和8年刊、4〜34コマ）','']
us=re.split(r'^@@',rd('units.txt'),flags=re.M)[1:]
for u in us:
    h,b=u.split('\n',1); n,t,k=h.split('|'); o,b=b.split('\n==訳\n'); y,e=b.split('\n==解\n')
    if n in parts: out+=['## '+parts[n]+'\n']
    out+=[f'### 段落{n}　{t}\n',o.strip()+'\n',y.strip()+'\n','### 解説\n',e.strip()+'\n','---\n']
    tr+=[f'[{n} {t}／{k}コマ]',o.strip(),'']
    if n in sok: out+=['### この部の総括\n',sok[n]+'\n','---\n']
out.append(rd('tail.md').rstrip().replace('READINGS',str(sum(u.split('\n==訳')[0].count('読み不確か') for u in us)))+'\n')
(R/'nukemairi-yume-monogatari-note.md').write_text('\n'.join(out),encoding='utf-8',newline='\n')
(R/'nukemairi-yume-monogatari-transcription.txt').write_text('\n'.join(tr),encoding='utf-8',newline='\n')
a=''.join(re.sub(r'〔.*?〕|\s','',x) for x in [u.split('\n==訳\n')[0].split('\n',1)[1] for u in us]); q='\n'.join(tr).count('読み不確か')
print('単位',len(us),'原文字数',len(a),'読み不確か',q,f'{q/len(a):.2%}')
