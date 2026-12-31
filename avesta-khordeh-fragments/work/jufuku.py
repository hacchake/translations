# 重複の裏づけ: python3 -I jufuku.py → 参照節（R）の語が、既出の部のどの節で何％覆われるか
import re,html,glob,os,unicodedata,sys
D=os.path.dirname(os.path.abspath(__file__))+'/'; S='/tmp/claude-0/s/791622158720/scratchpad/dl/titus/'
def nz(w):
    w=w.lower().replace('ϑ','th').replace('θ','th').replace('̣','').replace('å','ao').replace('ā̊','ao').replace('ą','an').replace('ə','e')
    w=unicodedata.normalize('NFD',w); w=re.sub('[^a-zŋγδβ]','',w).replace('xw','xv'); return re.sub(r'(.)\1+',r'\1',w)
P={};ch=None
bk=None
for n in range(1,142):
    f=S+f'avest{n:03d}.htm'
    if not os.path.exists(f): continue
    t=html.unescape(re.sub(r'<[^>]+>','',open(f,encoding='utf-8',errors='replace').read()))
    for l in t.split('\n'):
        m=re.match(r'\s*Book: (\S+)',l); 
        if m: bk=m[1]
        m=re.match(r'\s*Chapter: (\S+)',l)
        if m: ch=m[1]
        m=re.match(r'\s*Paragraph: (\S+)',l)
        if m: pa=m[1]
        m=re.match(r'\s*Verse: \S*\s+(.*)',l)
        if m and bk and ch: P.setdefault(f'{bk}{ch}.{pa}',[]).extend(x for x in map(nz,re.split(r'[\s.:,/]+',re.sub(r'\([^)]*\)','',m[1]))) if x)
T={};k=None
for l in open(D+'text_kh.txt',encoding='utf-8'):
    l=l.strip()
    if re.fullmatch(r'\[\S+\]',l): k=l[1:-1];T[k]=[]
    elif k and l: T[k]+=[x for x in map(nz,re.split(r'[\s.]+',re.sub(r'\([^)]*\)','',l))) if x]
G=3
ix={}
for p,w in P.items():
    for i in range(len(w)-G+1): ix.setdefault(tuple(w[i:i+G]),set()).add(p)
def cov(w):
    n=len(w); need=set(range(n)); out=[]
    C={}
    for i in range(n-G+1):
        for p in ix.get(tuple(w[i:i+G]),()): C.setdefault(p,set()).update(range(i,i+G))
    while need and C and len(out)<4:
        p=max(C,key=lambda q:(len(C[q]&need),-len(P[q]))); g=C[p]&need
        if len(g)<3: break
        out.append(f'{p}:{100*len(g)//n}'); need-=g
    return 100-100*len(need)//max(n,1),out,[w[i] for i in sorted(need)][:14]
if __name__=='__main__':
    print(len(P)); R=set()
    for f in ['yaku_kh1.txt','yaku_kh2.txt','yaku_kh3.txt','yaku_kh4.txt']:
        s=open(D+f,encoding='utf-8').read(); R|=set(re.findall(r'^\[(\S+)\]\nR ',s,re.M)); 
    A=set(re.findall(r'^\[(\S+)\]',''.join(open(D+f'yaku_kh{i}.txt',encoding='utf-8').read() for i in (1,2,3,4)),re.M))
    r=False
    for k in T:
        if k in A: r=k in R
        if r: print(k,len(T[k]),*cov(T[k]))
