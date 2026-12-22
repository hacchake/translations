# 使い方: crop.py 開始 終了 [1427887|1427888]  各コマを右丁(r)・左丁(l)に分け、本文だけ拡大
import sys
from PIL import Image
v=sys.argv[3] if len(sys.argv)>3 else '1427887'; p='a' if v.endswith('7') else 'b'
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    t=Image.open(f'{v}_{n}.jpg').convert('RGB')
    for s,b in (('r',(910,215,1580,1120)),('l',(190,215,880,1120))):
        c=t.crop(b); c.resize((round(c.width*1.75),round(c.height*1.75)),Image.LANCZOS).save(f'{p}{n}{s}.jpg',quality=84)
