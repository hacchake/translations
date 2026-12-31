# 自己点検: python3 tenken.py <回>
import re,sys,runpy,os,unicodedata
from teikei import load
from kiji import KIJI,CUT
K=int(sys.argv[1]); p=f'../avesta-yasht-{K:02d}.md'; s=open(p,encoding='utf-8').read(); T=runpy.run_path('text_yt01-04.py')['T'] if K==1 else {}
for n in range(max(5,KIJI[K][0]),KIJI[K][1]+1): T.update(load(f'text_yt{n:02d}.txt'))
T={k:v for k,v in T.items() if CUT(K,k)}
L=s.split('\n'); bad=0
def ck(n,ok,d=''):
    global bad; bad+=not ok; print('OK ' if ok else 'NG ',n,d)
ck('題名が1行目・#なし',L[0] and not L[0].startswith('#'))
# 節番号の連続
for n in sorted({k.split('.')[0] for k in T},key=int):
    a=[int(k.split('.')[1]) for k in T if k.split('.')[0]==n]; ck(f'第{n}ヤシュト節番号',[x for x in range(a[0],a[-1]+1) if x not in a]==([58,59] if n=='10' and K==2 else []) and a[0]==(79 if n=='10' and K==3 else 0),f'{a[0]}-{a[-1]}')
B=re.split(r'\n---\n',s); U=[b for b in B if '### 原文（転写）' in b]
ck('単位数',len(U)==len(T),f'{len(U)}/{len(T)}')
for b,(k,v) in zip(U,T.items()):
    h=re.findall(r'^### (.*)$',b,re.M); m=re.search(r'### 原文（転写）\n\n(.*?)\n\n### 読み（カナ）\n\n(.*?)\n\n### 現代語訳\n\n(.*?)\n\n(?:###|$)',b+'\n\n###',re.S)
    if h[:3]!=['原文（転写）','読み（カナ）','現代語訳'] or m[1]!=v or len(m[1].split('\n'))!=len(m[2].split('\n')) or not m[3].strip(): ck('単位 '+k,False)
    if len(m[3])<.35*len(v): print('  短い訳?',k,len(v),len(m[3]))
for a,b in ['（）','「」','『』','〔〕','⟨⟩','〈〉','()','【】']: ck('括弧'+a+b,s.count(a)==s.count(b),s.count(a))
body='\n'.join(l for l in L if not re.search(r'[a-zəąθš]{3,} ',l))
ko=r'付けたり|こうむる|賤しめ|念ずれば|せしむ|せしめ|[^しめ]たり、|なり。|べし|ごとし|ごとく|いえども|しかれども|ならん|べから|あらず|せず|なかれ|たまえ|給え|まします|において|をもちて|ゆえに'
print('古語候補',[ (m[0],body[max(0,m.start()-12):m.end()+6].replace('\n','/')) for m in re.finditer(ko,body)])
mix=r'^続行$|下さい|いただければ|他 ?\d+ ?件|\[cite|<!--|添付ファイル|\t|[\u200b-\u200f\u2060\ufeff]|公開後に追記|^\|.*\|$|掘り下げましょう|進みますか'
ck('混入なし',not re.findall(mix,s,re.M),re.findall(mix,s,re.M))
ck('#数字なし',not re.search(r'#\d',s)); ck('画像埋め込みなし','![' not in s)
ck('ハッシュタグは末尾1行だけ',[i for i,l in enumerate(L) if re.match(r'#[^#\s]',l)]==[len(L)-2])
F=re.findall(r'^（図版：.+｜file: (fig\d+\.jpg)）$',s,re.M); ck('図版1対1',len(F)==len(set(F)) and set(F)<=set(os.listdir(os.path.dirname(os.path.abspath(p))+'/images')),F)
ck('深掘り5件',len(re.findall(r'^### 深掘り\d',s,re.M))==5)
t=s.split('## 主な登場人物と用語')[1].split('**翻刻の凡例')[0]; tr=s.split('## 本文')[1]
J=''.join(re.findall(r'### 現代語訳\n(.*?)\n###',tr+'\n###',re.S)); 
for x in re.findall(r'\*\*(.+?)\*\*：',t):
    y=[w for w in re.split(r'[（、）]',x) if w]; 
    if not any(w in J for w in y): print('  用語が訳文にない:',x,'(本文部にはある)' if any(w in tr for w in y) else '★')
kt=set(re.findall(r'[ァ-ヴー・]{4,}',J)); print('訳文の片仮名語で用語欄にないもの',sorted(w for w in kt if w not in t))
ks=set(re.findall(r'[ァ-ヴー・]{4,}',J)); 
ls=[x for x in re.split(r'[。\n]',J) if x]; print('訳文 平均文長',sum(map(len,ls))/len(ls))
dup=[l for l in set(L) if len(l)>60 and L.count(l)>1]; print('重複行（反復句）',len(dup))
print('判読不確か',s.count('〔判読不確か〕'),'訳不確か等',len(re.findall('〔[^〕]*不確か[^〕]*〕',tr))); print('字数',len(s),'NG',bad)
