"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿2本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "吒枳尼天秘法・辰狐王菩薩法"
N = 1
KANJI = "〇一二三四五六七八九"
SUB = [
    "全訳",
]
IMG0 = [("kanto", "「吒枳尼天秘法」の始まり（底本四九二ページ下段）")]
URL = [
    "https://note.com/magic_pothos3723/n/n35bfb2b4c119",
]
# 過去の関連する投稿
REL = [
    ("宥快『宝鏡鈔』　第一回　立川流と文観――宥快の破邪（文観の吒枳尼の法を非難する）", "https://note.com/magic_pothos3723/n/na85fee15faf7"),
    ("宥快『宝鏡鈔』　第二回　立河聖教目録と、三宝院の大事（辰狐王・吒枳尼天の名の書が並ぶ）", "https://note.com/magic_pothos3723/n/n8122abf97432"),
    ("『龍樹五明論』　第一回（符と呪の書）", "https://note.com/magic_pothos3723/n/n06302dbc8cf3"),
    ("『簠簋内伝金烏玉兎集』　その一（陰陽道の書）", "https://note.com/magic_pothos3723/n/nd3e00e8ea607"),
    ("『弘法大師全集』第十四輯　第一回（荒神・弁才天・大黒天などの祭文）", "https://note.com/magic_pothos3723/n/n2116fc584e93"),
]


def num(n):
    if n < 10:
        return KANJI[n]
    if n >= 100:
        return "百" + (num(n - 100) if n > 100 else "")
    t, o = divmod(n, 10)
    return ("" if t == 1 else KANJI[t]) + "十" + (KANJI[o] if o else "")


def paras(s):
    """段落の印¶で分ける"""
    return [x for x in s.split("¶") if x.strip()]


count = 0


def load(i):
    global count
    src = (D / f"src/本文{i}.txt").read_text(encoding="utf-8").strip()
    t = (D / f"draft/0{i}.md").read_text(encoding="utf-8").strip().removesuffix("---").strip()
    keys = re.findall(r"^\{\{(.+?)\}\}$", t, flags=re.M)
    pos = [src.find(k) for k in keys]
    bad = [k for k in keys if src.count(k) != 1]
    assert not bad, (i, bad)
    assert pos[0] == 0 and pos == sorted(pos), (i, pos)
    assert len(keys) == len(re.findall(r"^## @　", t, flags=re.M)), i
    for k, a, b in zip(keys, pos, pos[1:] + [len(src)]):
        q = "\n>\n".join("> " + x.strip() for x in paras(src[a:b]))
        t = t.replace("{{" + k + "}}", f"**原文**\n\n{q}\n\n**現代語訳**")

    def f(_):
        global count
        count += 1
        return "## " + num(count) + "　"

    return re.sub(r"^## @　", f, t, flags=re.M)


head = (D / "draft/head.md").read_text(encoding="utf-8").strip()
info, about = head.split("\n", 1)[1].strip().split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = [load(i) for i in range(1, N + 1)]
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

img0 = "\n\n".join(f"![{c}](images/{g}.jpg)" for g, c in IMG0)
full = head + "\n\n" + img0 + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n\n---\n\n" + fu + "\n"
assert "{{" not in full
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：『修験聖典』、国立国会図書館デジタルコレクション pid/1177304）"]
for i, b in enumerate(body, 1):
    hon.append(f"\n\n第{KANJI[i]}回分")
    for line in b.split("\n"):
        if line.startswith("## "):
            hon.append("\n【" + line[3:] + "】\n")
        elif line.startswith("> "):
            hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")


def links(k):
    if N == 1:
        return "## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)
    s = f"## 全{KANJI[N]}回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1)
    )
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


TAIL = """---

## 出典

> 『吒枳尼天秘法』『辰狐王菩薩法』。『修験聖典』（修験聖典編纂会、一九二七年）第五編所収。国立国会図書館デジタルコレクション、info:ndljp/pid/1177304。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#吒枳尼天 #稲荷 #修験道 #密教 #神仏習合 #呪術 #現代語訳
"""
toc = f"## 全{KANJI[N]}回の内容\n\n" + "\n".join("- " + s for s in SUB)
(D / "note用").mkdir(exist_ok=True)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}" + ("" if N == 1 else f"\n\n{toc}")
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。第二回は、底本では本文の前に置かれた目録です。並ぶ書名の多くは偽書・偽経です。"
    txt = top + "\n\n" + links(k) + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
