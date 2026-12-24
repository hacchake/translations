# 段落4の訳は原文と空行なしで続く扱いになり ra.py の番号が付かないので、別に差し替える
import re,sys
p='tools-rewrite/new/naniwa1.txt'; t=open(p,encoding='utf-8').read()
m=re.search(r'@@9\n(そうして.*?)\n\n## 解説\n',t,re.S)
if m:
    t=t[:m.start()]+'@@9\n'+t[m.end():]; open(p,'w',encoding='utf-8',newline='\n').write(t)
new='そうして書き綴られたものを見ると、そのまま一巻の書となっていた。このような書物を、箱の中にむなしくしまい込んでおくのは惜しいことだと思い、親しい友人たちと相談して、板に彫らせることにした。遠く離れた国にいる、同学の人々にも贈るためである。\n　　　　若山棐'
if len(sys.argv)>1:
    q=sys.argv[1]; s=open(q,encoding='utf-8').read()
    s2,n=re.subn(r'そうして書きつづられたものを見ると.*?\n　　　　若山棐',lambda _:new,s,flags=re.S)
    print('差し替え',n); open(q,'w',encoding='utf-8',newline='\n').write(s2)
