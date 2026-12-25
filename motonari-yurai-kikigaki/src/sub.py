import sys
p,q=sys.argv[1:3]; s=open(p,encoding='utf-8').read()
for l in open(q,encoding='utf-8').read().strip().split('\n'):
    a,b=l.split('|'); assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(s)
