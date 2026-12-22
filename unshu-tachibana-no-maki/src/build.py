import re
from pathlib import Path
H=Path(__file__).parent; R=H.parent; rd=lambda n:(H/n).read_text(encoding='utf-8')
parts=dict(l.split('|',1) for l in rd('parts.txt').strip().split('\n')); sok=dict(l.split('|',1) for l in rd('sokatsu.txt').strip().split('\n'))
fig=dict(l.split('|',1) for l in rd('figs.txt').strip().split('\n'))
out=[rd('head.md').rstrip()+'\n']; tr=['雲州橘巻（雲刕橘巻）　翻刻（島根大学附属図書館所蔵 桑原文庫、資料番号1427883、2コマ左〜31コマ右）','']
us=re.split(r'^@@',rd('units.txt'),flags=re.M)[1:]
for u in us:
    h,b=u.split('\n',1); n,t,k=h.split('|'); o,b=b.split('\n==訳\n'); y,e=b.split('\n==解\n')
    q=o.count('読み不確か')
    if q: y=y.strip()+f'\n〔この段の原文には、読みの確かでない字が{q}か所ある〕'
    if n in parts: out+=['## '+parts[n]+'\n']
    if n in fig: c,f=fig[n].split('|'); out+=[f'（図版：{c}。『雲刕橘巻』（島根大学附属図書館所蔵）。画像ファイル unshu-tachibana-no-maki-{f}.jpg）\n']
    out+=[f'### 段落{n}　{t}\n',o.strip()+'\n',y.strip()+'\n','### 解説\n',e.strip()+'\n','---\n']
    tr+=[f'[{n} {t}／{k}コマ]',o.strip(),'']
    if n in sok: out+=['### この部の総括\n',sok[n]+'\n','---\n']
out.append(rd('tail.md').rstrip()+'\n')
(R/'unshu-tachibana-no-maki-note.md').write_text('\n'.join(out),encoding='utf-8',newline='\n')
(R/'unshu-tachibana-no-maki-transcription.txt').write_text('\n'.join(tr),encoding='utf-8',newline='\n')
a=''.join(re.sub(r'〔.*?〕|\s','',x) for x in [u.split('\n==訳\n')[0].split('\n',1)[1] for u in us]); q='\n'.join(tr).count('読み不確か')
print('単位',len(us),'原文字数',len(a),'読み不確か',q,f'{q/len(a):.2%}')
p=R/'unshu-tachibana-no-maki-note.md'; s=p.read_text(encoding='utf-8'); s=s.replace('@@Q@@',str(q)).replace('@@P@@',f'{q/len(a):.1%}'.replace('%','パーセント')); p.write_text(s,encoding='utf-8',newline='\n')
