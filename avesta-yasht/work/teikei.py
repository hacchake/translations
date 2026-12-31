# 定型句（転写と訳）。第1〜4ヤシュトのモジュールから共通の句を引き、第5ヤシュト以降で使う
import runpy,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
t=runpy.run_path(D+'text_yt01-04.py'); y=runpy.run_path(D+'yaku_yt01-04.py')
AV,YAV,YH,FR,XT,AR,HZ,JM,KM,PE=[t[k] for k in 'AV YAV YH FR XT AR HZ JM KM PE'.split()]
jAV,jYAV,jYH,jHG,jXT,jZV,jAR,jHZ,jJM,jKM,jCF,jPE,jPZ=[y[k] for k in 'AV YAV YH HG XT ZV AR HZ JM KM CF PE PZ'.split()]
def end_t(g,mid=False):
    a=[YAV+' (du bār)','yasnəmca ⟨vahməmca aoǰasca zauuarəca⟩ āfrīnāmi '+g,AV]
    return '\n'.join(a+[AR+'\n'+HZ+'\n'+JM+'\n'+KM,AV])
def end_j(g): return '\n'.join([jYAV+'（二度）',f'{g}に捧げる祭祀と賛美を、その力と勢いを、私は祝福して祈る。',jAV,jAR,jHZ,jJM,jKM,jAV])
def load(f):
    T={};k=None
    for l in open(D+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('[') and l.endswith(']') and '.' in l: k=l[1:-1]; T[k]=[]
        elif l: T[k].append(l)
    return {k:'\n'.join(v) for k,v in T.items()}
def save(f,T): open(D+f,'w',encoding='utf-8',newline='\n').write('\n'.join(f'[{k}]\n{v}\n' for k,v in T.items()))
