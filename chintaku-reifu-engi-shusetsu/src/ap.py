# 使い方: ap.py part/tail0.md 追記.txt （「見出しの始まり<TAB>その節の末尾に足す文」）
import sys,re
p=sys.argv[1];t=open(p,encoding='utf8').read()
for l in open(sys.argv[2],encoding='utf8').read().strip().split('\n'):
    h,a=l.split('\t'); s=[m.start() for m in re.finditer(r'^#+ .*',t,re.M)]+[len(t)]
    k=[i for i in s[:-1] if t[i:].lstrip('# ').startswith(h)]; assert len(k)==1,h
    e=s[s.index(k[0])+1]; t=t[:e].rstrip()+'\n\n'+a+'\n\n'+t[e:]
open(p,'w',encoding='utf8').write(t.rstrip()+'\n')
