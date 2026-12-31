# chk2.py n : ⟨⟩を除いた本文と底本の読み取りの過不足
import sys,json,re
from bt import run
rng={l.split()[0]:l.split()[1:] for l in open('rng.txt')}
def main(n,verbose=1):
    o=json.load(open(f'vd{n}_t.json'))['out']; TT=[];op=False
    for k,v in o.items():
        t=''
        for ch in v:
            if ch=='⟨': op=True
            elif ch=='⟩': op=False
            elif not op: t+=ch
            elif ch=='\n': t+=' '
        TT.append((k,t))
    X,P,Y,words,mp,inv=run('q',int(n),*rng[n],TT=TT)
    st=[sum(1 for j in range(s,e) if j in inv and X[inv[j]]==Y[j])/(e-s) for k,f,w,s,e in words]
    i=0;res=[]
    while i<len(words):
        if st[i]<.45:
            j=i
            while j<len(words) and st[j]<.45: j+=1
            b=max([inv[q] for q in range(max(0,words[i][3]-60),words[i][3]) if q in inv]+[-1]); c=min([inv[q] for q in range(words[j-1][4],min(len(Y),words[j-1][4]+60)) if q in inv]+[len(X)])
            res.append(('不足',words[i][0],' '.join(w[2] for w in words[i:j]),''.join(X[b+1:c]),':'.join(P[max(b,0)])))
            i=j
        else: i+=1
    g=[]
    for q,v in enumerate(mp):
        if v<0 and X[q]!='#':
            if g and q-g[-1][-1]<=2: g[-1].append(q)
            else: g.append([q])
    for q in g:
        t=''.join(X[q[0]:q[-1]+1])
        if len(q)>5 and not re.fullmatch(r'[#iunəm]*(ni|ī)?[#iunsrhbkə̄]*',t): 
            nb=[mp[z] for z in range(max(0,q[0]-8),q[0]) if mp[z]>=0]; sec=next((w[0] for w in words if nb and w[3]<=nb[-1]<w[4]),'?')
            res.append(('余り',sec,t,'',':'.join(P[q[0]])))
    for r in res: print(n,*r)
for n in sys.argv[1:]: main(n)
