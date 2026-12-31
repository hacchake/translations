# 断片の照合: python3 shogo_fr.py 。取得済みの電子テキスト（TITUS・avesta.org）を使う。転載しない
import re,html,difflib,sys,runpy
from build_fr import P
G=runpy.run_path('shogo_kh.py',run_name='x'); coarse=G['coarse'];strip=G['strip'];words=G['words'];S=G['S']
def c(w):
    import unicodedata
    w=unicodedata.normalize('NFC',w).replace('ϑ','θ').replace('ā\u030a','å').replace('a\u0304\u030a','å')
    w=unicodedata.normalize('NFD',coarse(w)); w=re.sub('[\u0300-\u036f]','',w.replace('å','â')).lower()
    w=w.replace('sh','s').replace('th','t').replace('dh','d').replace('gh','g').replace('kh','x').replace('hv','xv').replace("'",'').replace('ý','y').replace('ngv','ng').replace('j','z')
    w=w.replace('yei','ye').replace('ei','e').replace('ai','a').replace('oi','o').replace('ae','e').replace('ao','o').replace('au','o')
    return re.sub(r'(.)\1',r'\1',re.sub('[^a-zəąγβδθ…]','',w))
def tit(ids):
    B=[]
    for i in ids:
        x=re.sub(r'(Sub)?[Vv]erse: \w+\n',' ',html.unescape(re.sub(r'<[^>]+>','',open(S+f'dl/titus/avest{i:03d}.htm',encoding='utf-8',errors='replace').read())).replace('\u2003',' ')) if 0 else html.unescape(re.sub(r'<[^>]+>','',open(S+f'dl/titus/avest{i:03d}.htm',encoding='utf-8',errors='replace').read()))
        for m in re.finditer(r'(?:Verse|Page|Paragraph|Sentence|Section|Fragment)[^:\n]*: \S*\s+(.*)',x): B+=[w for w in map(c,words(re.sub(r'\([^)]*\)|\d','',re.sub(r'\w*[Vv]erse: \w+','',m[1])))) if w]
    return B
def avo(f): 
    t=html.unescape(re.sub(r'<[^>]+>',' ',open(S+'kh/av2/'+f,encoding='utf-8',errors='replace').read()))
    return [w for w in map(c,words(re.sub(r'\([^)]*\)|\d','',t))) if w]
SRC={'HN':([161,162],['h.htm']),'HN1':([161],['h.htm']),'HN2':([162],['h.htm']),'HN3':([162],['h.htm']),'FO':(range(222,249),['f.htm']),'FV':(range(202,221),['vid.htm','vn.htm']),'FT':([164],['p.htm']),'FE':([163],['n.htm']),'FN':([163],['n.htm']),'FN2':([163],['n.htm']),'FZ':([],['frd.htm']),'FG':([167],['aog.htm'])}
if __name__=='__main__':
    out=[]
    for p in P:
        A=[];K=[]
        for u in p['U']:
            n=''
            for l in u['T']:
                m=re.match(r'([\d①-⑳ⅠⅤ]+\w?)　(.*)',l)
                if m: n=m[1];l=m[2]
                l=re.sub(r'〔[^〕]*〕','',l)
                for w in words(strip(l)):
                    w=c(w)
                    if w and w!='…': A.append(w);K.append(n or u['t'])
        for name,B in (('TITUS',tit(SRC.get(p['k'],([],[]))[0])),('avesta.org',sum(map(avo,SRC.get(p['k'],([],[]))[1]),[]))):
            if not B: out.append(f"== {p['k']} {name} 対応頁なし"); continue
            sm=difflib.SequenceMatcher(None,A,B,autojunk=False); eq=0;d=[];g=0
            for t,i1,i2,j1,j2 in sm.get_opcodes():
                x,y=''.join(A[i1:i2]),''.join(B[j1:j2])
                if t=='equal' or x==y: eq+=i2-i1; continue
                if t=='insert': g+=1; continue
                if j2-j1>i2-i1+8: g+=1
                r=difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()
                d.append((K[i1],' '.join(A[i1:i2]),' '.join(B[j1:j2])[:120],round(r,2)))
            out.append(f"== {p['k']} {name} 語{len(A)} 一致{eq} 相違{len(d)}（うち綴り{sum(x[3]>=.7 for x in d)}・語{sum(x[3]<.7 for x in d)}） 相手側だけの語句{g}")
            for x in d: out.append(f"  {x[0]}: {x[1]} ← {x[2]}  [{x[3]}]")
    open('shogo_fr.txt','w').write('\n'.join(out)); print('\n'.join(l for l in out if l[0]=='='))
