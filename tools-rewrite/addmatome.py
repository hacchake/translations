# 全体のまとめの末尾に一段落を足す(新版だけを書き換える)
import re
A={
'honrenji-yuraiki/honrenji-yuraiki-note-1':'一族の苦難と再起を寺の始まりに重ねる語り方は、江戸時代の寺が檀家との縁を確かめるうえでも意味をもっただろう。家の記憶と経への信仰とが互いを支えるところに、この縁記の核心がある。',
'gion-gozu-engi/gion-gozu-engi-note-1':'物語を信仰の遺産として味わうことと、そこに含まれる排除の論理を批判的に読むことは両立する。その二つの視点をもつことで、祭りの由来は現在につながる問題として見えてくる。',
'asakusa-kanzeon-ryakuki/asakusa-kanzeon-ryakuki-note-1':'霊験を伝える縁起と、異説を比べる考証とが一冊に同居していることも、本書の大きな特色である。信仰の歴史を、信じる側と調べる側の両方から眺めることができる。',
'asakusa-kanzeon-ryakuki/asakusa-kanzeon-ryakuki-note-2':'寺の由緒と、そこに集まる人々の暮らしとを分けずに記したことで、本書は霊場の案内であると同時に、浅草という町そのものを知るための手がかりになった。'}
for f,s in A.items():
    p=f+'-otona.md'; t=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in t else '\n'
    assert s not in t
    m=re.search(r'## 全体のまとめ.*?(?=\r?\n\r?\n#+ 深掘り)',t,re.S)
    t=t[:m.end()].rstrip()+nl*2+s+t[m.end():]
    open(p,'w',encoding='utf-8',newline='').write(t)
