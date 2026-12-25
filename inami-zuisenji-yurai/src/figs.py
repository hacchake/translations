# figs.py 出力 名前:コマ:l|r ... （n62 で実行。図版を切り抜き、一覧 figs.png を作る）
import sys
from PIL import Image
o=sys.argv[1]; B={'l':(520,250,1560,1760),'r':(1480,250,2520,1760)}; A=sys.argv[2:]
W=Image.new('RGB',(len(A)*420,600))
for i,a in enumerate(A):
    n,k,s=a.split(':'); m=Image.open(f'f/f{int(k):02}.jpg').convert('RGB').crop(B[s]); m.thumbnail((1000,1400)); m.save(f'{o}/zuisen-{n}.jpg',quality=88); m.thumbnail((410,590)); W.paste(m,(i*420,0))
W.save('figs.png')
