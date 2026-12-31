# 行ごとに、7通りの基準のうち語らしさ（TITUS全体の4字連なり）が最も高い読みを採る
import json,glob,re,difflib
from vote import tok,clean,titus
S='/tmp/claude-0/s/791622158720/scratchpad/vd/'
G=set()
for n in range(1,23):
    for k,t in titus(n):
        w=tok(re.sub(r'[\s./,:]','',t)); G|={tuple(w[i:i+4]) for i in range(len(w)-3)}
def cl(t): return tok(re.sub(r'[ .?°]','',re.sub(r'au\?','å',t.replace('ii?','ii'))))
def sc(t):
    w=cl(t)
    if len(w)<4: return 0
    return sum(tuple(w[i:i+4]) in G for i in range(len(w)-3))/(len(w)-3)-.02*('#' in t)
if __name__=='__main__':
    from collections import Counter,defaultdict
    F=defaultdict(dict); zf=glob.glob(S+'zz*.txt'); zp={int(re.search(r'zz(\d+)_',f)[1]) for f in zf}
    for f in glob.glob(S+'[abcd]_1[567]?.txt')+glob.glob(S+'z3_1[567]?.txt')+glob.glob(S+'h_*.txt')+zf:
        for l in open(f):
            p=l.rstrip('\n').split(' ',3)
            if len(p)>3 and (int(p[0]) not in zp or f in zf): F[(int(p[0]),p[1])].setdefault(f,{})[int(p[2])]=clean(p[3])
    R=[]
    for k in sorted(F):
        # 行数が最も多く一致した基準の組だけを使う（行番号のずれを防ぐ）
        c=Counter(len(v) for v in F[k].values()); 
        def qual(n): return sum(max(sc(v[i]) for v in F[k].values() if len(v)==n and i in v) for i in range(n) if any(i in v for v in F[k].values() if len(v)==n))/n
        n=max(c,key=lambda n:(round(qual(n)*(n if n<5 else 1),2),c[n]))
        U=[v for v in F[k].values() if len(v)==n]
        for i in range(n):
            L=[v[i] for v in U if i in v]
            if L: R.append([str(k[0]),k[1],str(i),max(L,key=sc)])
        if len(c)>1: print(k,dict(c),'採用',n,{m:round(qual(m),2) for m in c})
    json.dump(R,open(S+'q_vote.json','w'),ensure_ascii=False); print(len(R))
