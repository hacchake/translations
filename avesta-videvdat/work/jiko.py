# jiko.py 章… : 訳稿の抜けと「」の釣り合いを見る
import sys,teikei as t
for n in map(int,sys.argv[1:]):
    J,N=t.yaku(n);T=t.load(n); print(n,'抜け',set(T)^set(J),len(T),'原文',sum(map(len,T.values())),'訳',sum(map(len,J.values())),'語釈',sum(map(len,N.values())))
    d=0
    for k in J:
        for i,c in enumerate(J[k]):
            if c=='「': d+=1
            if c=='」': d-=1
            if d not in (0,1): print('  括弧',k,J[k][max(0,i-15):i+5]); d=max(0,min(1,d))
        if '@' in J[k]: print('  マクロ残り',k)
    if d: print('  未閉',k)
