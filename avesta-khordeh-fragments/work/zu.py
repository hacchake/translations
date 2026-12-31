# 図版を images/ に作る（各底本の頁画像から）
import os
from PIL import Image,ImageOps
from build import FIG
S='/tmp/claude-0/s/791622158720/scratchpad/'
os.makedirs('../images',exist_ok=True)
for f,p in FIG:
    p=str(p); src=S+('kh/hn/%s.jpg'%p[1:] if p[0]=='h' else 'kh/dp/p%s.jpg'%p[1:] if p[0]=='d' else 'dl/v2/p/p%03d.png'%int(p))
    im=Image.open(src).convert('L')
    y={'fig02.jpg':(.14,.44),'fig03.jpg':(.44,.90),'fig05.jpg':(.10,.47),'fig06.jpg':(.49,.90)}.get(f)
    if y: im=im.crop((0,int(im.height*y[0]),im.width,int(im.height*y[1])))
    im=ImageOps.autocontrast(im,cutoff=1)
    if im.width>1500: im=im.resize((1500,int(im.height*1500/im.width)),Image.LANCZOS)
    im.save('../images/'+f,quality=82,optimize=True)
