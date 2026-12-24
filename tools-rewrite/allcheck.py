"""新版 -otona.md 全体の点検。旧版と翻刻・書誌が同じか、記法・字数・文体の目安を見る。引数で分担: allcheck.py 番号 分割数"""
import re,sys,subprocess
from pathlib import Path
sys.path.insert(0,'tools-rewrite'); import ra
i,n=map(int,sys.argv[1:3])
F=sorted(p for p in Path('.').glob('*/*-otona.md'))
print('全',len(F)) if i==0 else None
for p in F[i::n]:
    o=p.with_name(p.name.replace('-otona','')); a=o.read_text(encoding='utf-8'); b=p.read_text(encoding='utf-8'); S=ra.load(p); bad=[]
    # 翻刻: 旧版で翻刻と判った行が新版にすべてあるか
    A=[ra.sq(l) for l in a.splitlines()]; B={}
    for l in b.splitlines(): B[ra.sq(l)]=B.get(ra.sq(l),0)+1
    G=[l for l in A if l in S and len(l)>=6]; miss=[l for l in set(G) if B.get(l,0)<G.count(l)]
    if miss: bad.append(('翻刻欠',len(miss),miss[0][:40]))
    sec=lambda t:re.split(r'(?m)^#{2,4} *書誌',t,maxsplit=1)[1:] 
    if sec(a)!=sec(b): bad.append('書誌差')
    ha=re.findall(r'(?m)^(#{2,4}) ',a); hb=re.findall(r'(?m)^(#{2,4}) ',b)
    if ha!=hb: bad.append(('見出し数',len(ha),len(hb)))
    if b.lstrip().startswith('#'): bad.append('題名に#')
    if '![' in b: bad.append('画像埋込')
    if re.search(r'(?m)^\d+\. ',b): bad.append('行頭番号')
    if re.search(r'(?m)^\|',b): bad.append('表')
    if re.search(r'#\d',b): bad.append('#数字')
    if 'Muse' in b: bad.append('Muse')
    if re.search(r'(?m)^(@@|<<\d)',b): bad.append('作業記号')
    if re.findall(r'(?m)^（図[^\n]*',a)!=re.findall(r'(?m)^（図[^\n]*',b): bad.append('図版行差')
    P=re.split(r'(?m)^(#{2,4} .+)$',b)
    for h,t in zip(P[1::2],P[2::2]):
        t=re.sub(r'(?m)^（図.*$','',t); c=len(re.sub(r'\s|---','',t)); h=h.lstrip('# ')
        lo,hi=(150,350) if h.startswith('解説') else (800,1200) if h.startswith('全体のまとめ') else (500,800) if h.startswith('深掘り') and c else (0,10**9)
        if not lo<=c<=hi: bad.append((h[:14],c))
        if h.startswith(('解説','全体のまとめ','深掘り','この部')) and c:
            z=ra.sq(t); q=[x for x in re.split('[。！？]',z) if x]; r=100*z.count('、')/c; 
            if r>7.5 or c/len(q)<17: bad.append((h[:10],f'読点{r:.1f} 一文{c/len(q):.0f}'))
    U={ra.sq(t) for y,_,x,e in ra.units(a,S) if y=='K' for t in a[x:e].split('\n') if len(ra.sq(t))>=60 }
    k=sum(ra.sq(l) in U for l in b.splitlines())
    if k: bad.append(('旧文のまま',k))
    if bad: print(p.name[:-9],bad)
