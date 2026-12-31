# 使い方: vote.py prefix titusN firstleaf:col:line lastleaf:col:line
import re,sys,difflib,unicodedata,json
S='/tmp/claude-0/s/791622158720/scratchpad/'
def clean(t):
    for a,b in [('gum','ąm'),('gun','ąn'),('ąm','ąm'),('st?','št'),]: t=t.replace(a,b)
    t=re.sub(r'[ijn]\?|[¹]','',t) if False else t
    return t
def lines(f): return [l.rstrip('\n').split(' ',3) for l in open(f) if len(l.split(' ',3))>3]
def tok(l): return re.findall(r'ə̄|t̰|x́|š́|ŋ́|xᵛ|.',l)
def norm(t):
    t=unicodedata.normalize('NFC',t)
    for a,b in [('ϑ','θ'),('ā̊','å'),('ṣ̌','ṣ'),('ẏ','y'),('ą̇','ą'),('š́','š́'),('j','ǰ'),('č','c'),('xv','xᵛ')]: t=t.replace(unicodedata.normalize('NFC',a),b)
    return t
def titus(n):
    import runpy; t=runpy.run_path(S+'titus.py')['load'](n); t=re.sub(r'\{.*?\}|Karde \d+','',t)
    out=[]
    for p in t.split('Paragraph: ')[1:]:
        k=p.split(' ',1)[0]; b=re.sub(r'Verse: \S+','/',p.split(' ',1)[1]); b=re.sub(r'\([^)]*\)|[\[\]+*]|\d+(?:-\d+)?','',b); out.append((k,norm(b)))
    return out
if __name__=='__main__':
    pre=sys.argv[1]; A=[lines(S+f'{pre}_{t}.txt') for t in(165,158,172)]
    D=[{tuple(l[:3]):clean(l[3]) for l in a} for a in A]
    res=[]
    for key in D[0]:
        b=tok(D[0][key]); 
        for d in D[1:]:
            o=tok(d.get(key,'')); sm=difflib.SequenceMatcher(None,b,o,autojunk=False); nb=[]
            for t,i1,i2,j1,j2 in sm.get_opcodes():
                x,y=b[i1:i2],o[j1:j2]
                if t=='equal': nb+=x
                elif any(c in '#?' for c in x) and not any(c in '#?' for c in y): nb+=y
                else: nb+=x
            b=nb
        res.append((*key,''.join(b)))
    json.dump(res,open(S+pre+'_vote.json','w'),ensure_ascii=False)
