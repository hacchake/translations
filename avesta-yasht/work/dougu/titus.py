import re,html,sys
def load(n):
    x=open(f'/tmp/claude-0/s/791622158720/scratchpad/dl/titus/avest{73+n:03d}.htm',encoding='utf-8',errors='replace').read()
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))); t=t[t.find('Paragraph:'):]; return t[:t.find('This text is part')]
if __name__=='__main__':
    for n in map(int,sys.argv[1:]): print(n,load(n)[:3500]); print(load(n)[-900:])
