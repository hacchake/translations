# 全文の二度目の読み直しで見つけた訂正
from pathlib import Path
R=Path(__file__).parent.parent
L=[('爭論起ルベシ','爭論起〔?「ル」か〕ベシ'),('タヾヲルコトノナラヌモ','タヾヲルコトノナラスモ'),('是ハ心得違ナルベシ','是亦心得違ナルベシ'),('重寳ノ節ハスミタル','重寳ノ筋ハスミタル'),
('諸儒讀者ナシ','諸儒讀ム者ナシ'),('義氣慷慨','義气慷慨'),('右ノ勇氣ニテハ','右ノ勇气ニテハ')]
p=R/'src/draft-a.txt'; s=p.read_text(encoding='utf-8')
for a,b in L: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
p.write_text(s,encoding='utf-8',newline='\n'); (R/'part1/draft.txt').write_text(s,encoding='utf-8',newline='\n')
p=R/'part1/t3.txt'; s=p.read_text(encoding='utf-8'); a='さげすむ者がいる。これは心得違いであろう'; assert s.count(a)==1
p.write_text(s.replace(a,'さげすむ者がいる。これもまた心得違いであろう'),encoding='utf-8',newline='\n'); print(len(L)+1)
