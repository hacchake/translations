# 本文・訳文の読み込みと定型句
import os,re
D=os.path.dirname(os.path.abspath(__file__))+'/'
AV='『アシャは善きもの、何よりも善いものである。それは望まれるままにある。望まれるままに、アシャは、最も善いアシャを体現する者のもとにある。』'
def load(n):
    T={};k=None
    for l in open(D+f'text_vd{n:02d}.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if re.fullmatch(r'\[\d+\]',l): k=int(l[1:-1]); T[k]=[]
        elif l: T[k].append(l)
    return {k:'\n'.join(v) for k,v in T.items()}
MAC={'@AV':AV}
def yaku(n):
    J={};N={};k=None
    for l in open(D+f'yaku_vd{n:02d}.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if re.fullmatch(r'\[\d+\]',l): k=int(l[1:-1]); J[k]=[]; N[k]=[]
        elif l.startswith('> '): N[k].append(l[2:])
        elif l:
            for a,b in MAC.items(): l=l.replace(a,b)
            J[k].append(l)
    return {k:'\n\n'.join(v) for k,v in J.items()},{k:'\n\n'.join(v) for k,v in N.items() if v}
