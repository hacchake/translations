import re
from pathlib import Path
H=Path(__file__).parent; d=(H/'draft.txt').read_text(encoding='utf-8')
d=re.sub(r'^###.*\n','',d).replace('[29右]（白）\n','')
JOIN='4右 4左 5右 5左 12左 14右 16右 16左 17右 21左 22左 26右 27右 27左 28右'.split()
for j in JOIN: assert f'\n[{j}]\n' in d,j; d=d.replace(f'\n[{j}]\n','')
d=re.sub(r'\n\[\d+[左右]\]\n','\n',d); d=re.sub(r'^\[\d+[左右]\]\n','',d)
us=re.split(r'^@@',''.join((H/f't{i}.txt').read_text(encoding='utf-8') for i in (1,2,3)),flags=re.M)[1:]
st=[]
for u in us:
    h=u.split('\n',1)[0].split('|'); k=h[3].replace('\\n','\n'); p=d.find(k,st[-1]+1 if st else 0); assert p>=0,h; st.append(p)
assert not d[:st[0]].strip(); st.append(len(d)); out=''
for i,u in enumerate(us):
    h,b=u.split('\n',1); s=d[st[i]:st[i+1]].strip()
    s=re.sub(r'〔\?「(.+?)」か〕',r'〔読み不確か。「\1」か〕',s); s=re.sub(r'〔\?ヲ賜カ〕','〔読み不確か。「ヲ賜」か〕',s); s=s.replace('〔?〕','〔読み不確か〕')
    assert '〔?' not in s and '\n\n' not in s,s
    out+='@@'+'|'.join(h.split('|')[:3])+'\n'+s+'\n'+b
(H/'units.txt').write_text(out,encoding='utf-8',newline='\n'); print(len(us),[st[i+1]-st[i] for i in range(len(us))])
