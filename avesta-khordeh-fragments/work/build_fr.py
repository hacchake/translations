# 断片の本文を組む（danpen*.txt を展開）
import re
def load():
    P=[];cur=None;u=None
    for i in range(1,9):
        try: ls=open(f'danpen{i}.txt',encoding='utf-8').read().split('\n')
        except FileNotFoundError: continue
        MAC={}
        for l in ls:
            if l.startswith('%M '): n,v=l[3:].split('|',1); MAC[n]=v.replace('\\n','\n')
        ex=lambda x:x
        def ex(x):
            for _ in range(4): x=re.sub(r'\{(\w+)\}',lambda m:MAC[m[1]],x)
            return x
        mode=None
        for l in ls:
            if l.startswith('%M '): continue
            if l.startswith('%% '):
                k,t,pg,pos=l[3:].split('|'); cur=dict(k=k,t=t,pg=pg,pos=pos,L=[],U=[],SO='',GE=''); P.append(cur); mode='L'
            elif re.match(r'\[[\w]+\.[^|\]]*\|',l):
                a,b=l[1:-1].split('|'); u=dict(k=a,t=b,T=[],J=[],N=[]); cur['U'].append(u); mode='T'
            elif l.startswith('SO '): cur['SO']=ex(l[3:])
            elif l.startswith('GE '): cur['GE']=ex(l[3:])
            elif l=='=': mode='J'
            elif mode=='L' and l.startswith('L '): cur['L'].append(l[2:])
            elif l.startswith('>'): u['N'].append(ex(l[1:].strip()))
            elif mode=='T' and l.strip(): u['T'].append(ex(l))
            elif mode=='J' and l.strip(): u['J'].append(ex(l))
            elif l.strip(): raise SystemExit(('?',i,l))
    return P
P=load()
def body(fig0):
    o=[];F=[];n=fig0
    for p in P:
        f=f'fig{n:02d}.jpg'; n+=1; F.append((f,p['pg'],p['t'],p['pos']))
        o+=[f"## {p['t']}",'',f"（図版：「{p['t'].split('　',1)[1]}」の始まりを含む底本の頁。{p['pos']}｜file: {f}）",'']
        for l in p['L']: o+=[l,'']
        for u in p['U']:
            o+=['---','',f"**{p['t'].split('　')[0]}　{u['t']}**",'','### 原文（転写）','','\n'.join(u['T']),'','### 現代語訳','','\n\n'.join(u['J']),'']
            if u['N']: o+=['### 語釈・解説','','\n'.join(u['N']),'']
        o+=['---','','### この篇の総括','',p['SO'],'','### この篇の現代的解説','',p['GE'],'']
    return o,F
if __name__=='__main__':
    o,F=body(2); s='\n'.join(o); print(len(s),len(F)); print('空',[p['k'] for p in P if not(p['SO'] and p['GE'] and p['L'])])
    for p in P:
        for u in p['U']:
            if not u['T'] or not u['J']: print('欠',u['k'])
            r=len(''.join(u['J']))/max(1,len(''.join(u['T'])))
            if r<.4: print('短い',u['k'],round(r,2))
            a=[re.match(r'(\d+)　',x)[1] for x in u['T'][0:1]+'\n'.join(u['T']).split('\n')[1:] if re.match(r'(\d+)　',x)]
            b=[re.match(r'(\d+)　',x)[1] for x in u['J'] if re.match(r'(\d+)　',x)]
            if a!=b: print('番号',u['k'],a,b)
    print([ (F[i][1],F[i][2],F[i][3]) for i in range(len(F))]); open('/tmp/claude-0/s/791622158720/scratchpad/kh/fr_all.txt','w').write(s)
