# memo の「進み具合」の行を書き換える。使い方: shinchoku.py 済んだコマ メモ
import sys
n,note=int(sys.argv[1]),sys.argv[2]
p='unyo-hijiki-memo.md'
L=open(p,encoding='utf8').read().split('\n')
k=[i for i,l in enumerate(L) if l.startswith('- 進み具合：')]
assert len(k)==1,k
L[k[0]]=f'- 進み具合：src/draft-a.txt に天の巻2〜{n}コマの下読みを保存。次は{n+1}コマから（{note}）。7〜{n}コマは仮読みで、〔?〕が多い。仕上げ前に全体の二度読みが必要（特に13〜16・18・25・26コマ、9コマの軍扇の段、家来の名、飯尾彦之進の変名「〔?〕山」）。半丁の拡大は src/crop.py'
open(p,'w',encoding='utf8',newline='\n').write('\n'.join(L))
print(L[k[0]][:60])
