import urllib.request,zipfile,io,sys,os
from PIL import Image
U='https://ia601805.us.archive.org/2/items/avestasacredbook02geld/avestasacredbook02geld_jp2.zip'
class R(io.RawIOBase):
    def __init__(s): s.p=0; s.n=83650567
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w]; return s.p
    def tell(s): return s.p
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for _ in range(4):
            try:
                d=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':f'bytes={s.p}-{s.p+n-1}'}),timeout=20).read(); break
            except Exception as e: err=e
        else: raise err
        b[:len(d)]=d; s.p+=len(d); return len(d)
z=zipfile.ZipFile(io.BufferedReader(R(),1<<17))
out=S=sys.argv[1]
for a in sys.argv[2:]:
    n=f'avestasacredbook02geld_jp2/avestasacredbook02geld_{int(a):04d}.jp2'
    im=Image.open(io.BytesIO(z.read(n))).convert('L'); im.save(f'{out}/p{int(a):03d}.png'); print(a,im.size,flush=True)
