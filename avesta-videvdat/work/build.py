# python3 build.py <回> : ヴィーデーヴダードの記事を作る
import runpy,sys,teikei as t
from kiji import KIJI,KAI
K=int(sys.argv[1]); lo,hi=KIJI[K]; H=runpy.run_path(f'honbun_kiji{K}.py')
o=[H['TITLE'],'','## はじめに','','（図版：底本の扉。火の祭壇の前に立つ人物を描いた円形の図案がある。ゲルドナー校訂『アヴェスター』第3巻、1896年｜file: fig01.jpg）','',H['INTRO'],'','## 主な登場人物と用語','',H['TERMS'],'',H['HANREI'],'','---','','## 本文','']
for n in range(lo,hi+1):
    a,f,c,lead,so,ge=H['YT'][n]; T=t.load(n); J,N=t.yaku(n)
    o+=[f'## {a}','',f'（図版：{c}｜file: {f}）','',lead,'']
    for k in T:
        lab=H.get('LAB',{}).get((n,k)) or ('書き出しの句' if k==0 else f'第{k}節')
        o+=['---','',f'**第{n}章　{lab}**','','### 原文（転写）','',T[k],'','### 現代語訳','',J[k],'']
        if k in N: o+=['### 語釈・解説','',N[k],'']
    o+=['---','',f'### 第{n}章の総括','',so,'',f'### 第{n}章の現代的解説','',ge,'']
o+=['---','','## 総括と現代的解説','',H['SOKATSU'],'']
for i,(a,b,c) in enumerate(H['FUKA'],1): o+=[f'### 深掘り{i}　{a}','',b,'',c,'']
o+=['## 全回の目次','','『アヴェスター ヴィーデーヴダード』全二十二章','']
o+=[f'- 第{i}章　{x}'+KAI(K,i) for i,x in enumerate(H['NAMES'],1)]
o+=['','## 関連する作品','','- 『アヴェスター』ガーターとヤスナ・ハプタンハーイティ：ザラスシュトラの作とされる最古の韻文と、それに並ぶ古い祈り','- 『アヴェスター』ヤスナ：祭祀の中心となる全七十二章','- 『アヴェスター』ヴィスペラド：祭祀の追加の祈り','- 『アヴェスター』ヤシュト：神々への讃歌、全二十一篇','- 『アヴェスター』小アヴェスターと断片：日々の祈りと、散逸した書の残り','','## 書誌・出典','',H['SHOSHI'],'','## AI翻訳についての注意','',H['CAUTION'],'',H['TAGS'],'']
s='\n'.join(o); open(f'../avesta-videvdat-{K:02d}.md','w',encoding='utf-8',newline='\n').write(s); print(len(s))
