"""draft/ の下書きから全訳ファイル・付録ファイルと note 用原稿7本を生成する。"""
import pathlib

D = pathlib.Path(__file__).parent
T = "秘儀について"
BODY = ["01a", "01b", "02", "03a", "03b", "03c", "03d", "04", "05a", "05b", "06", "07", "08", "09", "10"]


def r(name):
    return (D / f"draft/{name}.md").read_text(encoding="utf-8").strip()


head = r("head")
rest = head.split("\n", 1)[1].strip()          # 「# 秘儀について」を除く
info = rest.split("## この本について")[0].strip()
about = "## この本について" + rest.split("## この本について")[1]
fu = r("fu")

# 全訳（リポジトリ用）
body = "\n\n".join(r(n) for n in BODY)
fu_sub = fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## ", "\n### ").replace("\n### 訳者による付録", "\n## 訳者による付録")
full = f"# {T}（イアンブリコス）　全訳\n\n{rest}\n\n---\n\n{body}\n\n---\n\n{fu_sub}\n"
(D / f"{T}_全訳.md").write_text(full, encoding="utf-8")
(D / f"{T}_付録.md").write_text(fu.replace("# 訳者による付録", f"# {T}　訳者による付録", 1) + "\n", encoding="utf-8")

PARTS = [
    ("その一　この本について・第一部", ["01a", "01b"], False),
    ("その二　第二部・第三部", ["02", "03a", "03b", "03c", "03d"], False),
    ("その三　第四部・第五部・第六部", ["04", "05a", "05b", "06"], False),
    ("その四　第七部〜第十部・付録", ["07", "08", "09", "10"], True),
]
KANJI = "一二三四"
CONT = {}
TAIL = """---

## 出典

> 原著：カルキスのイアンブリコス『秘儀について』（*De mysteriis*、三世紀末〜四世紀初め）。底本：G. Parthey 校訂 *Iamblichi De mysteriis liber*（Berlin, 1857）。作業の下地に Open Greek and Latin（First1KGreek）の電子テキスト（CC BY-SA 4.0）を用いた。扉の図版は同書（Internet Archive）による。
> 本訳は全十部を全訳し、四回に分けて掲載するものです。原著・底本とも保護期間が満了しています。訳文は人工知能（Claude Opus 5.5）による翻訳であり、誤りを含む可能性があります。

#イアンブリコス #秘儀について #新プラトン主義 #テウルギア #神働術 #ポルピュリオス #翻訳 #パブリックドメイン
"""
(D / "note用").mkdir(exist_ok=True)
for k, (sub, ns, with_fu) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【全訳】イアンブリコス『{T}』{sub}\n\n{info}\n"
    if k == 1:
        top += "\n" + about.strip() + "\n"
    else:
        top += f"\n全四回のうち第{KANJI[k-1]}回です。この本の解説と目次は第一回に載せています。\n"
    b = ""
    if ns[0] in CONT:
        b = CONT[ns[0]] + "\n\n"
    b += "\n\n".join(r(n) for n in ns)
    if with_fu:
        b += "\n\n---\n\n" + fu.replace("# 訳者による付録", "## 訳者による付録", 1).replace("\n## 一", "\n### 一").replace("\n## 二", "\n### 二").replace("\n## 三", "\n### 三")
    txt = f"{top}\n---\n\n{b}\n\n{TAIL}"
    (D / f"note用/{T}_note_{k}.md").write_text(txt, encoding="utf-8")
    print(k, len(txt), ns[0], ns[-1])
print("full", len(full))
