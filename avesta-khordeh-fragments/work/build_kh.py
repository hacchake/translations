# 小アヴェスター部の本文を組む（build.py から使う）
import re,sys,importlib.util
sys.path.insert(0,'../../avesta-yasht/work')
import teikei as t
s=importlib.util.spec_from_file_location('vt','../../avesta-videvdat/work/teikei.py'); V=importlib.util.module_from_spec(s); s.loader.exec_module(V)
from hen_kh import HEN
FR0='私は、マズダーを崇める者、ザラスシュトラに従う者、ダエーヴァを退ける者、アフラの教えを奉じる者であると宣言する。'
M={'@KM8':V.MAC['@KM'],'@KV8':V.MAC['@KV'],'@PT8':V.MAC['@PT'],
'@JMl':'私を助けに来てください、マズダーよ。（三度）\n\n姿うるわしく丈高い攻める力アマの、アフラが造ったヴェレスラグナの、打ち勝つ優越の、よき牧野をもつラーマンの、高みで働き、ほかの被造物を超えて置かれたヴァユの〔助けをもって〕。ヴァユよ、それは、恵み深い霊に属する、あなたの部分である。自らの法に従う大空スワーシャの、果てしない時ズルワーンの、長く自らの法のもとにある時ズルワーンの〔助けをもって〕。',
'@JAM':'私が祝福して祈るとおりに、そうなりますように。','@HU':'よく思われたこと、よく語られたこと、よく行われたことを、この所でもほかの所でも、いま行われていることも、すでに行われたことも、私たちは喜んで迎える者である。善いものをけなす者ではない。',
'@YAV':t.jYAV,'@AV':t.jAV,'@XT':t.jXT,'@ZV':t.jZV,'@AR':t.jAR,'@HZ':t.jHZ,'@CF':t.jCF,'@PE':t.jPE.replace('（低い声で）',''),'@FR0':FR0,
'@KM':'功徳に報いがありますように。罪を晴らすために、また、正しい者の魂を愛する心から、私はこの祈りを行う。七つの大陸のすべての善い人々が積んだ功徳とともに、この功徳が、欠けることなく届きますように。正しい者として、長く生きられますように。'}
def load(f='text_kh.txt'):
    T={};k=None
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if re.fullmatch(r'\[\S+\]',l): k=l[1:-1];T[k]=[]
        elif l: T[k].append(l)
    return {k:'\n'.join(v) for k,v in T.items()}
def yaku(fs):
    J={};N={};R={};k=None
    for f in fs:
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if re.fullmatch(r'\[\S+\]',l): k=l[1:-1]; assert k not in J and k not in R,k; J[k]=[];N[k]=[]
            elif l.startswith('R '): R[k]=l[2:].split('|'); del J[k]
            elif l.startswith('>'): N[k].append(l[2:])
            elif l:
                for a in sorted(M,key=len,reverse=True): l=l.replace(a,M[a])
                assert '@' not in l,(k,l); J[k].append(l)
    return {k:'\n\n'.join(v) for k,v in J.items()},{k:'\n'.join(v) for k,v in N.items() if v},R
T=load(); 
S='ā saoš́iiaṇtāt̰'
a=T['S2.30']; i=a.index('⟨ufiiemi'); j=a.index('yå haca gaiiāt̰'); T['S2.30']=a[:i]+'（以下、底本は略記。ヤスナ第26章1〜10節と同文につき、この部では省く）\n'+a[j:].replace('⟩','').strip()
def clean(v):
    H='humatanąm hūxtanąm huuarštanąm\niiadacā aniiadacā\nvərəziiamnanąmcā vāuuərəzananąmcā\nmahī aibī.ǰarətārō\nnaē-naēstārō\nyaθənā vohunąm mahī'
    return v.replace(H+'\n'+H+'⟩',H+'⟩ (du bār)').replace(H+'\n'+H,H+' (du bār)')
T={k:clean(v) for k,v in T.items()}
J,N,R=yaku([f'yaku_kh{i}.txt' for i in (1,2,3,4)])
def ends(ks):
    w=lambda v:re.sub(r'\([^)]*\)','',v).replace('⟨','').replace('⟩','').split()
    a,b=w(T[ks[0]]),w(T[ks[-1]]); return ' '.join(a[:5])+' … '+' '.join(b[-4:])
def body(fig0):
    o=[];F=[];nk=[k for k in T]; n=fig0; st={'N':0,'R':0}
    own=lambda k:k in J or k in R
    for b,ti,pg,lead,so,ge in HEN:
        f=f'fig{n:02d}.jpg'; n+=1; F.append((f,pg,ti)); p=pg+2
        side={'Kf':'の上半分','NkB':'の下半分','Hb':'の上半分','Ny1':'の下半分'}.get(b,'')
        o+=[f'## {ti}','',f'（図版：「{ti.split("　",1)[1]}」の始まりを含む底本の頁。アヴェスター文字の活字で印刷され、右から左へ読む。ゲルドナー校訂『アヴェスター』第2巻{p}頁{side}｜file: {f}）','',lead,'']
        ks=[k for k in nk if k.split('.')[0]==b]; i=0
        while i<len(ks):
            j=i+1
            while j<len(ks) and not own(ks[j]): j+=1
            g=ks[i:j]; k=ks[i]; nn=[int(re.match(r'\d+',x.split('.')[1])[0]) for x in g]
            lab='第0節（書き出しの句）' if nn[0]==0 else f'第{nn[0]}節' if nn[0]==nn[-1] else f'第{nn[0]}〜{nn[-1]}節'
            short=ti.split('　')[1] if b[0] not in 'NGSA' or b in('NkB','SrB') else ' '.join(ti.split('　')[1:2])
            if b=='Kf': lab={'1':'アシェム・ヴォフー','2':'アフナ・ヴァイリヤ'}[k[3:]]
            o+=['---','',f'**{short}　{lab}'+('（重複）' if k in R else '')+'**','']
            if k in R:
                st['R']+=len(set(nn)); ref,c=R[k]; o+=['### 既訳への参照','',f'- **始まりと終わりの語**：{ends(g)}',f'- **重なる箇所**：{ref}',f'- **内容**：{c}','']
            else:
                assert len(g)==1,g
                st['N']+=1; o+=['### 原文（転写）','',T[k],'','### 現代語訳','',J[k],'']
                if k in N: o+=['### 語釈・解説','',N[k],'']
            i=j
        o+=['---','','### この篇の総括','',so,'','### この篇の現代的解説','',ge,'']
    return o,F,st
if __name__=='__main__':
    o,F,st=body(2); s='\n'.join(o); print(len(s),st,len(F))
    for k in J:
        x=T[k]; y=J[k]
        for a,b in [('amahe hutāštahe huraoδahe\nvərəθraγnahe ahuraδātahe\nvanaiṇtiiåsca uparatātō\nrāman','攻める力アマの'),('kərba','功徳に報い'),('ahmāi raēšca','光輝と栄光を与え'),('hazaŋrəm ','千の癒やし'),('yasnāica vahmāica xṣnaoθrāica','称讃'),('gunāhihā','罪を悔い'),('humatanąm','けなす'),('ǰasa mē ','助けに来て')]:
            if (a in x)!=(b in y): print(k,a[:12],a in x,b in y)
        n1=len(re.findall('aṣəm vohū',x)); n2=y.count('アシャは善きもの、'); m1=x.count('yaθā ahū vairiiō ⟨'); m2=y.count('選ばれるべき主がおられるように、')
        if n1!=n2 or m1!=m2: print(k,'AV',n1,n2,'YAV',m1,m2)
        if x.count('(si bār)')!=y.count('三度'): print(k,'三度',x.count('(si bār)'),y.count('三度'))
