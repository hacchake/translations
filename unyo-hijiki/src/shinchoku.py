# memo の「進み具合」の行を書き換える。使い方: shinchoku.py 済んだコマ メモ
import sys
n,note=int(sys.argv[1]),sys.argv[2]
p='unyo-hijiki-memo.md'
L=open(p,encoding='utf8').read().split('\n')
k=[i for i,l in enumerate(L) if l.startswith('- 進み具合：')]
assert len(k)==1,k
kan=sys.argv[3] if len(sys.argv)>3 else '天'
zumi='天の巻2〜%d'%n if kan=='天' else '天の巻（全部）、src/draft-b.txt に地の巻1〜%d'%n
L[k[0]]=f'- 進み具合：src/draft-a.txt に{zumi}コマの下読みを保存。次は{kan}の巻{n+1}コマから（{note}）。天7コマ以降は仮読みで、〔?〕が多い。仕上げ前に全体の二度読みが必要（特に天13〜16・18・25・26コマ、天9コマの軍扇の段、家来の名、飯尾彦之進の変名「〔?〕山」、天43・44コマ左の割注、天39コマ左の洪水の日付・水丈・死者数、天32コマの直政の年齢、天33〜34コマの供の名と数、水谷の名）。半丁の拡大は src/crop.py'
open(p,'w',encoding='utf8',newline='\n').write('\n'.join(L))
print(L[k[0]][:60])
