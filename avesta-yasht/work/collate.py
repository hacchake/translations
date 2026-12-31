import re,runpy,difflib,html,sys,unicodedata,json
S='/tmp/claude-0/s/791622158720/scratchpad/'
T=runpy.run_path('text_yt01-04.py')['T']
def pz(t): return re.sub(r'\((?:gāh|si|du|dah|haft|az|vāž)[^)]*\)','',t)
strip=lambda t:re.sub(r'[\s.…]|\((.*?)\)','',re.sub(r'⟨.*?⟩','',pz(t),flags=re.S))
full=''; pos=[]
for k,t in T.items():
    s=strip(t); full+=s; pos+= [k]*len(s)
def ocr(f):
    L=[l.rstrip('\n').split(' ',3) for l in open(S+f)]
    return ''.join(re.sub(r'[\s.?¹°]','',l[3]) for l in L if len(l)>3)
def diffs(a,b):
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); return [(i1,i2,j1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal']
if sys.argv[1]=='ocr':
    # a position is confirmed when any threshold agrees
    ok=[False]*len(full); seen={}
    for f in('o.txt','r158.txt','r165.txt','r172.txt'):
        b=ocr(f); sm=difflib.SequenceMatcher(None,full,b,autojunk=False)
        for i,j,n in sm.get_matching_blocks():
            for x in range(i,i+n): ok[x]=True
        for i1,i2,j1,j2 in diffs(full,b): seen.setdefault(i1,[]).append(b[j1:j2])
    i=0;n=0
    while i<len(full):
        if not ok[i]:
            j=i
            while j<len(full) and not ok[j]: j+=1
            print(pos[i],full[max(0,i-8):i]+'['+full[i:j]+']'+full[j:j+6],seen.get(i)); n+=j-i; i=j
        else: i+=1
    print(len(full),'unconfirmed',n)
    # insertions seen by all
    from collections import Counter
    c=Counter()
    for f in('o.txt','r158.txt','r165.txt','r172.txt'):
        b=ocr(f)
        for i1,i2,j1,j2 in diffs(full,b):
            if i1==i2 and j2-j1>0 and '#' not in b[j1:j2]: c[(pos[min(i1,len(pos)-1)],full[max(0,i1-8):i1],b[j1:j2],full[i1:i1+6])]+=1
    print('INS',[k for k,v in c.items() if v>=3])
def coarse(t):
    t=unicodedata.normalize('NFC',t)
    for a,b in [('ý','y'),('å','å'),('xᵛ','hv'),('x́','h'),('ŋ́','ŋ'),('ŋʷ','ŋ'),('t̰','t'),('ə̄','ê'),('ə','e'),('š́','š'),('ṣ','š'),('θ','th'),('δ','dh'),('γ','kh'),('β','v'),('ṇ','n'),('ŋ','ng'),('ą','ã'),('ā','â'),('ē','ê'),('ī','î'),('ō','ô'),('ū','û'),('ñ','n'),('č','c'),('ǰ','j'),('sh','š'),('zh','ž'),('uu','v'),('ii','y'),('w','v'),('kh','g'),('gh','g'),('x','x')]: t=t.replace(a,b)
    t=t.replace('âum','avm').replace('ôyum','oym')
    return re.sub(r'[^a-zâãåêîôûšžç]','',t.lower())
if sys.argv[1]=='av':
    import io
    for n in '1234':
        x=open(S+f'dl/av/yt{n}.htm',encoding='utf-8',errors='replace').read(); x=html.unescape(re.sub(r'<[^>]+>',' ',x)); x=x[re.search(r'\n\s*0\.',x).start():]; x=x.split('Avesta -- Z')[0]
        x=re.sub(r'\((?:Here|Recite|During|Continue|Yatha)[^)]*\)|\(\d+\)|_+|\d+\.?',' ',x)
        sec=[k for k in T if k.startswith(n+'.')]; a='';ps=[]
        for k in sec:
            c=coarse(pz(T[k]).replace('…','').replace('⟨','').replace('⟩','')); a+=c; ps+=[k]*len(c)
        b=coarse(x); print('== Yt',n,len(a),len(b))
        for i1,i2,j1,j2 in diffs(a,b): print(ps[min(i1,len(ps)-1)],a[max(0,i1-9):i1]+'['+a[i1:i2]+'→'+b[j1:j2][:90]+']'+a[i2:i2+7])
def tn(t):
    t=unicodedata.normalize('NFC',t)
    for a,b in [('ϑ','θ'),('ϑ','θ'),('ā̊','å'),('ṣ̌','ṣ'),('ẏ','y'),('ą̇','ą'),('xᵛ','xv'),('x́','x́'),('š́','š́'),('ŋ́','ŋ́'),('ŋᵛ','ŋʷ')]: t=t.replace(unicodedata.normalize('NFC',a),b)
    return re.sub(r'[\s.:,+\[\]†*]','',t)
if sys.argv[1]=='titus':
    sys.path.insert(0,S); tot=0
    spec=runpy.run_path(S+'titus.py')
    for n in range(1,5):
        x=spec['load'](n); x=re.sub(r'\{.*?\}|\(.*?\)|(?:Paragraph|Verse): ?\S+|\d+',' ',x)
        sec=[k for k in T if k.startswith(f'{n}.')]; a='';ps=[]
        for k in sec:
            c=tn(pz(T[k]).replace('…','').replace('⟨','').replace('⟩','')); a+=c; ps+=[k]*len(c)
        b=tn(x); print('== Yt',n,len(a),len(b))
        for i1,i2,j1,j2 in diffs(a,b): tot+=1; print(ps[min(i1,len(ps)-1)],a[max(0,i1-10):i1]+'['+a[i1:i2][:60]+'→'+b[j1:j2][:70]+']'+a[i2:i2+7])
    print('total',tot)
