# 新.txt の指定した番号の塊を、直し.txt の同じ番号の塊で置き換える: merge.py 新.txt 直し.txt
import re,sys
def rd(p):
    return re.split(r'(?m)^(?=@@)',open(p,encoding='utf-8').read())
a=rd(sys.argv[1]); b={x.split('\n',1)[0]:x for x in rd(sys.argv[2]) if x.strip()}
n=0
for i,x in enumerate(a):
    k=x.split('\n',1)[0]
    if k in b: a[i]=b.pop(k).rstrip('\n')+'\n'; n+=1
print('置換',n,'残り',list(b)); open(sys.argv[1],'w',encoding='utf-8',newline='\n').write(''.join(a))
