"""新版で落ちた図版キャプションを、旧版から人物欄の終わりへ戻す"""
import re
from pathlib import Path
z=lambda s:re.sub(r'[\s、]','',s)
for p in Path('.').glob('*/*-otona.md'):
    a=p.with_name(p.name.replace('-otona','')).read_text(encoding='utf-8'); b=p.read_text(encoding='utf-8')
    f=lambda t:re.findall(r'(?m)^（図版：[^\n]*',t)
    key=lambda l:(re.search(r'画像ファイル\s*([\w.\-]+)',l) or [0,z(l)])[1]
    B={key(x) for x in f(b)}; m=[x for x in f(a) if key(x) not in B]
    if not m: continue
    h=re.search(r'(?m)^#{2,4} [^\n]*登場人物[^\n]*\n',b); n=re.search(r'(?m)^(#{2,4} |---)',b[h.end():]); e=h.end()+n.start()
    b=b[:e].rstrip()+'\n\n'+'\n\n'.join(m)+'\n\n'+b[e:]
    p.write_text(b,encoding='utf-8',newline='\n'); print(p.name,len(m)); print('\n'.join(m))
