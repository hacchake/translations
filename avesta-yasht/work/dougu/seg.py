import cv2,numpy as np,sys
from scipy.ndimage import gaussian_filter1d as gf
from scipy.signal import find_peaks
S='/tmp/claude-0/s/791622158720/scratchpad/'
def load(a,vol='v2'):
    g=cv2.imread(S+f'dl/{vol}/p/p{a:03d}.png',0); bg=cv2.medianBlur(cv2.resize(g,None,fx=.25,fy=.25),61); bg=cv2.resize(bg,(g.shape[1],g.shape[0]))
    n=np.clip(g/bg.astype(float)*220,0,255); 
    return n
def rule(n):
    # faint slanted vertical rule: maximise mean darkness along x=x0+k*y over y 400..1500
    d=np.clip(215-n,0,60); ys=np.arange(350,1500); best=(0,)
    for x0 in range(880,1060):
        for k in np.arange(-30,31,3):
            xs=(x0+k*(ys-925)/1150).astype(int); v=np.minimum(d[ys,xs],40); s=np.median(v)+v.mean()*.3
            if s>best[0]: best=(s,x0,k)
    s,x0,k=best; f=lambda y:x0+k*(np.asarray(y)-925)/1150
    ya=np.arange(200,2300); v=np.max([d[ya,(f(ya)+o).astype(int)] for o in(-2,-1,0,1,2)],axis=0)>18
    v=gf(v.astype(float),8)>.4
    # run containing 925
    i=600-200; lo=i
    while lo>0 and v[max(0,lo-25):lo].any(): lo-=1
    hi=i
    while hi<len(v)-1 and v[hi:hi+25].any(): hi+=1
    return f,lo+200,hi+200,s
if __name__=='__main__':
    for a in map(int,sys.argv[1:]):
        n=load(a); f,lo,hi,s=rule(n); print(a,round(float(f(925))),round(s,1),lo,hi)
