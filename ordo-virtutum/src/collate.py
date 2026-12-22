import re,sys,difflib
rd=lambda p:open(p,encoding='utf-8').read()
def words(s):
    s=s.replace('\u00ad\n','').replace('\u00ad','')
    s=re.sub(r'-\s*\n\s*','',s)
    return re.findall(r'[a-z]+',s.lower().replace('ó','o').replace('í','i'))
src=words('\n'.join(l for l in rd(sys.argv[1]).split('\n')[3:]))
for lab,p,a,b in(('OCR2',sys.argv[2],'Patriarchae et Prophetae','manum suam porrigat'),('写本準拠文',sys.argv[3],'PATRIARCHAE ET','porrigat')):
    t=rd(p); i=t.rindex(a) if lab=='OCR2' else t.index(a); t=t[i:]; t=t[:t.index(b)+len(b)]; w=words(t)
    print('==',lab,len(src),len(w))
    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,src,w,autojunk=False).get_opcodes():
        if o!='equal': print(' ',' '.join(src[i1:i2]) or '-','→',' '.join(w[j1:j2])[:110] or '-')
