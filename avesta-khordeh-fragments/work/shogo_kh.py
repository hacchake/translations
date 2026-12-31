# 小アヴェスターの照合: python3 -I shogo_kh.py 。取得済みの電子テキストを使う（転載しない）
import re,html,os,difflib,unicodedata
D=os.path.dirname(os.path.abspath(__file__))+'/'; S='/tmp/claude-0/s/791622158720/scratchpad/'
T={};k=None
for l in open(D+'text_kh.txt',encoding='utf-8'):
    l=l.strip()
    if re.fullmatch(r'\[\S+\]',l): k=l[1:-1];T[k]=''
    elif k and l: T[k]+=l+' '
src=open(D+'../../avesta-yasht/work/collate.py',encoding='utf-8').read()
exec('def coarse(t):'+src.split('def coarse(t):')[1].split("\nif sys.argv")[0])
def tn(t):
    t=unicodedata.normalize('NFC',t)
    for a,b in [('ϑ','θ'),('ā̊','å'),('ṣ̌','ṣ'),('ẏ','y'),('ŋᵛ','ŋʷ'),('xᵛ','xv'),('ǰ','j')]: t=t.replace(unicodedata.normalize('NFC',a),b)
    return re.sub(r'[\s.:,+\[\]†*⟨⟩^0-9]','',t)
strip=lambda t:re.sub(r'\([^)]*\)','',t).replace('⟨','').replace('⟩','')
def words(t): return [w for w in re.split(r'[\s.\-,!?:]+',t) if w]
def go(b,tis,av):
    ks=[k for k in T if k.split('.')[0]==b and not k.endswith('.0')]
    A=[];P=[]
    for k in ks:
        for w in words(strip(T[k])): A.append(w);P.append(k)
    out=[]
    # TITUS
    x=html.unescape(re.sub(r'<[^>]+>','',open(S+f'dl/titus/avest{tis}.htm',encoding='utf-8',errors='replace').read()))
    B=[]
    for m in re.finditer(r'Verse: \S*\s+(.*)',x): B+=[w for w in map(tn,words(re.sub(r'\([^)]*\)|\d','',m[1]))) if w]
    a=[tn(w) for w in A]
    r={}
    for name,a,B in (('TITUS',a,B),('avesta.org',[coarse(w) for w in A],av)):
        c=0
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,B,autojunk=False).get_opcodes():
            if t=='equal' or ''.join(a[i1:i2])==''.join(B[j1:j2]): continue
            if name=='avesta.org' and (i1==i2 or j1==j2 or i2-i1>6 or j2-j1>12): r[name+' 略記・注記の差']=r.get(name+' 略記・注記の差',0)+1; continue
            if name=='TITUS' and i1==i2 and j2-j1>5: r['TITUS 反復・前書きの差']=r.get('TITUS 反復・前書きの差',0)+1; continue
            c+=1; out.append(f"{name} {P[min(i1,len(P)-1)]} {' '.join(a[i1:i2])[:80]} ← {' '.join(B[j1:j2])[:80]}")
        r[name]=c
    print('==',b,len(ks),'節',r); print('\n'.join(out))
def avp(f,cut=None):
    t=html.unescape(re.sub(r'<[^>]+>',' ',open(S+'kh/av/'+f,encoding='utf-8',errors='replace').read()))
    return t
def av(t):
    t=re.sub(r'\([^)]*\)','',t); return [w for w in map(coarse,words(t)) if w]
def eng(t): # 英訳欄を落とす：転写の行だけを残す
    return '\n'.join(re.split(r'NOTES?:|English',p)[0] for p in re.split(r'(?=\n\s*\d+\.)',t))
ny=avp('niyayesh.htm'); ga=avp('gahs.htm')
if __name__=='__main__':
    def parts(t,n):
        # 頁内の篇を、原文の合う範囲で探す
        return av(eng(t))
    for b,tis,f in [('Ny1',145,ny),('Ny2',146,ny),('Ny3',147,ny),('Ny4',148,ny),('Ny5',149,ny),('G1',150,ga),('G2',151,ga),('G3',152,ga),('G4',153,ga),('G5',154,ga),('S1',155,avp('s1.htm')),('S2',156,avp('s2.htm')),('A1',157,avp('a1.htm')),('A2',158,avp('a2.htm')),('A3',159,avp('a3.htm')),('A4',160,avp('a4.htm')),('NkB',142,avp('ka_part1.htm')),('SrB',143,avp('ka_part1.htm')),('Hb',144,avp('ka_part1.htm'))]: go(b,tis,av(eng(f)))
