import sys
def go(L):
    s=open('draft.txt',encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    open('draft.txt','w',encoding='utf8',newline='\n').write(s); print('訂正',len(L))
