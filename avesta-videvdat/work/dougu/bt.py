# bt.py pre n first last [leafcrop]: 底本読み取りと照合し、転写案と要確認一覧を作る
import ctypes,json,sys,re,numpy as np
from vote import titus,S,tok
def run(pre,n,a,z,skip0=False,TT=None):
    R=json.load(open(S+pre+'_vote.json')); o=lambda k:(int(k[0]),k[1],int(k[2])); a,z=o(a.split(':')),o(z.split(':')); R=[r for r in R if a<=o(r)<=z]
    X=[];P=[]
    for r in R:
        for c in tok(re.sub(r'au\?','å',r[3].replace('ii?','ii'))):
            if c in ' .?°':continue
            X.append(c);P.append(tuple(r[:3]))
    Y=[];Q=[];W=[];w=-1
    fixed=TT is not None; TT=TT if fixed else titus(n)
    if skip0 and not fixed: TT=[t for t in TT if t[0]!='0' and not (t[0]==TT[-1][0] and 'yaθā' in t[1][:260] and 'vairiiō' in t[1])]
    words=[]
    for k,t in TT:
        for v in t.split('/'):
            first=True
            for wd in v.split():
                wd=wd.strip('.,:'); 
                if not wd: continue
                words.append([k,first,wd,len(Y)]); first=False
                for c in tok(wd.replace('.','')): Y.append(c)
                words[-1].append(len(Y))
    V={c:i for i,c in enumerate(sorted(set(X+Y)))}; lib=ctypes.CDLL(S+'al.so'); mp=[-1]*len(X); i0=j0=0; IP=ctypes.POINTER(ctypes.c_int)
    while i0<len(X):
        N=min(1400,len(X)-i0); last=i0+N==len(X); M=min(9000,len(Y)-j0); x=np.array([V[c] for c in X[i0:i0+N]],np.int32); y=np.array([V[c] for c in Y[j0:j0+M]],np.int32); u=np.array([c=='#' for c in X[i0:i0+N]],np.int32); m=np.zeros(N,np.int32)
        g=lambda q:q.ctypes.data_as(IP)
        lib.al(N,M,g(x),g(y),g(u),g(m),0 if last else 1)
        lim=N if last else 1000
        if not last:
            while lim>1 and not(m[lim-1]>=0 and x[lim-1]==y[m[lim-1]] and m[lim-2]==m[lim-1]-1 and x[lim-2]==y[m[lim-2]]): lim-=1
        for t in range(lim):
            if m[t]>=0: mp[i0+t]=j0+int(m[t])
        j0+=int(max([v for v in m[:lim]]+[-1]))+1; i0+=lim
    inv={v:i for i,v in enumerate(mp) if v>=0}
    return X,P,Y,words,mp,inv
if __name__=='__main__':
    pre,n,a,z=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]
    X,P,Y,words,mp,inv=run(pre,n,a,z)
    st=[]
    for k,f,w,s,e in words:
        ok=sum(1 for j in range(s,e) if j in inv and X[inv[j]]==Y[j]); st.append(ok/(e-s))
    sup=[v<.45 for v in st]
    # 連続2語未満の補いは要確認へ
    out={};unc=[];cur=None
    for i,(k,f,w,s,e) in enumerate(words):
        run2=sup[i] and ((i and sup[i-1]) or (i+1<len(sup) and sup[i+1]))
        t=w
        if not run2:
            for j in range(s,e):
                if not(j in inv and X[inv[j]]==Y[j]):
                    near=[inv[q] for q in range(max(0,j-6),j+7) if q in inv]; p=P[near[len(near)//2]] if near else None
                    x=''.join(X[inv[q]] if q in inv else '_' for q in range(s,e)); unc.append((k,w,x,p)); break
        o=out.setdefault(k,[]); 
        if f or not o: o.append('')
        if run2!=bool(cur):
            if run2: t='⟨'+t
            else:
                # close before
                L=out[k] if len(out[k])>1 or out[k][0] else out[list(out)[-2]]; q=-1
                while not L[q]: q-=1
                L[q]=L[q].rstrip()+'⟩'+(' ' if L[q].endswith(' ') else '')
            cur=run2
        o[-1]+=t+' '
    out={k:'\n'.join(x.strip() for x in v) for k,v in out.items()}
    if cur: out[k]+='⟩'
    ext=[i for i,v in enumerate(mp) if v<0 and X[i]!='#']
    json.dump(dict(out=out,unc=unc),open(S+f'vd{n}_t.json','w'),ensure_ascii=False,indent=0)
    for k,v in out.items(): print(f'[{k}]',v.replace('\n',' / '))
    print('要確認',len(unc)); 
    for q in unc: print(*q)
    g=[]
    for i in ext:
        if g and g[-1][-1]==i-1: g[-1].append(i)
        else: g.append([i])
    print('読み取り側の余り',[(''.join(X[max(0,q[0]-5):q[0]])+'['+''.join(X[i] for i in q)+']',P[q[0]][0]+P[q[0]][1]+P[q[0]][2]) for q in g if len(q)>1 or X[q[0]] not in 'uinə'])
