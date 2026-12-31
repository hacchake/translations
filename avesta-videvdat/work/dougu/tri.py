# tri.py pre n first last : 三者照合。本文案(vd{n}_t.json)、補い一覧、要確認語を出す
import sys,re,json,html,runpy
from bt import run
from vote import tok,S,titus
src=open('/home/user/translations/avesta-yasht/work/collate.py',encoding='utf-8').read(); ns={}; exec(src[src.index('def coarse(t):'):src.index("if sys.argv[1]=='av':")],{'unicodedata':__import__('unicodedata'),'re':re},ns); coarse=ns['coarse']
from avload import avsec
def av(n,last): return {k:coarse(v) for k,v in avsec(n,last).items()}
def main(pre,n,a,z):
    X,P,Y,words,mp,inv=run(pre,n,a,z); st=[]
    for k,f,w,s,e in words: st.append(sum(1 for j in range(s,e) if j in inv and X[inv[j]]==Y[j])/(e-s))
    sup=[v<.45 for v in st]; A=av(n,int(words[-1][0])); W=len(words); full=''.join(A.values())
    R=[sup[i] and ((i and sup[i-1]) or (i+1<W and sup[i+1])) for i in range(W)]
    # 補い区間：略号(…°nī°…)の読み取りがない、または短い区間は疑わしい
    spans=[];i=0
    while i<W:
        if R[i]:
            j=i
            while j<W and R[j]: j+=1
            b=max([inv[q] for q in range(max(0,words[i][3]-60),words[i][3]) if q in inv]+[-1]); c=min([inv[q] for q in range(words[j-1][4],words[j-1][4]+60) if q in inv]+[len(X)])
            g=''.join(X[b+1:c]); spans.append((i,j,g,P[max(b,0)]))
            if j-i<4 and not re.search('n?i',g) and not words[i][2]=='gaēθanąm':
                for q in range(i,j): R[q]=False
            i=j
        else: i+=1
    unc=[];out={};cur=False;last=None
    for i,(k,f,w,s,e) in enumerate(words):
        t=w
        if not R[i] and st[i]<1:
            near=[inv[q] for q in range(max(0,s-6),e+6) if q in inv]; p=P[near[len(near)//2]] if near else None
            hit=[inv[q] for q in range(s,e) if q in inv]; x=''.join(X[min(hit):max(hit)+1]) if hit else ''
            cx,cw=coarse(x),coarse(w.replace('^','')); sec=A.get(int(k) if k.isdigit() else -1,'')
            prev=coarse(words[i-1][2])[-3:] if i else ''
            inx=len(cx)>3 and (prev+cx in full) and not (prev+cw in full); inw=(prev+cw in sec) or (len(cw)>4 and cw in full)
            clean='#' not in x and len(tok(x))==len(tok(w.replace('.','')))
            conf={('z','n'),('s','u'),('ŋ','u'),('ŋ','i'),('ē','e'),('y','c'),('y','n'),('a','i'),('a','u'),('ā','i'),('s','d'),('h','p'),('d','b'),('o','n'),('t','š'),('θ','n'),('g','ə'),('f','k'),('š','u'),('k','i'),('m','ə̄'),('s','š'),('t','u'),('t̰','ē'),('u','n'),('c','n'),('x','n'),('v','n'),('v','u'),('p','c'),('p','i'),('n','c'),('k','u'),('s','b'),('u','s'),('g','c'),('δ','i'),('b','i'),('γ','u'),('xᵛ','n')}
            tx,tw=tok(x),tok(w.replace('.',''))
            if len(tx)==len(tw) and all(p1==q1 or q1=='#' or (p1,q1) in conf for p1,q1 in zip(tw,tx)): 
                o=out.setdefault(k,[]) ; inx=False; inw=True; clean=False; x='~'
            if inx or '^' in w or not inw or (clean and sum(p1!=q1 for p1,q1 in zip(tok(x),tok(w.replace('.',''))))==1 and not re.search('ąθk|gum|iauh',x)): unc.append(('★' if inx else ('^' if '^' in w else ('?' if not inw else '-')),k,w,x,p))
        o=out.setdefault(k,[])
        if f or not o: o.append('')
        if R[i]!=cur:
            if R[i]: t='⟨'+t
            else:
                L=out[last]; q=-1
                while not L[q]: q-=1
                L[q]=L[q].rstrip()+'⟩ '
            cur=R[i]
        o[-1]+=t+' '; last=k
    out={k:'\n'.join(x.strip() for x in v) for k,v in out.items()}
    if cur: out[last]+='⟩'
    json.dump(dict(out=out,unc=unc),open(S+f'vd{n}_t.json','w'),ensure_ascii=False,indent=0)
    from collections import defaultdict
    D=defaultdict(list)
    for i,j,g,p in spans: D[(' '.join(w[2] for w in words[i:j])[:46],words[j-1][2],R[i],)].append(words[i][0]+'<'+g[:14]+'>')
    print('補い'); [print(' ',k,len(v),v[:6]) for k,v in D.items()]
    print('要確認',len(unc)); [print(u[0],u[1],u[2],u[3],':'.join(u[4]) if u[4] else '') for u in unc]
    ext=[i for i,v in enumerate(mp) if v<0 and X[i]!='#']; g=[]
    for i in ext:
        if g and g[-1][-1]==i-1: g[-1].append(i)
        else: g.append([i])
    print('余り',[(''.join(X[max(0,q[0]-5):q[0]])+'['+''.join(X[i] for i in q)+']'+''.join(X[q[-1]+1:q[-1]+4]),':'.join(P[q[0]])) for q in g if (len(q)>1 or X[q[0]] not in 'uinə') and ''.join(X[i] for i in q) not in('gum','gun')])
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4])
