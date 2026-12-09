"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿2本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "玄旨壇秘鈔"
N = 2
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　上巻より　天台灌頂玄旨と、帰命壇の入壇作法",
    "第二回　下巻より　玄旨重大事――星と鏡と摩多羅神",
]
IMG0 = [("kanto", "『玄旨壇秘鈔』の始まり（『信仰叢書』一八ページ）")]
URL = [
    "https://note.com/magic_pothos3723/n/na648753b1850",
    "https://note.com/magic_pothos3723/n/n70b2a31e7ad7",
]
# 過去の関連する投稿
REL = [
    ("『宝鏡鈔』　前編（立川流を批判した書。同じ『信仰叢書』から）", "https://note.com/magic_pothos3723/n/na85fee15faf7"),
    ("『宝鏡鈔』　後編", "https://note.com/magic_pothos3723/n/n8122abf97432"),
    ("『吒枳尼天秘法・辰狐王菩薩法』　全訳（密教の秘法）", "https://note.com/magic_pothos3723/n/n35bfb2b4c119"),
    ("『法流伝授切紙類集』　第一回（修験道の切紙）", "https://note.com/magic_pothos3723/n/n6255c0894646"),
    ("浅井了意『役行者縁起』　第一回（修験道の開祖の伝記）", "https://note.com/magic_pothos3723/n/naa790a48e87e"),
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
body = [load(i) for i in range(1, N + 1) if (D / f"draft/0{i}.md").exists()]
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

img0 = "\n\n".join(f"![{c}](images/{g}.jpg)" for g, c in IMG0)
full = head + "\n\n" + img0 + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n\n---\n\n" + fu + "\n"
assert "{{" not in full
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：『信仰叢書』、国立国会図書館デジタルコレクション pid/1920305）"]
for i, b in enumerate(body, 1):
    hon.append(f"\n\n第{KANJI[i]}回分")
    for line in b.split("\n"):
        if line.startswith("## "):
            hon.append("\n【" + line[3:] + "】\n")
        elif line.startswith("> "):
            hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")


def links(k):
    s = f"## 全{KANJI[N]}回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1)
    )
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


TAIL = """---

## 出典

> 『玄旨壇秘鈔』（抄）。『信仰叢書』（国書刊行会、一九一五年）所収。国立国会図書館デジタルコレクション、info:ndljp/pid/1920305。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#摩多羅神 #玄旨帰命壇 #天台宗 #密教 #口伝法門 #宗教史 #現代語訳
"""
toc = f"## 全{KANJI[N]}回の内容\n\n" + "\n".join("- " + s for s in SUB)
(D / "note用").mkdir(exist_ok=True)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・抄訳】天台の秘密の灌頂『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}\n\n{toc}"
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。用語集は、この回の末尾に載せています。"
    txt = top + "\n\n" + links(k) + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
