# python3 build.py : 小アヴェスター＋断片の記事を作る
import runpy,build_kh,build_fr
H=runpy.run_path('honbun_kiji1.py')
kh,F1,st=build_kh.body(2); fr,F2=build_fr.body(2+len(F1)); print(st)
o=[H['TITLE'],'','## はじめに','','（図版：底本の、小アヴェスターの部の扉。ゲルドナー校訂『アヴェスター』第2巻｜file: fig01.jpg）','',H['INTRO'],'','## 主な登場人物と用語','',H['TERMS'],'',H['HANREI'],'','---','','## 本文','','第一部は小アヴェスター二十篇、第二部は断片十一種である。','']+kh+fr
o+=['---','','## 総括と現代的解説','',H['SOKATSU'],'']
for i,(a,b,c) in enumerate(H['FUKA'],1): o+=[f'### 深掘り{i}　{a}','',b,'',c,'']
o+=['## 全回の目次','','『アヴェスター 小アヴェスターと断片』（全一回、この記事）','']
o+=[f'- {t}' for f,p,t in F1]+[f'- {x[2]}' for x in F2]
o+=['','## 関連する作品','','- 『アヴェスター』ガーターとヤスナ・ハプタンハーイティ：ザラスシュトラの作とされる最古の韻文と、それに並ぶ古い祈り','- 『アヴェスター』ヤスナ：祭祀の中心となる全七十二章','- 『アヴェスター』ヴィスペラド：祭祀の追加の祈り','- 『アヴェスター』ヤシュト：神々への讃歌、全二十一篇（全五回）','- 『アヴェスター』ヴィーデーヴダード：魔を退ける掟、全二十二章（全二回）','','## 書誌・出典','',H['SHOSHI'],'','## AI翻訳についての注意','',H['CAUTION'],'',H['TAGS'],'']
s='\n'.join(o); open('../avesta-khordeh-fragments-01.md','w',encoding='utf-8',newline='\n').write(s); print(len(s))
FIG=[('fig01.jpg',32)]+[(a,b) for a,b,c in F1]+[(a,b) for a,b,c,d in F2]
