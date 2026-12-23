# 訳の置き換え：fixt.py 表（旧TAB新）。part1/t*.txt と head/tail を通して、ちょうど1か所だけ直す
import sys,glob
F=sorted(glob.glob("part1/*.txt")+glob.glob("part1/*.md")+glob.glob("part1/conf.json"));F=[f for f in F if "units" not in f]
T={f:open(f,encoding='utf-8').read() for f in F}
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    a,b=l.split('\t');h=[f for f in F for _ in range(T[f].count(a))]
    if len(h)!=1: print('不一致',len(h),a)
    else: T[h[0]]=T[h[0]].replace(a,b)
for f in F: open(f,'w',encoding='utf-8',newline='\n').write(T[f])
