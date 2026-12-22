"""追加の自己点検（2026-12-22の基準）。使い方: selfcheck.py 原稿.md …
1 題名行に#なし  2 画像埋め込みなし  3 登場人物欄と本文の照合  4 括弧の対応
5 注記（読み不確か等）と訳の対応  6 書誌の確認範囲の書き方"""
import re,sys
P={'「':'」','『':'』','（':'）','〔':'〕','〈':'〉','【':'】','(':')','[':']'}
def brackets(s):
    st=[];e=[]
    for n,l in enumerate(s.split('\n'),1):
        for c in l:
            if c in P: st.append((c,n))
            elif c in P.values():
                if st and P[st[-1][0]]==c: st.pop()
                else: e.append((n,c))
    return e+[(n,c) for c,n in st]
def check(s):
    r=[];L=s.split('\n')
    if L[0].startswith('#') or not L[0].strip(): r.append('題名行: #あり/空')
    if re.search(r'!\[|<img',s): r.append('画像埋め込みあり')
    for n,c in brackets(s): r.append(f'括弧 {n}行 {c} {L[n-1][:40]}')
    m=re.search(r'^## [^\n]*(?:登場人物|用語)[^\n]*\n(.*?)(?=^#+ |^---)',s,re.S|re.M)
    if not m: r.append('登場人物欄なし')
    else:
        body=s[m.end():].split('## 全体のまとめ')[0]
        for h in re.findall(r'^- \*\*(.+?)\*\*',m[1],re.M):
            for w in re.split(r'[・、／]',re.sub(r'（.*?）|\(.*?\)','',h)):
                if w and w not in body: r.append(f'人物・用語欄の「{w}」が本文に無い')
        # 本文の「誰々：」型の話者が欄にあるか
        for w in set(re.findall(r'^\**([^\s：*「」]{1,12})\**：「?',body,re.M)):
            if w not in m[1] and not re.search(r'[〈〔](挿絵|欄外|欄外朱|補|朱|傍|訓|割注|別筆|表紙|行間小書|行間の小書き)',w) and '【ルビ' not in w and not re.match('（?(注|図版)',w): r.append(f'話者「{w}」が欄に無い')
    for u in re.split(r'^### (?=段落)',s,flags=re.M)[1:]:
        q=u.split('\n### 解説')[0]; n=q.count('読み不確か')
        ps=[x for x in q.split('\n\n')[1:] if x.strip()]
        if n and len(ps)>1 and not re.search(r'〔',ps[-1]): r.append(f'要目視: {u.split(chr(10))[0]} 原文に読み不確か{n}、訳に注記なし')
    b=s.split('## 書誌')[-1]
    if re.search(r'(現代語訳|翻訳|既訳)[^。]*(存在しない|皆無|世界初|本邦初|初めて)',s): r.append('既訳の断定あり')
    if not re.search(r'確認でき|見つから|確認した範囲',b): r.append('書誌に既訳の確認範囲なし')
    if '二度読み' not in b and '照合' not in b: r.append('書誌に照合の範囲なし')
    return r
if __name__=='__main__':
    bad='# 題\n![x](y)\n## 主な登場人物と用語\n- **甲**：a\n\n---\n乙：「あ\n### 段落1　x\n\n原〔読み不確か〕\n\n訳\n\n### 解説\n## 書誌\n現代語訳は存在しない。'
    t=check(bad); assert all(any(k in x for x in t) for k in ('題名','画像','括弧','甲','乙','要目視','断定','確認範囲','照合の')),t
    print('自己試験: 全項目検出')
    for f in sys.argv[1:]:
        r=check(open(f,encoding='utf-8').read()); print('==',f.replace('\\','/').split('/')[-1],len(r)); print('\n'.join('  '+x for x in r))
