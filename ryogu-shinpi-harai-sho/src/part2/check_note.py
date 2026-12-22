"""note原稿の検査: check_note.py 原稿.md 単位数 [単位見出しの正規表現]"""
import re,sys
from pathlib import Path
P={'続行/全部 単独行':r'^\s*(続行|全部)\s*$','全部お願い':'全部お願い','下さい':'下さい','いただければ':'いただければ','してください':'してください',
'他N件':r'他\s*\d+\s*件','停止UI':'この回答を停止しました','cite':r'\[cite','添付ファイル':'添付ファイル','提示された底本':'提示された底本','.txt':r'\.txt',
'完了マーカー':r'={3,}.*={3,}|翻訳完了','おすすめ':'おすすめ|オススメ','タブ':'\t','#数字':r'#\d','問いかけ':'ましょうか|よろしいですか|ご希望|承知しました|了解しました|以下に.*(示し|まとめ)ます',
'番号ピリオド行頭':r'^\s*\d+\. ','サイト名だけの行':r'^\s*(https?://\S+|Internet Archive|Sabbatismus|archive\.org)\s*$','表':r'^\s*\|.*\|','空行重ね':r'\n\n\n','HTMLコメント':'<!--'}
def scan(t): return {k:[t[:m.start()].count('\n')+1 for m in re.finditer(p,t,re.M)] for k,p in P.items()}
bad='続行\n全部\n全部お願い\n見て下さい\nいただければ\n解説してください\n他 3 件\nこの回答を停止しました\n[cite: 1]\n添付ファイル\n提示された底本\na.txt\n===翻訳完了===\nおすすめ\na\tb\n#12\n進めましょうか\n1. x\nInternet Archive\n| a | b |\n\n\n<!-- x -->\n'
miss=[k for k,v in scan(bad).items() if not v]
print('自己試験:', '全パターン検出' if not miss else f'検出できず {miss}')
t=Path(sys.argv[1]).read_text(encoding='utf-8'); N=int(sys.argv[2])
print('字数',len(t),'1行目',t.split('\n')[0])
for k,v in scan(t).items():
    if v: print('  検出',k,len(v),'行',v)
print('混入検索 終了')
u=re.split(r'^### (?:発話|段落)(\d+).*$',t,flags=re.M); nums=[int(x) for x in u[1::2]]
print('単位',len(nums),'連番' if nums==list(range(1,N+1)) else '番号異常')
R=[]
for n,b in zip(nums,u[2::2]):
    b=re.split(r'^(?:---|### 解説.*)$',b,flags=re.M)[0]
    p=[x for x in b.strip().split('\n\n') if not x.startswith('（注：')]
    if len(p)!=2: print('  塊数異常',n,len(p)); continue
    if re.search('[ぁ-ん]',re.sub('〔.*?〕','',p[0])) or not re.search('[ぁ-ん]',p[1]): print('  原文/訳の順異常',n)
    R.append((len(p[1])/len(p[0]),n))
R.sort(); print('原文・訳の組',len(R),'訳/原文比 最小',[(n,round(r,2)) for r,n in R[:6]],'最大',[(n,round(r,2)) for r,n in R[-4:]])
for lab,pat in(('解説',r'^### 解説.*$'),('深掘り',r'^### 深掘り\d.*$'),('まとめ',r'^## 全体のまとめ$')):
    L=[len(re.sub(r'\s','',re.split(r'^(?:#{2,3} |---$)',t[m.end():],flags=re.M)[0])) for m in re.finditer(pat,t,re.M)]
    print(lab,len(L),L)
for w in('## はじめに','## 主な登場人物と用語','## 全体のまとめ','### 深掘り5','## 書誌・出典','誤りを含む可能性があります。'): 
    if t.count(w)!=1: print('  要素異常',w,t.count(w))
print('最終行',t.strip().split('\n')[-1][:60])
