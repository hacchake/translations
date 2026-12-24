import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
P=re.split(r'(?m)^(#{2,4} .+)$',t); bad=[]
for h,b in zip(P[1::2],P[2::2]):
    n=len(re.sub(r'\s|---','',b)); h=h.lstrip('# ')
    lo,hi=(150,350) if h.startswith('解説') else (800,1200) if h.startswith('全体のまとめ') else (500,800) if h.startswith('深掘り') and n else (0,10**9)
    if not lo<=n<=hi: bad.append((h[:16],n))
print('字数の範囲外',bad)
