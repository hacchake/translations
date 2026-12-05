"""draft/ の訳文（_fill.py で原文を差しこみ済み）から、全訳ファイルと note 用原稿9本を生成する。

見出しの「@」は通し番号に置き換える。図版は FIG の見出しをもつ段の「**原文**」の前に入れる。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "弘法大師全集巻十三"
N = 9
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　胎蔵備在次第――胎蔵曼荼羅の諸尊を順に供養する",
    "第二回　備在次第――もう一つの胎蔵の次第",
    "第三回　胎蔵界吽字次第――吽字による胎蔵の次第",
    "第四回　求聞持次第――虚空蔵菩薩の記憶の法",
    "第五回　仁王般若経念誦次第――護国の経の修法",
    "第六回　守護国界経念誦次第・舎利法・持宝金剛念誦次第",
    "第七回　双身毘沙門法・六種外護摩略記",
    "第八回　護摩次第・観内護摩・法身三密観図",
    "第九回　五大明王義・納涼房次第・不動尊功能",
]
# 各回の note の URL（下書きを作って決まったら入れる）
URL = [
    "https://note.com/magic_pothos3723/n/n980d5cbdf015",
    "https://note.com/magic_pothos3723/n/n1c678b2dd4f6",
    "https://note.com/magic_pothos3723/n/n1ed7705a8d3e",
    "https://note.com/magic_pothos3723/n/n7eecc2cd7682",
    "https://note.com/magic_pothos3723/n/nc06058fbb471",
    "https://note.com/magic_pothos3723/n/nb89bf7ecf430",
    "https://note.com/magic_pothos3723/n/n2c2562e22a2d",
    "https://note.com/magic_pothos3723/n/ncaf1482b7475",
    "https://note.com/magic_pothos3723/n/na1434bb27cc6",
]
# 過去の関連する投稿
REL = [
    ("『弘法大師全集』巻十四　第一回（伝空海の小品集）", "https://note.com/magic_pothos3723/n/n2116fc584e93"),
    ("『弘法大師全集』巻十四　第五回（理趣摩訶衍・虚空蔵七日成就秘法ほか）", "https://note.com/magic_pothos3723/n/n5a743eccf706"),
    ("『弘法大師全集』巻十四　第六回（講式と祭文）", "https://note.com/magic_pothos3723/n/nec2da13bb780"),
    ("『龍樹五明論』　第一回", "https://note.com/magic_pothos3723/n/n06302dbc8cf3"),
]
# 図版（回、見出しの一部、画像、説明）
FIG = [
    (3, "胎蔵界吽字次第（六）", "k13_072r", "十二字布置図（底本　百三十六頁）"),
    (5, "仁王般若経念誦次第（六）", "k13_100r", "陀羅尼字輪（底本　百九十二頁）"),
    (8, "法身三密観図　四十", "k13_145r", "法身身密観図（底本　二百八十二頁）"),
    (8, "法身三密観図　四十", "k13_145l", "法身語密観図（底本　二百八十三頁）"),
    (8, "法身三密観図　四十", "k13_146r", "法身心密観図（底本　二百八十四頁）"),
]

HEAD = """# 『弘法大師全集』巻第十三　伝空海の修法次第の翻刻と現代語訳

- 底本：祖風宣揚会編『弘法大師全集』巻第十三（明治四十三年〈一九一〇年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/819278。
- 翻刻・現代語訳・訳注：人工知能（Claude Opus 5.5）"""

ABOUT = """## この本について

　明治の末に祖風宣揚会が編んだ『弘法大師全集』は、空海の著作を集めた全集です。その巻第十三は「事相部」の一冊で、密教の修法の手順書――「次第」とよばれるもの――を集めています。どの印を結び、どの真言を何遍となえ、心の中に何を観想するかを、行者のために一つずつ書き並べた実用の書です。

　空海の作と伝えられてきたものばかりですが、編者自身がたびたび「大師の御作ではあるまい」「後の人が加えたものだろう」と書き添えているように、多くは平安時代から後の真言僧たちが、空海の名のもとに伝えてきた次第です。それでも、胎蔵曼荼羅の諸尊を一尊ずつ供養していく『胎蔵備在次第』、記憶力を得るための『求聞持次第』、国を護る『仁王経』の修法、背中合わせの『双身毘沙門法』、火を焚く護摩、そして不動明王をめぐる『五大明王義』『不動尊功能』まで、密教の行の実際がよく残っています。奥書には、どの寺のどの僧がいつ写したかが記され、写本の旅のあとをたどることもできます。

　この連載では、巻第十三の全体を翻刻して訳しました。

## 読むための約束

- **原文**は底本の返り点・送り仮名・ルビを省き、句読点だけを残しました。字体は底本の旧字をできるだけ残しています。読めない字は〓としました。
- 梵字は、振り仮名から読めるものを〔梵：オン〕のようにカタカナで示し、読めないものは〔梵字〕〔梵字略〕としました。真言は訳さずに音のまま示しています。長い陀羅尼（おおむね二十字以上）は冒頭だけを示して略しました。
- 〈頭注：……〉は底本の上欄にある校異の注、〈……〉は割注です。
- **現代語訳**のあとに**訳注**をつけました。意味のとりにくい箇所は「推して訳した」「（？）」と断っています。同じ手順のくり返しや、別本の重複は、要点だけを訳したところがあります。そのときは訳文の中で断っています。
- 見出しの番号は第一回からの通し番号です。
- 図版は底本（国立国会図書館の公開画像）によります。"""


def num(n):
    if n < 10:
        return KANJI[n]
    if n >= 100:
        return "百" + (num(n - 100) if n > 100 else "")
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
        h = s.split("\n", 1)[0]
        figs = [(g, c) for n, k, g, c in FIG if n == i and k in h]
        if figs:
            fig = "".join(f"![{c}](images/{g}.jpg)\n\n" for g, c in figs)
            assert "**原文**" in s, h
            s = s.replace("**原文**", fig + "**原文**", 1)
        count += 1
        s = "## " + num(count) + "　" + s[len("## @　"):]
        out.append(s.strip())
    return "\n\n".join(out)


body = [load(i) for i in range(1, N + 1)]
assert sum(b.count("![") for b in body) == len(FIG)

full = HEAD + "\n\n" + ABOUT + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

TAIL = """---

## 出典

> 祖風宣揚会編『弘法大師全集』巻第十三（明治四十三年〈一九一〇年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/819278。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#空海 #弘法大師 #密教 #真言宗 #修法 #古典 #現代語訳
"""


def links(k):
    """全回の相互リンクと、関連する投稿のリンク"""
    s = f"## 全{KANJI[N]}回のリンク\n\n"
    s += "\n".join(f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1))
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


info = HEAD.split("\n", 1)[1].strip()
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】『弘法大師全集』巻十三　{sub}\n\n"
    if k == 1:
        top += f"{info}\n\n{ABOUT}\n\n{links(k)}"
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は第一回に載せています。原文は句読点だけを残した翻刻、読めない字は〓、梵字は〔梵：…〕または〔梵字〕です。番号は第一回からの通し番号です。\n\n{links(k)}"
    txt = top + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt), b.count("!["))
print("段数", count, "全体", len(full))
