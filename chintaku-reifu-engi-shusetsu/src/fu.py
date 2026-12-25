# fu.py 底本画像のフォルダ … 霊符の図の面を切り出し、大人向けの第6・7回の該当する段落に図版の案内を入れる
# 既にある6面（42左・44左・47右・48左・50左・52右）の画像は作り直さない。何度実行しても結果は同じ
import sys,re
from pathlib import Path
from PIL import Image
src=sys.argv[1]
# 面, はじめの符, おわりの符, 回, 段落
T=[('42L',1,3,6,11),('43R',4,6,6,12),('43L',7,9,6,13),('44R',10,12,6,14),('44L',13,16,6,15),('45R',17,19,6,16),('45L',20,23,6,17),('46R',24,27,6,18),
('46L',28,31,7,1),('47R',32,35,7,2),('47L',36,39,7,3),('48R',40,43,7,4),('48L',44,47,7,5),('49R',48,51,7,7),('49L',52,55,7,8),('50R',56,58,7,9),('50L',59,62,7,10),('51R',63,66,7,11),('51L',67,70,7,12),('52R',71,72,7,13)]
assert [x for t in T for x in range(t[1],t[2]+1)]==list(range(1,73))
B={'R':(1440,380,2580,1800),'L':(420,380,1515,1800)}
D='〇一二三四五六七八九'
K=lambda n:(('' if n<20 else D[n//10])+('十' if n>9 else '')+(D[n%10] if n%10 else ''))
txt={n:Path(f'chintaku-reifu-engi-shusetsu-note-{n}-otona.md').read_text(encoding='utf-8') for n in (6,7)}
def paras(n):  # 段落番号→訳にある符の番号
    r={}
    for m in re.finditer(r'(?m)^### 段落(\d+)[^\n]*\n([\s\S]*?)(?=^### |^## |\Z)',txt[n]): r[int(m[1])]=re.findall(r'(?m)^（符([^）]+)）',m[2])
    return r
for n in txt: txt[n]=re.sub(r'(?m)^（図版：[^\n]*画像ファイル chintaku-c\d+-fu\d+\.jpg）\n\n','',txt[n])
for f,a,b,n,d in T:
    k,s=f[:2],f[2]; name=f'chintaku-c{k}-fu{a}.jpg'; p=Path('images')/name
    if f not in('42L','44L','47R','48L','50L','52R'):
        m=Image.open(f'{src}/f{k}.jpg').convert('RGB').crop(B[s]); m.resize((round(m.width*1500/m.height),1500),Image.LANCZOS).save(p,quality=88)
    assert p.exists(),name
    P=paras(n); w={}
    for x in range(a,b+1):
        q=[i for i,v in P.items() if K(x) in v]; assert len(q)==1,(x,q); w.setdefault(q[0],[]).append(x)
    assert min(w)==d,(f,w)
    R=lambda v:'符'+K(v[0])+('' if len(v)==1 else ('と符' if len(v)==2 else 'から符')+K(v[-1]))
    note='' if len(w)==1 else '。'+'、'.join(f'{R(v)}は段落{i}' for i,v in sorted(w.items()))+'にあたる'
    cap=f'（図版：{R([*range(a,b+1)])}の図{note}。底本{k}コマの{"右" if s=="R" else "左"}の丁。京都大学附属図書館所蔵。画像ファイル {name}）'
    txt[n],c=re.subn(rf'(?m)^(### 段落{d}　[^\n]*\n\n)',lambda m:m[1]+cap+'\n\n',txt[n]); assert c==1
for n,t in txt.items():
    # 前の段落の末尾に取り残された［符…］の札を、次の段落の先頭（その符の名の前）へ戻す
    t,c=re.subn(r'(?m)^(［符[^］\n]+］)\n(\n[\s\S]*?^### 段落\d+　[^\n]*\n\n(?:（図版：[^\n]*\n\n)?)',lambda m:m[2]+m[1],t); print(n,'札',c)
    if n==6:
        t,c=re.subn(r'\n［符廿八］\n\n','\n\n',t); print('符廿八',c)
        old='底本の画像から2点（42、44コマ）'; new='底本の画像から8点。霊符の図は、この回の範囲の一番から二十七番までを、すべて収めた（42コマの左の丁から46コマの右の丁まで）'
    else:
        t=re.sub(r'(?m)^(?=此［ノ］符大［ニ］招經營)','［符廿八］',t)
        old='底本の画像から6点（47、48、50、52コマと、54コマの左右）'; new='底本の画像から14点。霊符の図は、二十八番から七十二番までを、すべて収めた（46コマの左の丁から52コマの右の丁まで）。ほかの2点は、54コマの刊記と書き入れである'
    if old in t: t=t.replace(old,new)
    assert new in t
    Path(f'chintaku-reifu-engi-shusetsu-note-{n}-otona.md').write_text(t,encoding='utf-8',newline='\n')
