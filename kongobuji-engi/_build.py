"""draft/ の訳文（_fill.py で原文を差しこみ済み）から、全訳ファイルと note 用原稿2本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "金剛峯寺建立修行縁起"
N = 2
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　誕生から帰朝まで――五筆和尚・飛行の三鈷・応天門の額",
    "第二回　高野山の開創から入定まで――犬飼と丹生明神・御遺告・入定",
]
# 各回の note の URL（下書きを作って決まったら入れる）
URL = [
    "https://note.com/magic_pothos3723/n/nf56faea4e158",
    "https://note.com/magic_pothos3723/n/n849d3b3ddd36",
]
# 過去の関連する投稿
REL = [
    ("『弘法大師全集』巻十四　第一回（伝空海の小品集）", "https://note.com/magic_pothos3723/n/n2116fc584e93"),
    ("『弘法大師全集』巻十四　第四回（太龍寺縁起・丹生大神宮之儀軌ほか）", "https://note.com/magic_pothos3723/n/neb9d08ba56ab"),
    ("『弘法大師全集』巻十三　第一回（伝空海の修法次第）", "https://note.com/magic_pothos3723/n/n980d5cbdf015"),
    ("『弘法大師全集』巻十三　第四回（求聞持次第）", "https://note.com/magic_pothos3723/n/n7eecc2cd7682"),
]

HEAD = """# 『金剛峯寺建立修行縁起』の翻刻と現代語訳

- 底本：『続群書類従』第二十八輯上（釈家部）巻第八百十七所収（続群書類従完成会、大正十五年〈一九二六年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/936489。
- 翻刻・現代語訳・訳注：人工知能（Claude Opus 5.5）"""

ABOUT = """## この縁起について

　『金剛峯寺建立修行縁起』は、高野山金剛峯寺の始まりと、開祖である空海（弘法大師）の一生を記した縁起です。末尾に康保五年（九六八）の日付があり、空海の入定から百三十年あまりのちに、高野山で書かれたものです。撰者は小野の仁海と伝えられてきましたが、年代が合わず、金剛峯寺の座主であった雅真の撰とする説が有力です。偽書ではありませんが、史実よりも伝説に重きをおいた大師伝です。

　ここには、のちに「お大師さま」の物語として広く知られる話が、早い形で数多く出てきます。唐の宮殿の壁に口と両手両足の五本の筆で書いた「五筆和尚」の話、文殊菩薩の化身の童子が水の上に龍の字を書く話、唐の浜から投げた三鈷杵が高野山の松にかかっていた「飛行三鈷」、応天門の額の点を筆を投げ上げて打った話、黒い犬を連れた猟師（狩場明神）と丹生明神が空海を高野山へ導いた話、そして、空海は死んだのではなく、弥勒菩薩の下生を待って今も禅定に入っているという入定の信仰です。

　縁起の本文のあとには、「堅師記」と宝塔供養の願文の断片、そして室町時代から江戸時代にかけての書写の奥書がついています。

　この連載では、全体を翻刻して訳しました。

## 読むための約束

- **原文**は底本の返り点・送り仮名を省き、句読点だけを残しました。字体は底本の旧字をできるだけ残しています。段落は訳者が分けました。
- 底本の傍注は、その字のあとに（惟カ）（滿イ）のように示しました。「カ」は校訂者の推定、「イ」は別本の異文、「マヽ」は原本のままの意です。底本が括弧で補った字は〔 〕で示しました。〈 〉は割注です。空海の梵名は〔梵字〕としました。
- **現代語訳**は傍注の読みを採ったところが多くあります。そのときは訳注で断りました。文意の取りにくい箇所は「（？）」「推して訳した」と断っています。
- **現代語訳**のあとに**訳注**をつけました。史実と違うところは、訳注で通説を示しました。
- 見出しの番号は第一回からの通し番号です。"""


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

> 『続群書類従』第二十八輯上（釈家部）巻第八百十七（続群書類従完成会、大正十五年〈一九二六年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/936489。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#空海 #弘法大師 #高野山 #密教 #縁起 #古典 #現代語訳
"""


def links(k):
    """全回の相互リンクと、関連する投稿のリンク"""
    s = f"## 全{KANJI[N]}回のリンク\n\n"
    s += "\n".join(f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1))
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


info = HEAD.split("\n", 1)[1].strip()
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】『金剛峯寺建立修行縁起』　{sub}\n\n"
    if k == 1:
        top += f"{info}\n\n{ABOUT}\n\n{links(k)}"
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。縁起の解説と「読むための約束」は第一回に載せています。原文は句読点だけを残した翻刻で、（〜カ）（〜イ）は底本の傍注、〔 〕は底本の補字、〈 〉は割注です。番号は第一回からの通し番号です。\n\n{links(k)}"
    txt = top + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
