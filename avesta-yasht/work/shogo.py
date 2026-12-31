# 第5ヤシュト以降の電子テキスト照合: python3 shogo.py <篇> （作業用の保存先の取得頁を使う）
# TITUS は略記を補った全文どうし、avesta.org は底本に印刷された部分（⟨ ⟩を除く）を比べ、節ごとに相違を出す
import sys,re,html,difflib
sys.argv=[sys.argv[0],'x']+sys.argv[1:]; S='/tmp/claude-0/s/791622158720/scratchpad/'; sys.path.insert(0,S)
src=open('collate.py',encoding='utf-8').read(); exec(src.split("if sys.argv[1]=='av':")[0])
from teikei import load
from vote import titus,tok
n=int(sys.argv[2]); T=load(f'text_yt{n:02d}.txt'); ks=[k for k in T][1:]
last=max(int(k.split('.')[1]) for k in ks)
q=lambda s:re.sub(r'[\s.:,/⟨⟩^]','',s)
TT={}
for k_,v_ in titus(n):
    TT.setdefault(k_ if k_ not in TT else ('30' if (n,k_)==(17,'10') else k_),v_)
c=0; out=[]
no=[]
for k in ks[:-1]:
    if k.split('.')[1] not in TT: no.append(k); continue
    a=tok(q(pz(T[k]))); b=tok(q(TT[k.split('.')[1]]))
    for i1,i2,j1,j2 in diffs(a,b): c+=1; out.append(f"{k} {''.join(a[max(0,i1-6):i1])}[{''.join(a[i1:i2])}→{''.join(b[j1:j2])}]{''.join(a[i2:i2+5])}")
print('TITUS 相違',c,'節なし',no); print('\n'.join(out))
x=open(S+f'dl/av/yt{n}.htm',encoding='latin-1').read(); x=html.unescape(re.sub('<[^>]+>','',x)); x=re.sub(r'\[[^\]]*\]|\([^)]*\)|\.\.\.','',x)
P=re.split(r'(?m)^\s*(\d+)(?:-\d+)?\.\s*$|(?<=\s)(\d+)(?:-\d+)?\.\s',x); sec={};cur=None;exp=1
i=1
while i<len(P):
    m=P[i] or P[i+1]
    if m and int(m)<=last and (int(m)==exp or (cur and cur<int(m)<=cur+3)): cur=int(m);exp=cur+1;sec[cur]=P[i+2]
    elif cur: sec[cur]+=P[i+2]
    i+=3
c=0;out=[];mi=[]
for k in ks[:-1]:
    s=int(k.split('.')[1])
    if s not in sec: mi.append(s); continue
    a=coarse(pz(re.sub(r'⟨.*?⟩','',T[k],flags=re.S))); b=coarse(sec[s]); full=coarse(pz(T[k]).replace('⟨','').replace('⟩',''))
    for i1,i2,j1,j2 in diffs(a,b):
        ins=b[j1:j2]
        if len(ins)>8 and ins[2:-2] in full or (len(a[i1:i2])>12 and j2-j1<4): continue
        c+=1; out.append(f"{k} {a[max(0,i1-7):i1]}[{a[i1:i2]}→{ins[:40]}]{a[i2:i2+6]}")
print('avesta.org 相違',c,'節欠け',mi); print(' | '.join(out))
