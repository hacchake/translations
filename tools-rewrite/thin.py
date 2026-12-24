# 刻みすぎた読点を間引く: 短い区切り(7字以下)が助詞で終わり、次がかなでない時だけ「、」を取る
import re,sys
MAXSEG=34
def thin(line):
    if line.startswith(('@@','- ')) or '=>' in line: return line
    out=[]
    for s in re.split(r'(?<=。)',line):
        p=s.split('、')
        if len(p)<3: out.append(s); continue
        cur=p[0]; res=[]
        for nxt in p[1:]:
            seg=cur
            if len(seg.strip())<=7 and re.search(r'[一-龥々〆ァ-ヶれのか][はをにでがもと]$',seg) and nxt and not re.match(r'[ぁ-ん]',nxt) and len(cur)+len(nxt)<=MAXSEG:
                cur=cur+nxt
            else:
                res.append(cur); cur=nxt
        res.append(cur); out.append('、'.join(res))
    return ''.join(out)
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read(); n=t.count('、')
    u='\n'.join(thin(l) for l in t.split('\n'))
    open(f,'w',encoding='utf-8',newline='\n').write(u); print(f,n,'→',u.count('、'))
