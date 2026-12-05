"""draft/ の訳文（_fill.py で原文を差しこみ済み）から、全訳ファイルと note 用原稿4本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "弥勒三部経"
N = 4
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　観弥勒菩薩上生兜率天経――兜率天の宮殿と、弥勒に会うための観",
    "第二回　弥勒下生経――翅頭城の未来と、龍華三会",
    "第三回　弥勒大成仏経（前半）――翅頭末城の荘厳と、龍華樹下の成道",
    "第四回　弥勒大成仏経（後半）――三会の説法と、迦葉が守った釈迦の衣",
]
# 各回の note の URL（下書きを作って決まったら入れる）
URL = [
    "https://note.com/magic_pothos3723/n/nee85793d9e71",
    "https://note.com/magic_pothos3723/n/n360b6798bf26",
    "https://note.com/magic_pothos3723/n/ncd8ba9e9c2cd",
    "https://note.com/magic_pothos3723/n/n01ca40392970",
]
# 過去の関連する投稿
REL = [
    ("『仏説弥勒六部経』　第一回　弥勒、天に上る（上生経）", "https://note.com/magic_pothos3723/n/n250c2b1b5049"),
    ("『仏説弥勒六部経』　第二回　弥勒、世に下る（羅什訳下生経・来時経）", "https://note.com/magic_pothos3723/n/n7396532cd457"),
    ("『仏説弥勒六部経』　第三回　詩でうたう弥勒と、魔王の喜び（義浄訳・竺法護訳）", "https://note.com/magic_pothos3723/n/nf7552754fa1d"),
    ("『仏説弥勒六部経』　第四回　成仏経　上　未来の都と、弥勒の悟り", "https://note.com/magic_pothos3723/n/n109c540435c4"),
    ("『仏説弥勒六部経』　第五回　成仏経　下　大迦葉、衣を渡す", "https://note.com/magic_pothos3723/n/n8de490506e21"),
    ("『金剛峯寺建立修行縁起』　第二回（空海の入定と弥勒信仰）", "https://note.com/magic_pothos3723/n/n849d3b3ddd36"),
    ("『金剛峯寺建立修行縁起』　第一回", "https://note.com/magic_pothos3723/n/nf56faea4e158"),
    ("『龍樹五明論』　第一回（大正蔵の呪術書）", "https://note.com/magic_pothos3723/n/n06302dbc8cf3"),
    ("『弘法大師全集』巻十四　第一回（伝空海の小品集）", "https://note.com/magic_pothos3723/n/n2116fc584e93"),
]

HEAD = """# 弥勒三部経の現代語訳

- 底本：『大正新脩大蔵経』第十四巻 No.452『観弥勒菩薩上生兜率天経』（沮渠京声訳）、No.453『弥勒下生経』（竺法護訳とされる）、No.456『弥勒大成仏経』（鳩摩羅什訳）。本文と句読点は CBETA 電子仏典（CBETA 2025）による。
- 現代語訳・訳注：人工知能（Claude Opus 5.5）"""

ABOUT = """## 弥勒三部経について

　弥勒（みろく）菩薩は、釈迦の次にこの世に現れて仏となる「未来仏」です。いまは兜率天（とそつてん）という天にいて、はるか未来――経によれば五十六億年あまりのち――に人間の世界に下り、龍華樹（りゅうげじゅ）の下で覚りを開き、三度の大説法によって数えきれない人々を救う、とされています。梵語のマイトレーヤは「慈しみの者」の意味で、漢訳では「慈氏」「慈尊」とも呼ばれます。救世主を待つ信仰として、中国・朝鮮・日本で大きな流れになりました。

　その弥勒信仰のもとになったのが、次の三つの経で、あわせて「弥勒三部経」と呼ばれます。

- **『観弥勒菩薩上生兜率天経』（上生経）**：弥勒が死後に兜率天に生まれるありさまと、兜率天の宮殿の荘厳、そして人が兜率天に生まれて弥勒に会うための行いを説きます。（第一回）
- **『弥勒下生経』（下生経）**：はるかな未来、豊かで平和になった世界に弥勒が生まれ、仏となり、龍華三会を開くことを説きます。（第二回）
- **『弥勒大成仏経』（大成仏経）**：下生経の内容を大きくふくらませ、未来の都の荘厳、弥勒の出家と成道、三会の説法、そして山中で禅定に入って釈迦の衣を守っていた摩訶迦葉と弥勒の出会いを、詳しく描きます。（第三回・第四回）

　兜率天に生まれて弥勒に会いたいと願う「上生」の信仰と、弥勒がこの世に下りて来る日を待つ「下生」の信仰は、日本でも奈良時代から広く行われました。空海が高野山で入定して弥勒の下生を待っているという信仰も、この流れの中にあります。

　この連載では、三部経の全文を現代語に訳しました。

## 読むための約束

- **原文**は『大正新脩大蔵経』の本文を CBETA 電子仏典から取り、句読点も CBETA のものをそのまま用いました。異読は CBETA の採る本文（大正蔵の本文）に従いました。〈 〉は割注です。［0418b］は大正蔵の頁と段です。
- 段落の区切りと見出しは訳者がつけました。
- **現代語訳**のあとに**訳注**をつけました。意味のとりにくい箇所は「推して訳した」「未詳」と断っています。
- 偈（韻文）は、意味のまとまりで行を分けて訳しました。
- 見出しの番号は第一回からの通し番号です。
- 渡辺照宏『愛と平和の象徴　弥勒経』（筑摩書房「現代人の仏教」、一九六六年）に、弥勒経典の現代語訳が含まれている可能性があります（訳者は未見）。この連載はそれとは別に、原文から新しく訳したものです。"""


def num(n):
    if n < 10:
        return KANJI[n]
    t, o = divmod(n, 10)
    return ("" if t == 1 else KANJI[t]) + "十" + (KANJI[o] if o else "")


count = 0


def load(i):
    global count
    t = (D / f"draft/0{i}.md").read_text(encoding="utf-8").strip().removesuffix("---").strip()
    assert "{{" not in t, i
    secs = re.split(r"(?m)^(?=## @　)", t)
    out = []
    for s in secs:
        if not s.strip():
            continue
        count += 1
        s = "## " + num(count) + "　" + s[len("## @　"):]
        out.append(s.strip())
    return "\n\n".join(out)


body = [load(i) for i in range(1, N + 1)]

full = HEAD + "\n\n" + ABOUT + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

TAIL = """---

## 出典

> 『大正新脩大蔵経』第十四巻 No.452・No.453・No.456。本文は CBETA 電子仏典（https://www.cbeta.org/）による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#弥勒 #弥勒菩薩 #仏教 #仏典 #お経 #古典 #現代語訳
"""


def links(k):
    """全回の相互リンクと、関連する投稿のリンク"""
    s = f"## 全{KANJI[N]}回のリンク\n\n"
    s += "\n".join(f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1))
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


info = HEAD.split("\n", 1)[1].strip()
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【現代語訳】弥勒三部経　{sub}\n\n"
    if k == 1:
        top += f"{info}\n\n{ABOUT}\n\n{links(k)}"
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。三部経の解説と「読むための約束」は第一回に載せています。原文は『大正新脩大蔵経』の本文（CBETA 電子仏典による）、〈 〉は割注、［ ］は大正蔵の頁です。番号は第一回からの通し番号です。\n\n{links(k)}"
    txt = top + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
