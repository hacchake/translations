"""draft/ の下書きから全訳ファイル・翻刻テキスト・note 用原稿3本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "牛頭天王暦神辯"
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
info, about = head.split("\n", 1)[1].strip().split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = {n: load(n) for n in ("01", "02", "03", "04")}
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

full = head + "\n\n---\n\n" + "\n\n---\n\n".join([*body.values(), fu]) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：国立国会図書館デジタルコレクション pid/2538628）\n"]
for line in "\n".join(body.values()).split("\n"):
    if line.startswith("## "):
        hon.append("\n【" + line[3:] + "】\n")
    elif line.startswith("> "):
        hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

titles = {n: re.findall(r"^## (.+)$", t, flags=re.M) for n, t in body.items()}
PARTS = [
    ("その一　蘇民将来と簠簋内伝", ["01", "02"], "![『牛頭天王暦神辯』本文の巻頭（国立国会図書館デジタルコレクション）](images/kanto.jpg)"),
    ("その二　祇園社の歴史", ["03"], "![祇園の祭神と祭礼の始めの丁（『牛頭天王暦神辯』、国立国会図書館デジタルコレクション）](images/gion.jpg)"),
    ("その三　天野信景の牛頭天王弁", ["04"], "![天野信景『牛頭天王辨』の、神淵村の楊札の書式を写した丁（国立国会図書館デジタルコレクション）](images/yanagifuda.jpg)"),
]
# 各回の note の URL
URL = [
    "https://note.com/magic_pothos3723/n/n204efe197dcb",
    "https://note.com/magic_pothos3723/n/nde68f504ef9b",
    "https://note.com/magic_pothos3723/n/n9327eec1cdad",
]


def with_links(txt, k):
    """全回の相互リンクを、最初の段の前と末尾に入れる"""
    s = "## 全三回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1]}") for n, x in enumerate([x[0] for x in PARTS], 1)
    )
    return txt.replace("\n\n---\n\n", f"\n\n{s}\n\n---\n\n", 1) + "\n\n---\n\n" + s


TAIL = """---

## 出典

> 平田篤胤『牛頭天王暦神辯』（付録：天野信景『牛頭天王辨』）。伊吹廼屋塾蔵版。国立国会図書館デジタルコレクション、info:ndljp/pid/2538628。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#牛頭天王 #平田篤胤 #スサノオ #蘇民将来 #陰陽道 #祇園祭 #現代語訳
"""
toc = "## 目次\n\n" + "\n\n".join(
    f"**{sub}**\n\n" + "\n".join("- " + x for n in ns for x in titles[n]) for sub, ns, _ in PARTS
)
for k, (sub, ns, img) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】平田篤胤『{T}』　{sub}\n\n{img}\n\n{info}\n\n"
    top += about.strip() + "\n\n" + toc if k == 1 else f"全三回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。〔　〕は原文の割注です。"
    txt = top + "\n\n---\n\n" + "\n\n---\n\n".join(body[n] for n in ns)
    if k == 1:
        txt += "\n\n---\n\n第二回では、祇園社の由来と祭神、祭りの始まり、宝殿の下の龍の穴、神輿の道をめぐる記録を訳します。"
    elif k == 2:
        txt += "\n\n---\n\n第三回では、篤胤が先を越されたと知って巻末に付けた、天野信景『牛頭天王弁』の全文を訳します。"
    else:
        txt += "\n\n---\n\n" + fu
    (D / f"note用/{T}_note_{k}.md").write_text(with_links(txt, k) + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
