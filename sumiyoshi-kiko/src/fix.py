import sys
f='src/draft.txt';t=open(f,encoding='utf-8').read();bad=0
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    a,b=l.split('\t');n=t.count(a)
    if n!=1: print('不一致',n,a);bad+=1
    else: t=t.replace(a,b)
open(f,'w',encoding='utf-8',newline='\n').write(t);print('残り',t.count('〔?〕'),'失敗',bad)
