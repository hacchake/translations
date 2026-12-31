# python3 build.py <回> : ヤシュトの記事を作る
import runpy,re,sys
from kana import kana
from teikei import load
from kiji import KIJI,KAI,CUT
K=int(sys.argv[1]); lo,hi=KIJI[K]; H=runpy.run_path(f'honbun_kiji{K}.py'); T={};J={};N={}
for n in range(lo,hi+1):
    if n<5:
        if n==1 or n==lo: T.update(runpy.run_path('text_yt01-04.py')['T']); r=runpy.run_path('yaku_yt01-04.py')
        else: continue
    else: T.update(load(f'text_yt{n:02d}.txt')); r=runpy.run_path(f'yaku_yt{n:02d}.py')
    J.update(r['J']); N.update(r['N'])
for k in [k for k in T if not CUT(K,k)]: del T[k]

o=[H['TITLE'],'','## はじめに','','（図版：底本の扉。火の祭壇の前に立つ人物を描いた円形の図案がある。ゲルドナー校訂『アヴェスター』第2巻、1889年｜file: fig01.jpg）','',H['INTRO'],'','## 主な登場人物と用語','',H['TERMS'],'',H['HANREI'],'','---','','## 本文','']
for n in range(lo,hi+1):
    t,f,c,lead,so,ge=H['YT'][n]
    o+=[f'## {t}','',f'（図版：{c}｜file: {f}）','',lead,'']
    for k in [k for k in T if k.startswith(f'{n}.')]:
        s=k.split('.')[1]; lab='導入の祈り' if s=='0' else f'第{s}節'
        o+=['---','',f'**第{n}ヤシュト　{lab}**','','### 原文（転写）','',T[k],'','### 読み（カナ）','',kana(T[k]),'','### 現代語訳','',J[k].replace('\n','\n\n'),'']
        if k in N: o+=['### 語釈・解説','',N[k],'']
    p=H.get('BU',{}).get(n,''); o+=['---','',f'### 第{n}ヤシュト{p}の総括','',so,'',f'### 第{n}ヤシュト{p}の現代的解説','',ge,'']
o+=['---','','## 総括と現代的解説','',H['SOKATSU'],'']
for i,(a,b,c) in enumerate(H['FUKA'],1): o+=[f'### 深掘り{i}　{a}','',b,'',c,'']
o+=['## 全回の目次','','『アヴェスター ヤシュト』全二十一篇','']
o+=[f'- 第{i}ヤシュト　{x}'+KAI(K,i) for i,x in enumerate(H['NAMES'],1)]
o+=['','## 関連する作品','','- 『アヴェスター』ガーターとヤスナ・ハプタンハーイティ：ザラスシュトラの作とされる最古の韻文と、それに並ぶ古い祈り','- 『アヴェスター』ヤスナ：祭祀の中心となる全七十二章','- 『アヴェスター』ヴィスペラド：祭祀の追加の祈り','- 『アヴェスター』ヴィーデーヴダード：清めと掟の書','- 『アヴェスター』小アヴェスターと断片：日々の祈りと、散逸した書の残り','','## 書誌・出典','',H['SHOSHI'],'','## AI翻訳についての注意','',H['CAUTION'],'',H['TAGS'],'']
s='\n'.join(o); open(f'../avesta-yasht-{K:02d}.md','w',encoding='utf-8',newline='\n').write(s); print(len(s))
