"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿4本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "弥勒出顕成就経"
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　◉（ス）の大元素と、三つの予言",
    "第二回　五十六億七千万年の謎解き",
    "第三回　至真の大度衡と、八つの物さし",
    "第四回　空の偈、五つの界、弥勒を待つ人々",
]
# 見出しの段の頭に入れる図版（回、見出しの開始文字列、画像、説明）
FIG = [
    (1, "弥勒出顕成就経", "zu1_tendosetsu", "「天動説、地球之成立」（底本の巻頭図）"),
    (1, "弥勒出顕成就経", "zu2_shumi", "「須弥之真家、即天動説、地球図也」（底本の巻頭図）"),
    (4, "○然るに。唯弥勒聖尊のみは。", "gokai", "五つの界を記したページ。活字にない記号が見える（底本86〜87ページ）"),
]
IMG0 = [("tobira", "扉（底本）"), ("kanto", "本文の巻頭（底本1ページ）")]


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
    pos = [src.index(k) for k in keys]
    assert all(src.count(k) == 1 for k in keys), i
    assert pos[0] == 0 and pos == sorted(pos), i
    assert len(keys) == len(re.findall(r"^## @　", t, flags=re.M)), i
    for k, a, b in zip(keys, pos, pos[1:] + [len(src)]):
        q = "\n>\n".join("> " + x for x in paras(src[a:b]))
        fig = "".join(f"![{c}](images/{g}.jpg)\n\n" for n, h, g, c in FIG if n == i and h == k)
        t = t.replace("{{" + k + "}}", f"{fig}**原文**\n\n{q}\n\n**現代語訳**")

    def f(_):
        global count
        count += 1
        return "## " + num(count) + "　"

    return re.sub(r"^## @　", f, t, flags=re.M)


head = (D / "draft/head.md").read_text(encoding="utf-8").strip()
info, about = head.split("\n", 1)[1].strip().split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = [load(i) for i in range(1, 5)]
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

img0 = "\n\n".join(f"![{c}](images/{g}.jpg)" for g, c in IMG0)
full = head + "\n\n" + img0 + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n\n---\n\n" + fu + "\n"
assert "{{" not in full
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：『大石凝翁全集』第三輯、国立国会図書館デジタルコレクション pid/925432）"]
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
    "https://note.com/magic_pothos3723/n/nb801be2b0d10",
    "https://note.com/magic_pothos3723/n/n7f0019f31e0d",
    "https://note.com/magic_pothos3723/n/n90282801776b",
    "https://note.com/magic_pothos3723/n/n92a9510d4062",
]


def with_links(txt, k):
    """全回の相互リンクを、最初の段の前と末尾に入れる"""
    s = "## 全四回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1]}") for n, x in enumerate(SUB, 1)
    )
    rel = "## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)
    return txt.replace("\n\n---\n\n", f"\n\n{s}\n\n---\n\n", 1) + "\n\n---\n\n" + s + "\n\n" + rel


# 過去の関連する投稿（末尾にだけ入れる）
REL = [
    ("大石凝真素美『仏説観弥勒下生経』　第一回　迦葉は空海、日本は浄土", "https://note.com/magic_pothos3723/n/na3cba68f4a25"),
    ("大石凝真素美『仏説観弥勒下生経』　第二回　竜華三会と、樹に餅がなる世", "https://note.com/magic_pothos3723/n/nbd408fe01a7a"),
    ("弥勒三部経　第二回　弥勒下生経（翅頭城の未来と、龍華三会）", "https://note.com/magic_pothos3723/n/n360b6798bf26"),
    ("『仏説弥勒六部経』　第一回　弥勒、天に上る（上生経）", "https://note.com/magic_pothos3723/n/n250c2b1b5049"),
]


TAIL = """---

## 出典

> 大石凝真素美『弥勒出顕成就経』。『大石凝翁全集』第三輯（国華教育社、一九二四年）所収。国立国会図書館デジタルコレクション、info:ndljp/pid/925432。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#大石凝真素美 #弥勒 #言霊 #古神道 #霊学 #明治時代 #現代語訳
"""
toc = "## 全四回の内容\n\n" + "\n".join("- " + s for s in SUB)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】大石凝真素美『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}\n\n{toc}"
    else:
        top += f"{info}\n\n全四回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。天皇中心の身分の説、外国や仏教への蔑視、病気を罪の報いとする説などがあります。史料として省かずに訳しました。根拠はなく、訳者は肯定しません。"
    txt = top + "\n\n---\n\n" + b
    if k < 4:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    (D / f"note用/{T}_note_{k}.md").write_text(with_links(txt, k) + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
