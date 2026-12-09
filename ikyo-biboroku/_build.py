"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿9本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "異境備忘録"
N = 9
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　仙界の鳥、天狗の飛行、幽界の刑場と都",
    "第二回　亡き子の霊、寅吉との再会、悪魔界の十二魔王",
    "第三回　日本の天狗の名簿、寅吉の失敗、幽霊が姿を作るとき",
    "第四回　天狗の雨乞い、震勢大力天狗、狐狸の天狗、南海の海苔",
    "第五回　仙界の失言事件、家運を示す天線、西洋の幽界",
    "第六回　紫微宮への参朝、地球一周、見知らぬ界で迷子、阿波の怨霊",
    "第七回　漁師岩蔵の異境話、偽のお札、弾除けの奇字、天狗の魔術",
    "第八回　夜道の魔物、天狗の飛行稽古と苦行、父・常磐の修行",
    "第九回　足摺山の神仏分離と怪異、紫微宮と神集岳の姿",
]
IMG0 = [("kanto", "『異境備忘録』の始まり（神道天行居刊本）。題の左に「水位　宮地堅磐謹述」")]
URL = [
    "https://note.com/magic_pothos3723/n/ne77ed9198090",
    "https://note.com/magic_pothos3723/n/nd863caa9530c",
    "https://note.com/magic_pothos3723/n/nbe3290be9b76",
    "https://note.com/magic_pothos3723/n/n68945c0841fb",
    "https://note.com/magic_pothos3723/n/n15bf0d4edfac",
    "https://note.com/magic_pothos3723/n/n8b76a88e15ed",
    "https://note.com/magic_pothos3723/n/ne0da96123984",
    "https://note.com/magic_pothos3723/n/ne66f62f0383f",
    "https://note.com/magic_pothos3723/n/n1f77e7d18447",
]
# 過去の関連する投稿
REL = [
    ("『玄旨壇秘鈔』　第一回（天台宗の秘密の灌頂と摩多羅神）", "https://note.com/magic_pothos3723/n/na648753b1850"),
    ("『法流伝授切紙類集』　第一回（修験道の切紙。九字や護符）", "https://note.com/magic_pothos3723/n/n6255c0894646"),
    ("『吒枳尼天秘法・辰狐王菩薩法』　全訳（密教の秘法）", "https://note.com/magic_pothos3723/n/n35bfb2b4c119"),
    ("浅井了意『役行者縁起』　第一回（修験道の開祖の伝記）", "https://note.com/magic_pothos3723/n/naa790a48e87e"),
    ("『宝鏡鈔』　前編（立川流を批判した書）", "https://note.com/magic_pothos3723/n/na85fee15faf7"),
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
hon = [f"{T}　翻刻（底本：『異境備忘録』神道天行居、一九四〇年、国立国会図書館デジタルコレクション pid/1101681）"]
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
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or 'URL未定'}") for n, x in enumerate(SUB, 1)
    )
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


TAIL = """---

## 出典

> 宮地水位『異境備忘録』。底本は神道天行居刊本（一九四〇年）。国立国会図書館デジタルコレクション、info:ndljp/pid/1101681。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#異境備忘録 #宮地水位 #天狗 #神仙道 #幽界 #仙境異聞 #現代語訳
"""
toc = f"## 全{KANJI[N]}回の内容\n\n" + "\n".join("- " + s for s in SUB)
(D / "note用").mkdir(exist_ok=True)
for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・全訳】宮地水位『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}\n\n{toc}"
    else:
        top += f"{info}\n\n全{KANJI[N]}回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。" + ("用語集は、この回の末尾に載せています。" if k == N else f"用語集は、第{KANJI[N]}回の末尾に載せています。")
    txt = top + "\n\n" + links(k) + "\n\n---\n\n" + b
    if k < N:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
