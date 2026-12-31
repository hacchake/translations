import re,html
S='/tmp/claude-0/s/791622158720/scratchpad/vd/'
def avsec(n,last):
    x=open(S+'dl/av/vd.htm',encoding='utf-8').read(); t=html.unescape(re.sub('<[^>]+>','',x))
    P=[(m.start(),m.end(),int(m[1])) for m in re.finditer(r'(?m)^.*Fargard (\d+)\..*$',t)]; i=[i for i,p in enumerate(P) if p[2]==n][0]
    t=t[P[i][1]:(P[i+1][0] if i+1<len(P) else len(t))]; t=re.sub(r'\[[^\]]*\]|\([^)]*\)|\.\.\.','',t)
    sec={};cur=None
    for l in t.split('\n'):
        m=re.fullmatch(r'\s*(\d+)(?:-(\d+))?\.?\s*',l)
        if m and int(m[1])<=last and int(m[1])>(cur or 0): cur=int(m[1]); sec[cur]=''
        elif cur: sec[cur]+=l+' '
    return sec
if __name__=='__main__':
    from vote import titus
    for n in range(1,23):
        l=int(titus(n)[-1][0]); s=avsec(n,l); print(n,l,[k for k in range(1,l+1) if k not in s])
