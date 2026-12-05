"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿5本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。経の題・訳者名・尾題は DAI から入れる。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "弥勒六部経"
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　弥勒、天に上る（上生経）",
    "第二回　弥勒、世に下る（羅什訳下生経・来時経）",
    "第三回　詩でうたう弥勒と、魔王の喜び（義浄訳・竺法護訳）",
    "第四回　成仏経　上　未来の都と、弥勒の悟り",
    "第五回　成仏経　下　大迦葉、衣を渡す",
]
# 各回に入れる src/draft の番号
PART = [[1], [2, 3], [4, 5], [6], [7]]
# 各回の note の URL（下書きを作って決まったら入れる）
URL = [
    "https://note.com/magic_pothos3723/n/n250c2b1b5049",
    "https://note.com/magic_pothos3723/n/n7396532cd457",
    "https://note.com/magic_pothos3723/n/nf7552754fa1d",
    "https://note.com/magic_pothos3723/n/n109c540435c4",
    "https://note.com/magic_pothos3723/n/n8de490506e21",
]
# 過去の関連する投稿
REL = [
    ("弥勒三部経　第一回　観弥勒菩薩上生兜率天経（大正蔵による訳）", "https://note.com/magic_pothos3723/n/nee85793d9e71"),
    ("弥勒三部経　第二回　弥勒下生経（大正蔵による訳）", "https://note.com/magic_pothos3723/n/n360b6798bf26"),
    ("弥勒三部経　第三回　弥勒大成仏経（前半）", "https://note.com/magic_pothos3723/n/ncd8ba9e9c2cd"),
    ("弥勒三部経　第四回　弥勒大成仏経（後半）", "https://note.com/magic_pothos3723/n/n01ca40392970"),
    ("大石凝真素美『弥勒出顕成就経』　第一回", "https://note.com/magic_pothos3723/n/nb801be2b0d10"),
    ("大石凝真素美『弥勒出顕成就経』　第二回　五十六億七千万年の謎解き", "https://note.com/magic_pothos3723/n/n7f0019f31e0d"),
    ("大石凝真素美『弥勒出顕成就経』　第三回", "https://note.com/magic_pothos3723/n/n90282801776b"),
    ("大石凝真素美『弥勒出顕成就経』　第四回", "https://note.com/magic_pothos3723/n/n92a9510d4062"),
]
# 各経の題と訳者名、尾題（src には本文だけを置く）
DAI = {
    1: ("仏説観弥勒菩薩上生兜率天経　宋居士沮渠京声訳", "仏説観弥勒菩薩上生兜率天経"),
    2: ("仏説弥勒下生経　姚秦三蔵法師鳩摩羅什", "仏説弥勒下生経"),
    3: ("仏説弥勒来時経　失訳師名開元録附東晋第四訳", "仏説弥勒来時経"),
    4: ("仏説弥勒下生成仏経　唐武周三蔵法師義浄奉制第六訳", "仏説弥勒下生成仏経"),
    5: ("仏説観弥勒菩薩下生経　西晋月氏三蔵竺法護単訳", "仏説観弥勒菩薩下生経"),
    6: ("仏説弥勒成仏経　姚秦三蔵法師鳩摩羅什訳", ""),
    7: ("", "仏説弥勒成仏経畢"),
}
# 段の頭に入れる図版（src 番号、開始文字列、画像、説明）
FIG = [
    (1, "如是我聞", "kanto", "巻頭の一面（底本　乾）"),
    (7, "仏告舎利弗我滅度後", "kanki", "巻末と刊記（底本　坤）"),
]
IMG0 = [("hyoshi", "乾の表紙（底本）"), ("hyoshi_kon", "坤の表紙（底本）"), ("mirokusonzo", "「弥勒尊像」（底本　乾の巻頭図）")]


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
    src = (D / f"src/本文{i}.txt").read_text(encoding="utf-8").strip()
    t = (D / f"draft/0{i}.md").read_text(encoding="utf-8").strip().removesuffix("---").strip()
    keys = re.findall(r"^\{\{(.+?)\}\}$", t, flags=re.M)
    for k in keys:
        assert src.count(k) == 1, (i, k, src.count(k))
    pos = [src.index(k) for k in keys]
    assert pos[0] == 0 and pos == sorted(pos), i
    assert len(keys) == len(re.findall(r"^## @　", t, flags=re.M)), i
    for k, a, b in zip(keys, pos, pos[1:] + [len(src)]):
        ps = [src[a:b].strip("　")]
        if a == 0 and DAI[i][0]:
            ps.insert(0, DAI[i][0])
        if b == len(src) and DAI[i][1]:
            ps.append(DAI[i][1])
        q = "\n>\n".join("> " + x for x in ps)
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
body = ["\n\n---\n\n".join(load(i) for i in ps) for ps in PART]
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

img0 = "\n\n".join(f"![{c}](images/{g}.jpg)" for g, c in IMG0)
full = head + "\n\n" + img0 + "\n\n" + "\n\n".join(f"---\n\n# {s}\n\n{b}" for s, b in zip(SUB, body)) + "\n\n---\n\n" + fu + "\n"
assert "{{" not in full
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：明治十三年堺版『仏説弥勒六部経』乾・坤、国立国会図書館デジタルコレクション pid/818122・818123）"]
for s, b in zip(SUB, body):
    hon.append(f"\n\n〔{s}〕")
    for line in b.split("\n"):
        if line.startswith("## "):
            hon.append("\n【" + line[3:] + "】\n")
        elif line.startswith("> "):
            hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

TAIL = """---

## 出典

> 『仏説弥勒六部経』乾・坤（祥園照尊翻刻出版、堺、明治十三年〈一八八〇年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/818122、info:ndljp/pid/818123。図版も同館の公開画像による。翻刻の突き合わせに、CBETA の大正新脩大蔵経の本文を使った。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#弥勒菩薩 #弥勒 #仏教 #お経 #仏典 #現代語訳 #明治時代
"""


def links(k):
    """全回の相互リンクと、関連する投稿のリンク"""
    s = "## 全五回のリンク\n\n"
    s += "\n".join(f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1))
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】『仏説{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}\n\n{links(k)}"
    else:
        top += f"{info}\n\n全五回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。女性をおとしめる文など、古い経典の価値観を含みます。史料として省かずに訳しました。訳者は肯定しません。\n\n{links(k)}"
    txt = top + "\n\n---\n\n" + b
    if k < 5:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
