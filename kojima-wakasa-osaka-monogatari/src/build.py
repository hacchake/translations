"""build.py 回: part回/ の units から原稿と翻刻を組み立てる"""
import re,sys,json
from pathlib import Path
n=sys.argv[1]; R=Path(__file__).parent.parent; H=R/f'part{n}'; rd=lambda x:(H/x).read_text(encoding='utf-8')
c=json.loads(rd('conf.json')); K=lambda x:dict(l.split('|',1) for l in rd(x).strip().split('\n'))
parts,sok,fig=K('parts.txt'),K('sokatsu.txt'),K('figs.txt')
bib=(R/'src'/'biblio-common.md').read_text(encoding='utf-8')
figs='底本の画像から計%d点（%sコマ）。'%(len(fig),'、'.join(str(int(re.search(r'c(\d+)-',v)[1])) for v in fig.values()))
for k,v in {'RANGE':c['range'],'FIGS':figs,'NOTE':c['note'],'CHECK':c['check'],'TAGS':c['tags']}.items(): bib=bib.replace(f'@@{k}@@',v)
out=[rd('head.md').rstrip()+'\n']; tr=[f'幸島若狭大坂物語の翻刻（国立公文書館所蔵 218-0038-0093、{c["koma"]}）','']
us=re.split(r'^@@',rd('units.txt'),flags=re.M)[1:]; allo=''
for u in us:
    h,b=u.split('\n',1); i,t,k=h.split('|'); o,b=b.split('\n==訳\n'); y,e=b.split('\n==解\n'); allo+=o
    q=o.count('読み不確か')
    if q: y=y.strip()+f'\n〔この段の原文には、読みの確かでない所が{q}か所ある〕'
    if i in parts: out+=['## '+parts[i]+'\n']
    if i in fig: cap,f=fig[i].split('|'); out+=[f'（図版：{cap}。国立公文書館所蔵。画像ファイル kojima-{f}.jpg）\n']
    out+=[f'### 段落{i}　{t}\n',o.strip()+'\n',y.strip()+'\n','### 解説\n',e.strip()+'\n','---\n']
    tr+=[f'[{i} {t}／{k}コマ]',o.strip(),'']
    if i in sok: out+=['### この部の総括\n',sok[i]+'\n','---\n']
q=allo.count('読み不確か'); a=len(re.sub(r'〔.*?〕|\s','',allo)); assert q,'読み不確か0件の時は書誌の文を変える'
out.append(rd('tail0.md').rstrip()+'\n\n'+bib.strip()+'\n')
s='\n'.join(out).replace('@@Q@@',str(q)).replace('@@P@@',f'{q/a:.2%}'.replace('%','パーセント')); assert '@@' not in s
(R/'kojima-wakasa-osaka-monogatari-note.md').write_text(s,encoding='utf-8',newline='\n')
(R/'kojima-wakasa-osaka-monogatari-transcription.txt').write_text('\n'.join(tr),encoding='utf-8',newline='\n')
print('単位',len(us),'原文字数',a,'読み不確か',q,f'{q/a:.2%}','字数',len(re.sub(r'\s','',s)))
m=s.split('## 全体のまとめ')[1].split('## 書誌')[0]
print([(x[:6].strip(),len(re.sub(r'\s','',x))) for x in re.split(r'^### ',m,flags=re.M)])
for f in fig.values():
    if not (R/'images'/f"kojima-{f.split('|')[1]}.jpg").exists(): print('図版なし',f)
