# 使い方: fx.py 置換表.txt （1行に 古<TAB>新。1か所だけに当たることを確かめて置きかえる）
import sys
p='src/draft.txt';t=open(p,encoding='utf-8').read()
for l in open(sys.argv[1],encoding='utf-8').read().strip().split('\n'):
    a,b=l.split('\t'); a=a.replace('\\n','\n'); b=b.replace('\\n','\n')
    if t.count(a)!=1: print('NG',t.count(a),a); continue
    t=t.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(t)
