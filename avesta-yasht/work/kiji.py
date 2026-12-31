# 投稿単位の割り付け。第10ヤシュトだけは第78節の後で二回に分ける
KIJI={1:(1,7),2:(8,10),3:(10,12),4:(13,14),5:(15,21)}
def CUT(K,k):
    n,s=k.split('.'); s=int(s) if s.isdigit() else 0
    return n!='10' or (K==2)==(s<=78)
def KAI(K,i):
    a=[k for k,(x,y) in KIJI.items() if x<=i<=y]
    if i==10: return '（第78節まで：第2回'+('［この記事］' if K==2 else '')+'、第79節から：第3回'+('［この記事］' if K==3 else '')+'）'
    return f'（第{a[0]}回'+('［この記事］' if K in a else '')+'）'
