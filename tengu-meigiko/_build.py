"""draft/ の下書きから全訳ファイル・翻刻テキスト・note 用原稿2本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "天狗名義考"
KANJI = "〇一二三四五六七八九"


def num(n):
    if n < 10:
        return KANJI[n]
    t, o = divmod(n, 10)
    return ("" if t == 1 else KANJI[t]) + "十" + (KANJI[o] if o else "")


count = 0


def load(name):
    global count
    t = (D / f"draft/{name}.md").read_text(encoding="utf-8").strip()

    def f(_):
        global count
        count += 1
        return "## " + num(count) + "　"

    return re.sub(r"^## @　", f, t, flags=re.M)


head = (D / "draft/head.md").read_text(encoding="utf-8").strip()
rest = head.split("\n", 1)[1].strip()
info, about = rest.split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = {n: load(n) for n in ("01", "02", "03", "04", "05", "06")}

fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

full = head + "\n\n---\n\n" + "\n\n---\n\n".join([*body.values(), fu]) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：国立国会図書館デジタルコレクション pid/2540366、宝暦四年刊本）\n"]
for line in "\n".join(body.values()).split("\n"):
    if line.startswith("## "):
        hon.append("\n【" + line[3:] + "】\n")
    elif line.startswith("> "):
        hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

titles = {n: re.findall(r"^## (.+)$", t, flags=re.M) for n, t in body.items()}
PARTS = [
    ("その一　天狗の名義と経文", ["01", "02", "03", "04"], "![『天狗名義考』本文の巻頭（宝暦四年刊本、国立国会図書館デジタルコレクション）](images/kanto.jpg)"),
    ("その二　天狗の怪異談・善天狗・天狗星", ["05", "06"], "![『天狗名義考』の「善天狗」の段（宝暦四年刊本、国立国会図書館デジタルコレクション）](images/zentengu.jpg)"),
]
# 各回の note の URL
URL = [
    "https://note.com/magic_pothos3723/n/ne59bd0fdfc63",
    "https://note.com/magic_pothos3723/n/n3f3b2a5e1fa8",
]


def with_links(txt, k):
    """全回の相互リンクを、最初の段の前と末尾に入れる"""
    s = "## 全二回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1]}") for n, x in enumerate([x[0] for x in PARTS], 1)
    )
    return txt.replace("\n\n---\n\n", f"\n\n{s}\n\n---\n\n", 1) + "\n\n---\n\n" + s


TAIL = """---

## 出典

> 原著：諦忍『天狗名義考』（延享二年〈一七四五年〉自序、宝暦四年〈一七五四年〉刊）。底本：宝暦四年刊本（国立国会図書館デジタルコレクション、info:ndljp/pid/2540366）。図版も同本による。翻刻にあたり、国立国会図書館の全文テキストと、昭和十四年の翻刻本（壬生書院、同 pid/1446571）の文字起こしを参照した。
> 本稿は全文を翻刻・全訳し、二回に分けて掲載するものです。原著・底本とも保護期間が満了しています。翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#天狗名義考 #天狗 #妖怪 #諦忍 #江戸時代 #現代語訳 #古典
"""
toc = "## 目次\n\n" + "\n\n".join(
    f"**{sub}**\n\n" + "\n".join("- " + x for n in ns for x in titles[n]) for sub, ns, _ in PARTS
)
(D / "note用").mkdir(exist_ok=True)
for k, (sub, ns, img) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】諦忍『{T}』（一七五四年）{sub}\n\n{img}\n\n{info}\n\n"
    top += about.strip() + "\n\n" + toc if k == 1 else "全二回のうち第二回です。この本の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。「評ニ曰」は著者の諦忍の意見、〔　〕は原文の割注です。"
    txt = top + "\n\n---\n\n" + "\n\n---\n\n".join(body[n] for n in ns)
    if k == 1:
        txt += "\n\n---\n\n第二回では、師との約束で天狗になった僧、天狗に剣術を習った男、箱根の魔境などの怪異談と、仏法を守る「善天狗」、流星としての「天狗星」の段を訳します。"
    else:
        txt += "\n\n---\n\n" + fu
    txt = with_links(txt, k) + "\n\n" + TAIL
    (D / f"note用/{T}_note_{k}.md").write_text(txt, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
