# lc.py pre out.png p:c:l ...  行の切り出しを縦に並べる
import pickle,sys,glob,cv2,numpy as np
S='/tmp/claude-0/s/791622158720/scratchpad/'
pre,out=sys.argv[1:3]; B={}
for f in glob.glob(S+pre+'_165_*.pkl'):
    for a,lh,o in pickle.load(open(f,'rb')):
        for q in o: B.setdefault((a,'LR'[q['c']],q['l']),[]).append(q)
rows=[]
for a in sys.argv[3:]:
    p,c,l=a.split(':'); Q=B[(int(p),c,int(l))]; Q=[q for q in Q if q['a']>20]
    x0=min(q['ox'] for q in Q)//2-6; x1=max(q['ox']//2+q['w'] for q in Q)+6; y=np.median([q['oy']//2+q['h']/2 for q in Q]); y0=int(y-32);y1=int(y+34)
    im=cv2.imread(S+f'dl/v2/p/p{int(p):03d}.png',0)[max(0,y0):y1,max(0,int(x0)):int(x1)]
    im=cv2.resize(im,None,fx=1.7,fy=1.7,interpolation=cv2.INTER_CUBIC); W=np.full((im.shape[0],1340),255,np.uint8); W[:,170:170+min(1170,im.shape[1])]=im[:,:1170]
    cv2.putText(W,a,(4,60),0,.75,0,2); rows.append(W)
cv2.imwrite(out,np.vstack(rows))
