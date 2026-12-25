# multi.py 差し替え表（ファイル|前|後）
import sys
for l in open(sys.argv[1],encoding='utf-8').read().strip().split('\n'):
    p,a,b=l.split('|'); s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(s.count(a),a)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
