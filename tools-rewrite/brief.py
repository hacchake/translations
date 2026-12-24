import sys,re
t=open(sys.argv[1],encoding='utf8').read(); i=t.index('## 段落1'); t=t[i:]
t=re.sub(r'(?m)^(## 段落\d+.*)\n((?:.+\n)+)\n',lambda m:m[1]+'\n',t)
t=re.split(r'\n## 書誌',t)[0]; t=t.replace('、','')  # 読むためだけに読点を省く
print(re.sub(r'\n{2,}','\n',t))
