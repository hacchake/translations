# 会話の記録(jsonl)の usage から、書き直しに使ったトークン数を作品ごとに集計する
# 使い方: py -3.12 -X utf8 tools-rewrite/tokens.py 記録.jsonl
# 区切り: 「r[wa].py apply 記事.md」を実行した応答まで(その応答を含む)を、その記事の分とする
import json,sys,re,datetime
rows={};order=[];start=None
for l in open(sys.argv[1],encoding='utf-8'):
    try:d=json.loads(l)
    except Exception:continue
    m=d.get('message') or {}
    c=m.get('content')
    if d.get('type')=='user' and start is None:
        t=c if isinstance(c,str) else ''.join(x.get('text','') for x in c or [] if isinstance(x,dict) and x.get('type')=='text')
        if t.strip()=='書き直して': start=d['timestamp']
    if start and d.get('type')=='assistant' and m.get('usage'):
        k=m.get('id')
        if k not in rows: rows[k]={'t':d['timestamp'],'cmd':''};order.append(k)
        rows[k]['u']=m['usage']
        for x in c or []:
            if isinstance(x,dict) and x.get('type')=='tool_use': rows[k]['cmd']+=json.dumps(x['input'],ensure_ascii=False)+'\n'
if not start: sys.exit('「書き直して」の発言が見つからない')
keys=['output_tokens','input_tokens','cache_creation_input_tokens','cache_read_input_tokens']
def add(a,u):
    for i,k in enumerate(keys):a[i]+=u.get(k) or 0
segs=[];cur=[0]*4;tot=[0]*4;n=0
for k in order:
    r=rows[k];add(cur,r['u']);add(tot,r['u']);n+=1
    a=None
    m1=re.search(r'(?:rw|ra)\.py apply',r['cmd'])
    if m1:
        a=re.search(r'([\w-]+-note(?:-part)?-?\d*)(?:-otona)?\.md',r['cmd'][m1.start():]) or re.search(r'([\w-]+-note(?:-part)?-?\d*)(?:-otona)?\.md',r['cmd'])
    if a: segs.append((a[1],n,cur));cur=[0]*4;n=0
if n:segs.append(('(作業中・まだ差し替えていない分)',n,cur))
J=lambda t:(datetime.datetime.fromisoformat(t.replace('Z','+00:00'))+datetime.timedelta(hours=9)).strftime('%Y-%m-%d %H:%M')
print('書き直しに使ったトークン数(会話の記録にある usage の集計)')
print(f'期間 {J(start)} 〜 {J(rows[order[-1]]["t"])} JST')
print('1作品めの分には、道具作りと文体の調べを含む。要約(コンパクト)に使った分は記録に出ないことがあり、含まない場合がある。')
print('記事 | 応答回数 | 出力 | 新規入力 | キャッシュ書き込み | キャッシュ読み出し')
for a,n,c in segs+[('合計',len(order),tot)]: print(a,'|',n,'|',' | '.join(f'{x:,}' for x in c))
