# 断片の転写の綴り（ṣ/š、ŋ́ など）を、既刊の部と小アヴェスターの綴りにそろえる
import re,glob,sys,collections,unicodedata
B='/home/user/translations/'
W=re.compile(r"[a-zāīūąęåə̄ēōŋńñβγδθṇṣšžẓ̌ǰt̰ᵛx́m̨.]+",re.I)
def toks(l): return re.findall(r"[^\s⟨⟩\[\]〔〕（）…、。・]+",l)
def key(w):
    w=unicodedata.normalize('NFD',w)
    w=re.sub('s[\u0323\u030c\u0301]+','S',w)
    return re.sub('[\u0301]','',w)
lex=collections.defaultdict(collections.Counter)
def feed(txt):
    for w in txt: lex[key(w)][w]+=1
for f in glob.glob(B+'avesta-yasht/avesta-yasht-0*.md')+glob.glob(B+'avesta-videvdat/avesta-videvdat-0*.md'):
    on=False
    for l in open(f):
        if l.startswith('#'): on='原文' in l; continue
        if on: feed(toks(l))
for l in open('text_kh.txt'): feed(toks(l))
if __name__=='__main__':
    for f in sys.argv[1:]:
        out=[];on=False;ch=collections.Counter();unk=[]
        for l in open(f).read().split('\n'):
            if re.match(r'\[[A-Z]+[\d.]+\|',l): on=True; out.append(l); continue
            if l=='=': on=False
            if on:
                def r(m):
                    w=m.group(0); k=key(w)
                    if k in lex:
                        b=lex[k].most_common(1)[0][0]
                        if w not in lex[k]: ch[(w,b)]+=1; return b
                    else: unk.append(w)
                    return w
                l=re.sub(r"[^\s⟨⟩\[\]〔〕（）…、。・]+",r,l)
            out.append(l)
        open(f,'w').write('\n'.join(out))
        print(f,'直し',dict(ch)); print(' 既出なし',len(unk),' '.join(unk))
