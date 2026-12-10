import re
def para(path,start,new):
    s=open(path,encoding='utf-8').read()
    ls=s.split('\n')
    hit=[i for i,l in enumerate(ls) if l.startswith(start)]
    if len(hit)!=1: print('HIT',len(hit),path,start); return
    ls[hit[0]]=new
    open(path,'w',encoding='utf-8',newline='\n').write('\n'.join(ls))
