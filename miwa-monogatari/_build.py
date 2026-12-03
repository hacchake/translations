"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿8本を生成する。

draft の {{開始文字列}} は、src/巻N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "三輪物語"
KANJI = "〇一二三四五六七八九"
SUB = [
    "巻一　十五夜の三輪山、泰伯と三種の神器",
    "巻二　公家の衰えと、失われた楽",
    "巻三　海幸山幸と、三種の神器の徳",
    "巻四　源氏物語と、音楽の心",
    "巻五　絵の教え、茅葺きの家、皇子の学校",
    "巻六　宗廟と社稷、貧しい神と富む仏",
    "巻七　公家と武家、仏法は日本の法か",
    "巻八　山を社とする神、稲荷と狐、遊民",
]


def num(n):
    if n < 10:
        return KANJI[n]
    if n >= 100:
        return "百" + (num(n - 100) if n > 100 else "")
    t, o = divmod(n, 10)
    return ("" if t == 1 else KANJI[t]) + "十" + (KANJI[o] if o else "")


def paras(s):
    """話し手の切れ目の「と、段落の印¶で分ける"""
    return [x for x in re.split(r"(?=「)|¶", s) if x.strip()]


count = 0


def load(i):
    global count
    src = (D / f"src/巻{i}.txt").read_text(encoding="utf-8").strip()
    t = (D / f"draft/0{i}.md").read_text(encoding="utf-8").strip().removesuffix("---").strip()
    keys = re.findall(r"^\{\{(.+?)\}\}$", t, flags=re.M)
    pos = [src.index(k) for k in keys]
    assert all(src.count(k) == 1 for k in keys), i
    assert pos[0] == 0 and pos == sorted(pos), i
    assert len(keys) == len(re.findall(r"^## @　", t, flags=re.M)), i
    for k, a, b in zip(keys, pos, pos[1:] + [len(src)]):
        q = "\n>\n".join("> " + x for x in paras(src[a:b]))
        t = t.replace("{{" + k + "}}", f"**原文**\n\n{q}\n\n**現代語訳**")

    def f(_):
        global count
        count += 1
        return "## " + num(count) + "　"

    return re.sub(r"^## @　", f, t, flags=re.M)


head = (D / "draft/head.md").read_text(encoding="utf-8").strip()
info, about = head.split("\n", 1)[1].strip().split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = [load(i) for i in range(1, 9)]
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

full = head + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n\n---\n\n" + fu + "\n"
assert "{{" not in full
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：山本信哉編『神道叢説』、国立国会図書館デジタルコレクション pid/1024869・992876）"]
for i, b in enumerate(body, 1):
    hon.append(f"\n\n巻{KANJI[i]}")
    for line in b.split("\n"):
        if line.startswith("## "):
            hon.append("\n【" + line[3:] + "】\n")
        elif line.startswith("> "):
            hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

# 各回の note の URL
URL = [
    "https://note.com/magic_pothos3723/n/n84edfcbb1dcc",
    "https://note.com/magic_pothos3723/n/naa0dc0ca28b0",
    "https://note.com/magic_pothos3723/n/nb8253995eee0",
    "https://note.com/magic_pothos3723/n/ncf0e269551da",
    "https://note.com/magic_pothos3723/n/n97c06aa696ca",
    "https://note.com/magic_pothos3723/n/nab0baa12b8b6",
    "https://note.com/magic_pothos3723/n/nfbe7f2ae25ef",
    "https://note.com/magic_pothos3723/n/n2c3a461b4eed",
]


def with_links(txt, k):
    """全回の相互リンクを、最初の段の前と末尾に入れる"""
    s = "## 全八回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1]}") for n, x in enumerate(SUB, 1)
    )
    return txt.replace("\n\n---\n\n", f"\n\n{s}\n\n---\n\n", 1) + "\n\n---\n\n" + s


TAIL = """---

## 出典

> 熊沢蕃山『三輪物語』。山本信哉編『神道叢説』（国書刊行会、一九一一年）所収。国立国会図書館デジタルコレクション、info:ndljp/pid/1024869、info:ndljp/pid/992876。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#三輪物語 #熊沢蕃山 #神道 #大神神社 #儒教 #江戸時代 #現代語訳
"""
IMG = "![『三輪物語』巻第一の巻頭（山本信哉編『神道叢説』、国立国会図書館デジタルコレクション）](images/kanto.jpg)"
toc = "## 全八回の内容\n\n" + "\n".join("- " + s for s in SUB)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】熊沢蕃山『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{IMG}\n\n{info}\n\n{about}\n\n{toc}"
    else:
        top += f"{info}\n\n全八回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。〔　〕は底本の注で、「信哉云」は編者の山本信哉の注です。原文の「は、話し手の切れ目を示す底本の印で、閉じる括弧はありません。はげしい仏教批判や差別的な言い方も、史料として省かずに訳しました。訳者が肯定するものではありません。"
    txt = top + "\n\n---\n\n" + b
    if k < 8:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    (D / f"note用/{T}_note_{k}.md").write_text(with_links(txt, k) + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
