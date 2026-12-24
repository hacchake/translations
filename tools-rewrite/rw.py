"""解説などの書き直し用。
rw.py show 記事.md        … 差し替え対象(解説・総括・まとめ・深掘り)を番号つきで、訳とともに表示
rw.py apply 記事.md 新.txt … 「@@番号」ごとの新しい文に差し替える。対象外の文が変わらないことを確かめる
rw.py stat 記事.md         … 文体を測る"""
import re,sys
from pathlib import Path
HEAD=re.compile(r'^(#{2,4}) *(.+)$',re.M)
def secs(t):
    """(見出し, 本文の始まり, 終わり, 対象か)"""
    m=list(HEAD.finditer(t)); r=[]
    for i,x in enumerate(m):
        a=x.end(); b=m[i+1].start() if i+1<len(m) else len(t)
        h=re.search(r'^---\s*$',t[a:b],re.M)
        if h: b=a+h.start()
        n=x[2]; ok=bool(re.match(r'(?:解説|注釈と解説|.*総括|全体のまとめ|まとめ|深掘り)',n)) and bool(t[a:b].strip())
        r.append((n,a,b,ok))
    return r
def stat(s):
    s=re.sub(r'\s','',s); q=[x for x in re.split('[。！？]',s) if x]
    return f'{len(s)}字 読点{100*s.count("、")/max(1,len(s)):.1f} 一文{len(s)/max(1,len(q)):.0f}'
def main():
    c,f=sys.argv[1:3]; p=Path(f); t=p.read_text(encoding='utf-8'); L=secs(t); T=[x for x in L if x[3]]
    if c=='show':
        k=0
        for n,a,b,ok in L:
            if ok: k+=1; print(f'<<{k}>> {n}\n{t[a:b].strip()}\n')
            else: print(f'## {n}\n{t[a:b].strip()}\n')
    elif c=='stat': print(f,len(T),'か所',stat(''.join(t[a:b] for _,a,b,_ in T)))
    elif c=='apply':
        new={int(x.split('\n',1)[0]):x.split('\n',1)[1].strip() for x in re.split(r'^@@',Path(sys.argv[3]).read_text(encoding='utf-8'),flags=re.M)[1:]}
        assert set(new)<=set(range(1,len(T)+1)),'番号が範囲外'
        out=t; src=[q for q in p.parent.rglob('*') if q.suffix in('.txt','.md','.py') and q!=p and q.stat().st_size<3e6 and 'transcription' not in q.name]
        body={q:q.read_text(encoding='utf-8',errors='surrogateescape') for q in src}; ch=set(); miss=0
        for k in sorted(new,reverse=True):
            n,a,b,_=T[k-1]; old=t[a:b].strip(); v=new[k]
            assert v and not re.search(r'^(#|---|@@|\d+\.)',v,re.M),(k,'使えない行頭')
            out=out[:a]+'\n\n'+v+'\n\n'+out[b:]
            hit=False
            for q in src:
                if len(old)>40 and old in body[q]: body[q]=body[q].replace(old,v); ch.add(q); hit=True
            miss+=not hit
        k0=lambda s:[(n,re.sub(r'\s','',s[a:b])) for n,a,b,ok in secs(s) if not ok]
        assert k0(out)==k0(t),'対象外の文が変わった'
        assert [x[0] for x in secs(out)]==[x[0] for x in L],'見出しが変わった'
        p.write_text(out,encoding='utf-8',newline='\n')
        for q in ch: q.write_text(body[q],encoding='utf-8',errors='surrogateescape',newline='\n')
        print('差し替え',len(new),'/',len(T),'部品も更新',len(ch),'部品に無い',miss,'|',stat(''.join(out[a:b] for _,a,b,ok in secs(out) if ok)))
main()
