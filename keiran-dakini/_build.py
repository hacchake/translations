"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿1本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "渓嵐拾葉集_巻三十九"
N = 1
KANJI = "〇一二三四五六七八九"
SUB = ["巻第三十九　吒天法――常行堂の摩多羅神、稲荷と如意宝珠、即位灌頂と狐"]
IMG0 = []
URL = [""]
# 過去の関連する投稿
REL = [
    ("『玄旨壇秘鈔』　第一回（摩多羅神を本尊とする玄旨帰命壇の入壇作法）", "https://note.com/magic_pothos3723/n/na648753b1850"),
    ("『玄旨壇秘鈔』　第二回（玄旨重大事）", "https://note.com/magic_pothos3723/n/n70b2a31e7ad7"),
    ("『修験聖典』吒枳尼天秘法　附 辰狐王菩薩法", "https://note.com/magic_pothos3723/n/n35bfb2b4c119"),
    ("『法流伝授切紙類集』（修験の呪符とまじない）", "https://note.com/magic_pothos3723/n/n6255c0894646"),
    ("宥快『宝鏡鈔』（立川流と文観）", "https://note.com/magic_pothos3723/n/na85fee15faf7"),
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
hon = ["光宗『渓嵐拾葉集』巻第三十九　翻刻（底本：『大正新脩大蔵経』第七十六巻 No.2410、SAT大正新脩大藏經テキストデータベースによる）"]
for i, b in enumerate(body, 1):
    hon.append(f"\n\n第{KANJI[i]}回分")
    for line in b.split("\n"):
        if line.startswith("## "):
            hon.append("\n【" + line[3:] + "】\n")
        elif line.startswith("> "):
            hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")


def links(k):
    return "## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


TAIL = """---

## 出典

> 光宗『渓嵐拾葉集』巻第三十九。『大正新脩大蔵経』第七十六巻（大正新脩大蔵経刊行会、一九三一年）No.2410、六三一〜六三三ページ。本文は SAT大正新脩大藏經テキストデータベース（東京大学）により、図版は同データベースの紙面画像による。
> 翻刻の確認・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#渓嵐拾葉集 #摩多羅神 #吒枳尼天 #天台宗 #稲荷 #密教 #現代語訳
"""
(D / "note用").mkdir(exist_ok=True)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】光宗『渓嵐拾葉集』{sub}\n\n{info}\n\n{about}"
    txt = top + "\n\n" + links(k) + "\n\n---\n\n" + b + "\n\n---\n\n" + fu + "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
