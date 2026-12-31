# 投稿単位：第1回＝第1〜8章、第2回＝第9〜22章
KIJI={1:(1,8),2:(9,22)}
def KAI(K,i): 
    a=1 if i<=8 else 2
    return f'（第{a}回'+('［この記事］' if a==K else '')+'）'
