
import pickle,numpy as np,sys,cv2
S='/tmp/claude-0/s/791622158720/scratchpad/'
E=np.load(S+'ocr/ex.npz'); lo,hi=E['lohi']; FK=E['F'].astype(np.float32)/255*(hi-lo)+lo; GK,KL=E['G'],E['L']
def feat(q):
    m=np.unpackbits(q['m'])[:q['sh'][0]*q['sh'][1]].reshape(q['sh']).astype(np.float32)
    h,w=m.shape; s=36/max(h,w); r=cv2.resize(m,(max(1,round(w*s)),max(1,round(h*s))),interpolation=cv2.INTER_AREA)
    c=np.zeros((40,40),np.float32); y=(40-r.shape[0])//2;x=(40-r.shape[1])//2; c[y:y+r.shape[0],x:x+r.shape[1]]=r
    c=cv2.GaussianBlur(c,(0,0),1.6); v=c.ravel()-c.mean(); return v/(np.linalg.norm(v)+1e-6)
R=pickle.load(open(sys.argv[1],'rb'))
def cls(Q):
    F=np.array([feat(q) for q in Q]); G=np.array([[q['h'],q['w'],q['y']] for q in Q]); s=F@FK.T
    for d,w in((0,.012),(1,.012),(2,.006)): s-=(w*np.abs(G[:,d][:,None]-GK[:,d][None])).astype(np.float32)
    top=np.argpartition(-s,7,axis=1)[:,:7]; out=[]
    for r,q in enumerate(Q):
        o=top[r][np.argsort(-s[r,top[r]])]; v={}
        for t in o: v[KL[t]]=v.get(KL[t],0)+max(0,s[r,t]-.5)
        b=sorted(v.items(),key=lambda t:-t[1]); sc=s[r,o[0]]; m=b[0][1]/(sum(v.values())+1e-9)
        if q['w']<8 and q['h']<8: out.append('.' if q['y']>-7 and q['a']>5 else ''); continue
        if q['h']<8: out.append(''); continue
        out.append(('#' if sc<.6 else b[0][0]+('?' if sc<.75 or m<.7 else '')))
    return out
for a,lh,o in R:
    Q=[q for q in o if q['ly']<=lh[1]+12]; W=cls(Q) if len(Q)>3 else ['']*len(Q)
    for c in(0,1):
        for l in sorted({q['l'] for q in Q if q['c']==c}):
            k=[i for i,q in enumerate(Q) if q['c']==c and q['l']==l]; k.sort(key=lambda i:-(Q[i]['x']+Q[i]['w'])+(2 if Q[i]['w']>30 else 0)); t='';prev=None
            for i in k:
                if not W[i]: continue
                e=Q[i]['x']+Q[i]['w']
                if prev is not None and W[i]!='.' and prev-e>9: t+=' '
                t+=W[i]; prev=Q[i]['x'] if not(Q[i]['w']>42 and W[i][0] in 'bd') else e-28
            print(a,'LR'[c],l,t)
