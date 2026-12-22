N=../../unyo-jinbutsushi-note-part1.md
py -3.12 -X utf8 split.py && py -3.12 -X utf8 build.py && py -3.12 -X utf8 check_note.py $N 37; py -3.12 -X utf8 selfcheck.py $N
py -3.12 -X utf8 - <<'E'
import re
from pathlib import Path
s=Path('../../unyo-jinbutsushi-note-part1.md').read_text(encoding='utf-8'); print('字数',len(re.sub(r'\s','',s)))
m=s.split('## 全体のまとめ')[1].split('## 書誌')[0]
for x in re.split(r'^### ',m,flags=re.M): print(x[:12].strip(),len(re.sub(r'\s','',x)))
k=[len(re.sub(r'\s','',x.split('\n---')[0])) for x in s.split('### 解説\n')[1:]]; print('解説',min(k),max(k))
E
