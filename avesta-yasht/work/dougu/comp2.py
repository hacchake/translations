import sys,pickle; sys.path.insert(0,'/tmp/claude-0/s/791622158720/scratchpad/ocr')
from seg import *
from concurrent.futures import ProcessPoolExecutor
def proc(a):
    n=load(a); f,lo,hi,s=rule(n)
    U=2; TH=int(__import__('os').environ.get('TH','165')); big=cv2.resize(n.astype(np.float32),None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
    b=(big<TH).astype(np.uint8); H,W=b.shape
    nc,lab,st,ce=cv2.connectedComponentsWithStats(b,connectivity=8)
    out=[]
    for col in (0,1):
        ids=[]
        for i in range(1,nc):
            x,y,w,h,ar=st[i]; cx,cy=ce[i]/U
            if ar<30 or cy<lo-25 or cy>hi+15 or h>170: continue
            r=float(f(cy)); 
            if abs(cx-r)<9 and w<16*U: continue
            if (cx<r)!=(col==0) or cx<150 or cx>1790: continue
            if abs(cx-r)>790: continue
            ids.append(i)
        if not ids: continue
        P=ce[ids]/U; ar=st[ids,4].astype(float)
        best=None
        for k in np.arange(-.05,.0501,.0025):
            y=P[:,1]-k*(P[:,0]-900); h=np.histogram(y,bins=np.arange(0,2600,2),weights=ar)[0]; v=gf(h,3); sc=(v**2).sum()
            if best is None or sc>best[0]: best=(sc,k,v)
        _,k,v=best; pk,_=find_peaks(v,distance=19,prominence=v.max()*.12); ly=pk*2+1
        y=P[:,1]-k*(P[:,0]-900)
        for i,yy in zip(ids,y):
            L=int(np.argmin(abs(ly-yy))); x0,y0,w,h,A=st[i]
            m=(lab[y0:y0+h,x0:x0+w]==i)
            out.append(dict(p=a,c=col,l=L,ly=int(ly[L]),x=x0/U,y=(y0/U)-k*((x0+w/2)/U-900)-ly[L],w=w/U,h=h/U,a=A/4,m=np.packbits(m),sh=m.shape,ox=x0,oy=y0))
    return a,(lo,hi),out
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        R=list(ex.map(proc,map(int,sys.argv[1:])))
    pickle.dump(R,open(__import__('os').environ['OUT'],'wb'))
    for a,lh,o in R:
        print(a,lh,len(o),[len({q['l'] for q in o if q['c']==c}) for c in(0,1)],[sorted({q['ly'] for q in o if q['c']==c})[:30] for c in(0,)])
