"""draft/ の下書きから、全訳ファイル・付録ファイルと note 用原稿3本を生成する。

note の各回の URL は note_urls.json（{"1": "https://note.com/...", ...}）に書いておくと、
各回の「この連載」の一覧にリンクとして入る。
"""
import json
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "自殺論"
SERIES = "【翻訳】ウェストコット『自殺』"


def r(name):
    return (D / f"draft/{name}.md").read_text(encoding="utf-8").strip()


head = r("head")
info = head.split("\n", 1)[1].strip()          # 先頭の「# 題」を除く
fu = r("fu")
urls_p = D / "note_urls.json"
URLS = json.loads(urls_p.read_text(encoding="utf-8")) if urls_p.exists() else {}

PARTS = [
    ("前編　序文・歴史・文献・法学（第一〜六章）", ["01", "02", "03", "04"]),
    ("中編　自殺率と原因（第七〜十四章）", ["05", "06", "07", "08", "09"]),
    ("後編　模倣・病・手段・未遂・予防・動物の自殺（第十五〜二十二章・付録）", ["10", "11", "12", "13"]),
]
KANJI = "一二三"

RELATED = [
    ("ウェストコット『数――その隠秘の力と神秘の徳』前編", "https://note.com/magic_pothos3723/n/nbbf3c4b5c1d7"),
    ("ウェストコット『カバラ研究入門』", "https://note.com/magic_pothos3723/n/na76226d02e31"),
    ("ウェストコット『錬金術の学――霊的なものと物質的なもの』", "https://note.com/magic_pothos3723/n/n1cbe490b57c7"),
    ("ウェストコット『ベンボ枢機卿のイシス表』（一）", "https://note.com/magic_pothos3723/n/ne362402c667d"),
    ("ウェストコット訳『セーフェル・イェツィラー』", "https://note.com/magic_pothos3723/n/n8b2f1a496b33"),
]

HOTLINE = """**いま、つらい気持ちを抱えている方へ**　一人で抱えこまずに話してください。こころの健康相談統一ダイヤル（0570-064-556）、いのちの電話（0570-783-556）、よりそいホットライン（0120-279-338、24時間）などがあります。SNSやチャットの窓口は、厚生労働省のサイト「まもろうよ こころ」で探せます。"""


def note_heads(t):
    """note の見出しは大・小の二段なので、### を ##、#### を ### に上げる。"""
    t = re.sub(r"^### ", "## ", t, flags=re.M)
    t = re.sub(r"^#### ", "### ", t, flags=re.M)
    return t


def series_list(k):
    out = ["## この連載（全三回）", ""]
    for i, (sub, _) in enumerate(PARTS, 1):
        u = URLS.get(str(i))
        label = f"{SERIES}{sub}"
        if i == k:
            out.append(f"- {label}（この記事）")
        elif u:
            out.append(f"- [{label}]({u})")
        else:
            out.append(f"- {label}")
    out += ["", "## ウェストコットの関連する訳", ""]
    out += [f"- [{t}]({u})" for t, u in RELATED]
    return "\n".join(out)


# 全訳（リポジトリ用）
body = "\n\n".join(r(n) for _, ns in PARTS for n in ns)
fu_sub = fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## ", "\n### ").replace("\n### 訳者による付録", "\n## 訳者による付録")
full = f"# 自殺――その歴史、文献、法学、原因と予防（ウェストコット）　全訳\n\n{info}\n\n---\n\n{body}\n\n---\n\n{fu_sub}\n"
(D / f"{T}_全訳.md").write_text(full, encoding="utf-8")
(D / f"{T}_付録.md").write_text(fu.replace("# 訳者による付録", f"# {T}　訳者による付録", 1) + "\n", encoding="utf-8")

TAIL = """---

## 出典

> 原著：W. Wynn Westcott, *Suicide: its history, literature, jurisprudence, causation, and prevention*, London: H. K. Lewis, 1885. 底本：Internet Archive（suicideitshistor00west、デューク大学医療センター図書館蔵本）。
> 全二十二章と付録を三回に分けて掲載するものです（第十八章は抄訳）。原著は保護期間が満了しています。訳文と補足は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。

#ウェストコット #自殺予防 #社会統計 #検死官 #精神医学史 #黄金の夜明け団 #翻訳 #パブリックドメイン
"""

(D / "note用").mkdir(exist_ok=True)
for k, (sub, ns) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# {SERIES}{sub}\n\n"
    if k == 1:
        top += info + "\n"
    else:
        top += HOTLINE + "\n\n"
        top += f"全三回のうち第{KANJI[k-1]}回です。底本と訳しかた、著者の紹介は第一回に載せています。\n"
    top += "\n" + series_list(k) + "\n"
    b = note_heads("\n\n".join(r(n) for n in ns))
    if k == len(PARTS):
        b += "\n\n---\n\n" + fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## ", "\n### ").replace("\n### 訳者による付録", "\n## 訳者による付録")
    else:
        b += "\n\n---\n\n" + HOTLINE
    txt = f"{top}\n---\n\n{b}\n\n---\n\n{series_list(k)}\n\n{TAIL}"
    assert not re.search(r"#[0-9０-９]", txt.replace(TAIL, "")), k
    (D / f"note用/{T}_note_{k}.md").write_text(txt, encoding="utf-8")
    print(k, len(txt), ns[0], ns[-1])
print("full", len(full))
