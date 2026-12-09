"""draft/ の下書きから、全訳ファイル・付録ファイルと note 用原稿6本を生成する。

note の各回の URL は note_urls.json（{"1": "https://note.com/...", ...}）に書いておくと、
各回の「この連載」の一覧にリンクとして入る。
"""
import json
import pathlib

D = pathlib.Path(__file__).parent
T = "オカルト哲学"
SERIES = "【翻訳】アグリッパ『オカルト哲学三書』"


def r(name):
    return (D / f"draft/{name}.md").read_text(encoding="utf-8").strip()


head = r("head")
info = head.split("\n", 1)[1].strip()          # 「# オカルト哲学三書」を除く
fu = r("fu")
urls_p = D / "note_urls.json"
URLS = json.loads(urls_p.read_text(encoding="utf-8")) if urls_p.exists() else {}

PARTS = [
    ("その一　全体の解説と第一書（自然魔術）の章ごとの解説", ["1a", "1b"], None),
    ("その二　第二書（天界魔術）第一章〜第二十二章", ["2a", "2b", "2c", "2d", "2e", "2f", "2g"], None),
    ("その三　第二書　第二十三章〜第六十章", ["2h", "2i", "2j", "2k", "2l"], "## オカルト哲学　第二書（承前）"),
    ("その四　第三書（儀式魔術）第一章〜第二十四章", ["3a", "3b", "3c", "3d", "3e", "3f"], None),
    ("その五　第三書　第二十五章〜第四十四章", ["3g", "3h", "3i", "3j"], "## オカルト哲学　第三書（承前）"),
    ("その六　第三書　第四十五章〜第六十五章・付録", ["3k", "3l"], "## オカルト哲学　第三書（承前）"),
]
KANJI = "一二三四五六"

RELATED = [
    ("伝アグリッパ『オカルト哲学第四の書』", "https://note.com/magic_pothos3723/n/ne0986aa64269"),
    ("伝アグリッパ「ジオマンシーについて」", "https://note.com/magic_pothos3723/n/n11a66db7562c"),
    ("『アルバテル』", "https://note.com/magic_pothos3723/n/n22ec95701f70"),
    ("イアンブリコス『秘儀について』その一", "https://note.com/magic_pothos3723/n/n6ff99c350abd"),
    ("『カルデア神託』", "https://note.com/magic_pothos3723/n/n45a2cab6ddec"),
]


def series_list(k):
    out = ["## この連載（全六回）", ""]
    for i, (sub, _, _) in enumerate(PARTS, 1):
        u = URLS.get(str(i))
        label = f"{SERIES}{sub}"
        if i == k:
            out.append(f"- {label}（この記事）")
        elif u:
            out.append(f"- [{label}]({u})")
        else:
            out.append(f"- {label}")
    out += ["", "## 関連する訳", ""]
    out += [f"- [{t}]({u})" for t, u in RELATED]
    return "\n".join(out)


# 全訳（リポジトリ用）
body = "\n\n".join(r(n) for _, ns, _ in PARTS for n in ns)
fu_sub = fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## ", "\n### ").replace("\n### 訳者による付録", "\n## 訳者による付録")
full = f"# {T}三書（アグリッパ）　第一書解説・第二書第三書全訳\n\n{info}\n\n---\n\n{body}\n\n---\n\n{fu_sub}\n"
(D / f"{T}_全訳.md").write_text(full, encoding="utf-8")
(D / f"{T}_付録.md").write_text(fu.replace("# 訳者による付録", f"# {T}　訳者による付録", 1) + "\n", encoding="utf-8")

TAIL = """---

## 出典

> 原著：ハインリヒ・コルネリウス・アグリッパ『オカルト哲学三書』（*De occulta philosophia libri tres*、ケルン、1533年）。底本：ジョン・フレンチ英訳 *Three Books of Occult Philosophy*（ロンドン、1651年）、EEBO-TCP A26565（CC0）。1533年ケルン版（ヴェルカム図書館蔵本、Internet Archive）と部分的に照合し、図版も同版から採った。
> 第一書は既訳があるため章ごとの解説とし、第二書・第三書を全訳して、六回に分けて掲載するものです。原著・底本とも保護期間が満了しています。訳文と解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。

#アグリッパ #オカルト哲学 #魔術 #カバラ #ルネサンス #ヘルメス主義 #翻訳 #パブリックドメイン
"""

(D / "note用").mkdir(exist_ok=True)
for k, (sub, ns, cont) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# {SERIES}{sub}\n\n"
    if k == 1:
        top += info + "\n"
    else:
        top += f"全六回のうち第{KANJI[k-1]}回です。底本と訳しかたの説明、全体の解説は第一回に載せています。\n"
    top += "\n" + series_list(k) + "\n"
    b = (cont + "\n\n" if cont else "") + "\n\n".join(r(n) for n in ns)
    if k == len(PARTS):
        b += "\n\n---\n\n" + fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## ", "\n### ").replace("\n### 訳者による付録", "\n## 訳者による付録")
    txt = f"{top}\n---\n\n{b}\n\n---\n\n{series_list(k)}\n\n{TAIL}"
    (D / f"note用/{T}_note_{k}.md").write_text(txt, encoding="utf-8")
    print(k, len(txt), ns[0], ns[-1])
print("full", len(full))
