# 本文案（vdN_t.json）→ text_vdNN.txt。節をまたぐ ⟨ ⟩ は節ごとに閉じ直す
import json,re
O='/home/user/translations/avesta-videvdat/work/'
for n in range(1,23):
    o=json.load(open(f'vd{n}_t.json'))['out']; op=False; T=[]
    if n==1: T.append('[0]\npa nąm i yazdą')
    for k,v in o.items():
        c=v.count('⟨')-v.count('⟩'); v=v.strip()
        if op: v='⟨'+v
        op=(op and c==0) or (not op and c==1) 
        if op: v+='⟩'
        v=re.sub(r'\s*⟨\s*⟩','',v); assert v.count('⟨')==v.count('⟩'),(n,k)
        T.append(f'[{k}]\n{v}')
    s='\n\n'.join(T)+'\n'; open(O+f'text_vd{n:02d}.txt','w').write(s); print(n,len(o),len(s),s.count('⟨'))
