# 訳が原文と空行なしで続き ra.py の番号が付かない段の訳を、旧訳の始まりと終わりを示して差し替える
# 使い方: yakufix.py 記事-otona.md 指示.txt   指示は「始まりの文字列 / 終わりの文字列 / 新しい訳…」を行で並べる
import re,sys
q,d=sys.argv[1:3]; L=open(d,encoding='utf-8').read().rstrip('\n').split('\n')
s=open(q,encoding='utf-8').read(); new='\n'.join(L[2:])
s2,n=re.subn(re.escape(L[0])+r'[\s\S]*?'+re.escape(L[1]),lambda _:new,s,count=2)
print('差し替え',n)
if n==1: open(q,'w',encoding='utf-8',newline='\n').write(s2)
