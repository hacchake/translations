# 小アヴェスターの翻刻テキストを、底本読み取りとTITUSの整列結果から組み立てる（底本の画像による判定は FIX）
import re
S='/tmp/claude-0/s/791622158720/scratchpad/kh/'
FIX=[('SrB.3','daēuui druxš','daēuuī druxš'),('SrB.3','astuuaitiš','astuuaitīš'),('S1.12','mąŋhahe','måŋhahe'),('S1.16','aoxtō.nāmanąm','aoxtō.nāmanō'),
 ('S1.26','garoiš','garōiš'),('S2.23','hudåŋhō','huδåŋhō'),('A3.6','ciṣiiāt̰','cīṣiiāt̰'),('A3.6','cīšmahicā','cīṣmahicā'),('A4.6','nāire','naire'),('Ny1.8','xᵛarənaŋuhantəm','xᵛarənaŋuhaṇtəm')]
used=set()
P={'AV':(2,'aṣəm vohū vahištəm astī / uštā astī uštā ahmāi / hiiat̰ aṣāi vahištāi aṣəm'),
 'YAV':(3,'yaθā ahū vairiiō aθā ratuš aṣāt̰cīt̰ hacā / vaŋhə̄uš dazdā manaŋhō š́iiaoθananąm aŋhə̄uš mazdāi / xṣaθrəmcā ahurāi ā yim drigubiiō dadat̰ vāstārəm'),
 'JM':(3,'ǰasa mē auuaŋhe mazda'),'HZ':(1,'hazaŋrəm baēṣazanąm / baēuuarə baēṣazanąm')}
BAR={1:'',2:' (du bār)',3:' (si bār)',4:' (cihār bār)',5:' (panž bār)',8:' (hašt bār)',10:' (dah bār)',12:' (duāzdah bār)',21:' (bīst yak bār)'}
runs=[]
def words(t,op):
    """[語, 補いか, 行末か]"""
    W=[]
    for l in t.split(' / '):
        for w in l.split():
            if w.startswith('⟨'): op=True
            cl=w.endswith('⟩'); W.append([w.strip('⟨⟩'),op,False])
            if cl: op=False
        if W: W[-1][2]=True
    return W,op
def pack(W,k):
    for name,(n,p) in P.items():
        q=[]; 
        for l in p.split(' / '):
            for w in l.split(): q.append(w)
        ends=[]; i=0
        for l in p.split(' / '): i+=len(l.split()); ends.append(i-1)
        L=len(q); o=[];i=0
        while i<len(W):
            if [x[0].replace('.','') for x in W[i:i+L]]==[x.replace('.','') for x in q]:
                c=1
                while [x[0].replace('.','') for x in W[i+c*L:i+(c+1)*L]]==[x.replace('.','') for x in q]: c+=1
                last=W[i:i+c*L]; nsup=sum(x[1] for x in last)
                runs.append((k,name,c)); base=W[i+(c-1)*L:i+c*L]
                full=not any(x[1] for x in base)
                allsup=all(x[1] for x in last)
                if o: o[-1][2]=True
                if name=='JM' and full and c==1: o+=[list(x) for x in base]
                else:
                    for j,w in enumerate(q): o.append([w,allsup and False or (j>=n and not(full and c==1)),j in ends])
                o[-1][2]=True
                if c>1: o.append([BAR.get(c,f' (?{c})').strip(),False,True]); o[-2][2]=False
                i+=c*L
            else: o.append(W[i]); i+=1
        W=o
    return W
def emit(W):
    s='';op=False
    for i,(w,f,e) in enumerate(W):
        if f and not op: w='⟨'+w; op=True
        nx=W[i+1][1] if i+1<len(W) else False
        if f and not nx: w+='⟩'; op=False
        s+=w+('\n' if e else ' ')
    return s.strip()
def load():
    T={}
    for f in 'SrB Hb Ny1 Ny2 Ny3 Ny4 Ny5 G1 G2 G3 G4 G5 S1 S2 A1 A2 A3 A4'.split():
        op=False
        for l in open(S+f'b_{f}.txt',encoding='utf-8'):
            m=re.match(r'\[([^\]]+)\] (.*)$',l.rstrip('\n'))
            if not m:
                if l.startswith('要確認'): break
                continue
            k=f+'.'+m[1]; t=m[2].replace('xšaθrəmcā','xṣaθrəmcā').replace('ahurāi.ā','ahurāi ā').replace('^','').replace('†','').replace('Ašō','aṣō').replace('ašō','aṣō')
            for a,b,c in FIX:
                if a==k and b in t: t=t.replace(b,c); used.add((a,b))
            W,op=words(t,op); 
            while k in T: k+='x'
            T[k]=emit(pack(W,k))
    return T
if __name__=='__main__':
    T=load(); print('FIX未使用',[x[:2] for x in FIX if x[:2] not in used]); print(len(T),[r for r in runs if r[2]>1])
    open('text_kh_auto.txt','w',encoding='utf-8').write('\n'.join(f'[{k}]\n{v}\n' for k,v in T.items()))
