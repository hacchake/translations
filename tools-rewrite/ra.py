"""記事全体(はじめに・人物欄・現代語訳・解説など)の書き直し用。翻刻と書誌は変えない。
旧版(やさしい文体)の 記事.md と部品は残し、新しい版は 記事-otona.md に書く。無ければ旧版から作る。
ra.py show 記事.md [訳だけ]   … <<番号>> つきで表示。原＝翻刻(参考)。読点は省いて表示する
ra.py apply 記事.md 新.txt    … 「@@番号」ごとに差し替え。「@@題」の次の行は記事の題名、「@@H」の下は「旧題=>新題」を1行ずつ
ra.py stat 記事.md"""
import re,sys
from pathlib import Path
HEAD=re.compile(r'^(#{2,4}) *(.+)$',re.M)
KA=re.compile(r'(?:解説|注釈と解説|.*総括|全体のまとめ|まとめ|深掘り|はじめに|.*登場人物)')
KEEP=re.compile(r'書誌|目次|関連する投稿')
sq=lambda s:re.sub(r'\s','',s)
def load(p):
    """翻刻の行の集まり"""
    S=set()
    for q in p.parent.rglob('*'):
        if q.suffix=='.txt' and ('transcription' in q.name or q.name.startswith('draft')) and q.stat().st_size<3e6:
            S|={sq(l) for l in q.read_text(encoding='utf-8',errors='replace').splitlines() if len(sq(l))>=2}
    return S
def units(t,S):
    """(種類, 見出し, a, b) を順に。種類 K=解説など T=訳 O=翻刻ほか"""
    m=list(HEAD.finditer(t)); R=[]
    if m: R.append(('O','(題)',0,m[0].start()))
    for i,x in enumerate(m):
        a=x.end(); b=m[i+1].start() if i+1<len(m) else len(t); n=x[2]
        if KEEP.match(n): R.append(('O',n,a,b)); continue
        h=re.search(r'^---\s*$',t[a:b],re.M)
        e=a+h.start() if h else b
        if KA.match(n):
            s=t[a:e]
            if s.strip():
                a2=a+len(s)-len(s.lstrip()); R.append(('K',n,a2,a2+len(s.strip())))
            continue
        B=[(a+y.start(),a+y.end()) for y in re.finditer(r'(?:^(?!---\s*$).*\S.*(?:\n|\Z))+',t[a:e],re.M)]
        kind=[]; seen=False
        for j,(p,q) in enumerate(B):
            s=t[p:q].strip(); L=[sq(l) for l in s.splitlines()]
            if s.startswith(('（図版','（図：')) or re.match(r'〔(?:この段|この部|読み)',s): kind.append('O')
            else:
                hit=sum(l in S for l in L)/len(L)
                if hit>=0.5 or (not seen and hit==0 and not S): kind.append('G'); seen=True
                else: kind.append('T')
        if 'T' in kind and 'G' not in kind and kind.count('T')>=2: kind[kind.index('T')]='G?'
        j=0
        while j<len(B):
            k=j
            while k+1<len(B) and kind[k+1]==kind[j]: k+=1
            p=B[j][0]; q=B[k][1]; s=t[p:q]; q=p+len(s.rstrip())
            R.append((kind[j],n,p,q)); j=k+1
    return R
def stat(s):
    s=sq(s); q=[x for x in re.split('[。！？]',s) if x]
    return f'{len(s)}字 読点{100*s.count("、")/max(1,len(s)):.1f} 一文{len(s)/max(1,len(q)):.0f}'
def main():
    c,f=sys.argv[1:3]; p0=Path(f); p=p0 if p0.stem.endswith('-otona') else p0.with_name(p0.stem+'-otona.md'); t=(p if p.exists() else p0).read_text(encoding='utf-8'); S=load(p); U=units(t,S); E=[u for u in U if u[0] in 'KT']
    if c=='show':
        k=0; last=None
        for y,n,a,b in U:
            if n!=last or y=='K': print('##',n); last=n
            s=t[a:b].strip(); s=re.sub(r'\n{2,}','\n',s)
            if y in 'KT':
                k+=1
                if y=='K' and len(sys.argv)>3 and not re.match('はじめに|.*登場人物',n): print(f'<<{k}>> (済)'); continue
                print(f'<<{k}>>',s.replace('、',''))
            elif y[0]=='G': print('原'+y[1:]+'：'+s.replace('\n',''))
            elif n!='(題)' and KEEP.match(n): pass
            else: print('他：'+s[:200])
    elif c=='stat':
        for y,z in (('K','解説など'),('T','訳')): print(p.stem[-12:],z,sum(u[0]==y for u in E),stat(''.join(t[a:b] for q,_,a,b in E if q==y)))
        print('翻刻の判定が怪しい所',[u[1] for u in U if u[0]=='G?'][:9])
    elif c=='apply':
        raw=Path(sys.argv[3]).read_text(encoding='utf-8'); new={}; H=[]; ti=None
        for x in re.split(r'^@@',raw,flags=re.M)[1:]:
            k,v=x.split('\n',1)
            if k.strip()=='H': H=[l.split('=>') for l in v.strip().splitlines()]
            elif k.strip()=='題': ti=v.strip()
            else: assert int(k) not in new,k; new[int(k)]=v.strip()
        assert set(new)<=set(range(1,len(E)+1)),'番号が範囲外'
        out=t
        for k in sorted(new,reverse=True):
            y,n,a,b=E[k-1]; old=t[a:b]; v=new[k]
            assert v and not re.search(r'^(#|---|@@|==|\d+\.)',v,re.M),(k,'使えない行頭')
            if y=='T':
                z=re.search(r'〔この段の[^〕]*〕',old)
                if z and '〔この段の' not in v: v+='\n'+re.sub('、','',z[0])
                for r,z in ((r'〔[^〕]*〕','注記'),(r'\d{3,4}年','年')):
                    o=re.findall(r,old); w=re.findall(r,v)
                    if len(o)!=len(w): print('  注意',k,n,z,o,'→',w)
            for l,r in ('（）','「」','『』','〔〕'):
                if v.count(l)!=v.count(r): print('  注意 括弧',k,n,l)
            out=out[:a]+v+out[b:]
        pos=0
        for y,n,x,z in U:  # 対象外の文が、すべて元の順のまま残っているか
            if y in 'KT': continue
            i=out.find(t[x:z],pos); assert i>=0,('翻刻・書誌など対象外の文が変わった',n); pos=i+len(t[x:z])
        hm=[]
        for o,w in H:
            o=o.strip(); w=w.strip()
            out,c1=re.subn(r'(?m)^(#+ .*?)'+re.escape(o)+'$',lambda m:m[1]+w,out)
            if not c1: hm.append(o)
        # 図版の説明は、助詞の後の刻みすぎた読点だけを取る
        out=re.sub(r'(?m)^（図版：.*$',lambda m:re.sub('(?<=[のはがにをで])、','',m[0]),out)
        if ti: out=ti+out[out.index('\n'):]
        p.write_text(out,encoding='utf-8',newline='\n')
        print('差し替え',len(new),'/',len(E),'題',len(H)-len(hm),'題が無い',hm,'→',p)
        sys.argv=['',"stat",f]; main()
if __name__=="__main__": main()
