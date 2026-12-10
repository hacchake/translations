import sys,io
def fix(path,pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        if a not in s: print('NOT FOUND',path,a[:30]); continue
        s=s.replace(a,b,1)
    open(path,'w',encoding='utf-8',newline='\n').write(s)
