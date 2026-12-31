# 電子テキストとの照合: python3 -I shogo.py <章> （作業用保存先に取得済みの頁を使う。転載はしない）
# TITUS は略記を補った全文どうし、avesta.org は底本に印刷された部分（⟨ ⟩を除く）を比べ、節ごとに相違を出す
import sys,re,os,difflib
D=os.path.dirname(os.path.abspath(__file__)); S='/tmp/claude-0/s/791622158720/scratchpad/vd/'; sys.path[:0]=[D,S]
A=sys.argv[1:]; sys.argv=['x','x']
src=open(D+'/../../avesta-yasht/work/collate.py',encoding='utf-8').read(); src=src.replace("T=runpy.run_path('text_yt01-04.py')['T']","T={}"); exec(src.split("if sys.argv[1]=='av':")[0])
from teikei import load
from vote import titus,tok
from avload import avsec
q=lambda s:re.sub(r'[\s.:,/⟨⟩^]','',s)
def go(n,show=True):
    T=load(n); TT={}
    for k,v in titus(n): 
        k=69 if k=='694' else int(k); TT[k]=TT.get(k,'')+' '+v
    c=0;out=[];no=[]
    for k in T:
        if k not in TT: no.append(k); continue
        a=tok(q(T[k])); b=tok(q(TT[k]))
        for i1,i2,j1,j2 in diffs(a,b): c+=1; out.append(f"{k} {''.join(a[max(0,i1-6):i1])}[{''.join(a[i1:i2])}→{''.join(b[j1:j2])[:60]}]{''.join(a[i2:i2+5])}")
    print(f'== 第{n}章 TITUS 相違',c,'節なし',no); 
    if show: print('\n'.join(out))
    sec=avsec(n,max(T)); c2=0;out=[];mi=[]
    for k in T:
        if k not in sec: mi.append(k); continue
        a=coarse(re.sub(r'⟨.*?⟩','',T[k],flags=re.S)); b=coarse(sec[k]); full=coarse(T[k].replace('⟨','').replace('⟩',''))
        for i1,i2,j1,j2 in diffs(a,b):
            ins=b[j1:j2]
            if len(ins)>8 and ins[2:-2] in full or (len(a[i1:i2])>12 and j2-j1<4): continue
            c2+=1; out.append(f"{k} {a[max(0,i1-7):i1]}[{a[i1:i2]}→{ins[:40]}]{a[i2:i2+6]}")
    print(f'== 第{n}章 avesta.org 相違',c2,'節欠け',mi)
    if show: print(' | '.join(out))
    return c,c2
for a in A: go(int(a))
