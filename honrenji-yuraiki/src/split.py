import re,sys
from pathlib import Path
H=Path(__file__).parent.parent/("part"+sys.argv[1]); d=(H.parent/'src'/'draft.txt').read_text(encoding='utf-8')
START,END=(H/'range.txt').read_text(encoding='utf-8').strip().split('|')
d=re.sub(r'\n\[\d+[左右]\]\n','\n',d); d=re.sub(r'^\[\d+[左右]\]\n','',d)
def loc(k,f=0):
    k=re.sub(r'［[^］]*］|[　\n]','',k)
    m=re.compile(r'(?:［[^］]*］|[\n　])*'.join(map(re.escape,k))).search(d,f); assert m,k; return m.start()
a=loc(START); z=loc(END,a) if END else len(d); d=d[a:z]
us=re.split(r'^@@',''.join((H/f't{i}.txt').read_text(encoding='utf-8') for i in (1,2,3,4,5,6,7,8) if (H/f't{i}.txt').exists()),flags=re.M)[1:]
st=[]
for u in us: st.append(loc(u.split('\n',1)[0].split('|')[3],st[-1]+1 if st else 0))
assert st[0]==0; st.append(len(d)); out=''
for i,u in enumerate(us):
    h,b=u.split('\n',1); s=d[st[i]:st[i+1]].strip()
    s=re.sub(r'〔\?(.*?)「(.+?)」か〕',lambda m:'〔読み不確か。'+m[1]+'「'+m[2]+'」か〕',s); s=re.sub(r'〔\?([^〕]+)〕',r'〔読み不確か。\1〕',s); s=s.replace('〔?〕','〔読み不確か〕')
    assert '〔?' not in s and '\n\n' not in s,s
    out+='@@'+'|'.join(h.split('|')[:3])+'\n'+s+'\n'+b
(H/'units.txt').write_text(out,encoding='utf-8',newline='\n'); L=[st[i+1]-st[i] for i in range(len(us))]
print(len(us),sum(L),L)
