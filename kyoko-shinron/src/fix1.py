"""画像照合の結果を翻刻3ファイルに反映（各置換は正編全体で1件であることを確認）"""
from pathlib import Path
R=[('然ルニ〔?「英」か〕賊来ルノ日','然ルニ異賊来ルノ日'),
('松平〔?〕〉侍従西尾〈傍：松平和泉守乘全〔?〕西尾','松平〉侍従西尾〈傍：松平和泉守乘全〔?「参刕」か〕西尾'),
('〔?「官」か〕ニ請フ','官〈傍：クハン〉ニ請フ'),('述玉ヒ〔?「ヌレ」か〕バ','述玉ヒバ'),
('欺キ〈補：〔?〕〉寃','欺キ〈補：誣ユルニ〉寃'),('サレトモ〔?〕〈傍：サスカニ〉','サレトモ〔?「供」か〕〈傍：サスカニ〉'),
('次左エ門〔?〕〉','次左エ門〔?「清兼」か〕〉'),('内〔?「命」か〕アリトモ','内〔?〕〈傍：命〉アリトモ'),
('イカデ〔?「不」か〕正ノ','イカデ〔?「廷」か〕正ノ'),('某ガ〔?〕艨戦法','某ガ〔?「異」か〕艨戦法'),
('我国ヲ〔?〕蔑スル','我国ヲ〔?「軽」か〕蔑スル'),('来ヲ〔?「務」か〕メ','来ヲ務メ'),
('ノ〔?〕〈朱：宝〉庫','ノ〔?「室」か〕〈朱：宝〉庫'),('御高年〈朱：年〉','御高筆〈朱：年〉'),
('尋ルニ〔?〕テ道春','尋ルニ〔?「秘」か〕〈朱：〔?「捴」か〕〉テ道春')]
A=Path('draft-a.txt'); P=[Path('part1/draft.txt'),Path('part2/draft.txt')]
a=A.read_text(encoding='utf-8'); ps=[p.read_text(encoding='utf-8') for p in P]
for o,n in R:
    assert a.count(o)==1,(a.count(o),o); assert sum(p.count(o) for p in ps)==1,o
    a=a.replace(o,n); ps=[p.replace(o,n) for p in ps]
A.write_text(a,encoding='utf-8',newline='\n')
for p,s in zip(P,ps): p.write_text(s,encoding='utf-8',newline='\n')
print(len(R),'件',a.count('〔?'))
