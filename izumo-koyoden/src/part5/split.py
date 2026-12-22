import re
from pathlib import Path
H=Path(__file__).parent
d=(H/'draft.txt').read_text(encoding='utf-8')
d=re.sub(r'^###.*\n','',d)
d=re.sub(r'\n\[\d+[左右]\]\n','\n¶',d); d=re.sub(r'^\[\d+[左右]\]\n','',d)
us=re.split(r'^@@',''.join((H/f't{i}.txt').read_text(encoding='utf-8') for i in (1,2,3)),flags=re.M)[1:]
pos=0;st=[]
for u in us:
    h=u.split('\n',1)[0].split('|'); k=h[3].replace('\\n','\n¶?')
    k='¶?'.join(re.escape(c) if c!='\n' else '\n' for c in h[3].replace('\\n','\n'))
    m=re.compile(k).search(d,pos if not st else st[-1]+1); assert m,h
    st.append(m.start())
assert not d[:st[0]].strip()
st.append(len(d)); out=''
for i,u in enumerate(us):
    h,b=u.split('\n',1); s=d[st[i]:st[i+1]]
    s=re.sub(r'(（題）[^\n]*)\n¶(?!\n)',r'\1\n',s)
    # 丁の変わり目：見出しや改行段落でなければつなぐ
    s=re.sub(r'\n¶(?=(.{0,6}))',lambda m:('\n' if m.group(1).startswith(('出雲國孝養傳','善兵衛殿','飯石郡','貧家半兵衛　','凡此篇','（題）')) else ''),s).replace('¶','')
    s=s.replace('（題）','').replace('（字下げ）','')
    s=re.sub(r'〔\?「(.+?)」か〕',r'〔読み不確か。「\1」か〕',s); s=re.sub(r'〔\?二〕','〔読み不確か〕',s); s=s.replace('〔?〕','〔読み不確か〕')
    assert '〔?' not in s, s
    out+='@@'+'|'.join(h.split('|')[:3])+'\n'+s.strip()+'\n'+b
(H/'units.txt').write_text(out,encoding='utf-8',newline='\n')
print(len(us))
