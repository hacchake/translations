"""draft/ の訳文と src/ の翻刻から、全訳ファイル・翻刻テキスト・note 用原稿4本を生成する。

draft の {{開始文字列}} は、src/本文N.txt のその位置から次の段の手前までの原文に置き換える。
見出しの「@」は通し番号に置き換える。巻の内題は DAI から入れる。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "役行者縁起"
KANJI = "〇一二三四五六七八九"
SUB = [
    "第一回　上巻の一　岩橋と一言主",
    "第二回　上巻の二　伊豆へ流された行者",
    "第三回　中巻　虎になった行者と、泰澄大師",
    "第四回　下巻　雷を縛り、一言主を解く",
]
# 各回に入れる src/draft の番号
PART = [[1], [2], [3], [4]]
# 各回の note の URL（下書きを作って決まったら入れる）
URL = [
    "https://note.com/magic_pothos3723/n/naa790a48e87e",
    "https://note.com/magic_pothos3723/n/n0a265439bbb4",
    "https://note.com/magic_pothos3723/n/n0efe577ce721",
    "https://note.com/magic_pothos3723/n/n8da789277833",
]
# 過去の関連する投稿
REL = [
    ("熊沢蕃山『三輪物語』　巻八（役の行者の記述あり）", "https://note.com/magic_pothos3723/n/n2c3a461b4eed"),
    ("諦忍『天狗名義考』　その一", "https://note.com/magic_pothos3723/n/ne59bd0fdfc63"),
    ("諦忍『天狗名義考』　その二", "https://note.com/magic_pothos3723/n/n3f3b2a5e1fa8"),
    ("横山潤『五嶽真形図集』", "https://note.com/magic_pothos3723/n/n26dd05e80819"),
    ("大石凝真素美『弥勒出顕成就経』　第四回（役の行者の記述あり）", "https://note.com/magic_pothos3723/n/n92a9510d4062"),
]
# 各巻の内題と尾題
DAI = {1: ("役行者縁記　上", ""), 2: ("", ""), 3: ("役行者縁起中", ""), 4: ("役行者縁起下", "")}
# 段の頭に入れる図版（src 番号、開始文字列、画像、説明）
FIG = [
    (1, "@一　", "jo05", "岩屋にこもる役の行者（底本　上巻）"),
    (1, "@二　", "jo07", "岩を引く鬼神たち（底本　上巻）"),
    (1, "しかるに一言主、そのかたち", "jo09", "縛られた一言主と、行者（底本　上巻）"),
    (1, "されば夜ごとに出て昼は", "jo12", "書を前に、横たわる女（底本　上巻）"),
    (1, "@五　", "jo14", "魯班と、渭の神（底本　上巻）"),
    (1, "@六　", "jo16", "始皇帝と、海の石柱（底本　上巻）"),
    (1, "@七　", "jo19", "松の木に飛びうつる女房（底本　上巻）"),
    (2, "@八　", "jo21", "軍勢と、空中の行者（底本　上巻）"),
    (2, "@九　", "jo23", "南殿の庭に引き据えられた母（底本　上巻）"),
    (2, "折ふしくろ雲うづまき", "jo26", "伊豆へ向かう舟（底本　上巻）"),
    (2, "後には、人〳〵番をもなせそ", "jo28", "富士と、空を行く行者（底本　上巻）"),
    (2, "@十二　", "jo29", "箕面の滝（底本　上巻）"),
    (2, "@十二　", "jo30", "寺と塔（底本　上巻の終わり）"),
    (3, "あまたの虎はさきにかへる", "chu07", "虎に法華経を説く道昭（底本　中巻）"),
    (3, "義睿すなはち礼拝をなしていはく", "chu10", "仙人と、童子と、義睿（底本　中巻）"),
    (3, "義睿〓〓いとま申て", "chu13", "空を飛ぶ水瓶（底本　中巻）"),
    (3, "持統天わう六年に", "chu16", "道昭と、天蓋のある童子（底本　中巻）"),
    (3, "かくて十四のとし", "chu19", "越知山の童子と、あとをつける兄（底本　中巻）"),
    (3, "さるほどに、此山のうちにこそ", "chu21", "臥の行者と、僧たち（底本　中巻）"),
    (4, "しかるにみかどの御なう", "ge06", "帝のために祈る泰澄（底本　下巻）"),
    (4, "泰澄はかまへておそれを", "ge09", "雷と、お経を読む泰澄（底本　下巻）"),
    (4, "泰澄きこしめして、只今", "ge12", "雲に乗る童子と、わき出た水（底本　下巻）"),
    (4, "遠方の峯よりも又", "ge15", "柴をいただく女と、泰澄（底本　下巻）"),
    (4, "おりふしこよひは雪ふりて", "ge18", "柴を焚く庵（底本　下巻）"),
    (4, "かのかづらきの神すがた", "ge21", "巻末と刊記（底本　下巻）"),
]
IMG0 = [("hyoshi", "上巻の表紙（底本）"), ("mokuroku", "上巻の目録（底本）"), ("kanto", "上巻の本文の初め（底本）")]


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
        ps = [x.strip().removeprefix("@") for x in src[a:b].split("\n") if x.strip()]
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
hon = [f"{T}　翻刻（底本：貞享五年刊『役行者縁起』上・中・下、国立国会図書館デジタルコレクション pid/2567367〜2567369）"]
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

> 浅井了意『役行者縁起』上・中・下（京、菱屋治兵衛、貞享五年〈一六八八年〉）。国立国会図書館デジタルコレクション、info:ndljp/pid/2567367、2567368、2567369。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#役行者 #修験道 #葛城山 #一言主 #仮名草子 #古典 #現代語訳
"""


def links(k):
    """全回の相互リンクと、関連する投稿のリンク"""
    s = "## 全四回のリンク\n\n"
    s += "\n".join(f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1] or '（URL未定）'}") for n, x in enumerate(SUB, 1))
    return s + "\n\n## 関連する投稿\n\n" + "\n".join(f"- {a}　{u}" for a, u in REL)


for k, (sub, b) in enumerate(zip(SUB, body), 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】浅井了意『{T}』　{sub}\n\n"
    if k == 1:
        top += f"{img0}\n\n{info}\n\n{about}\n\n{links(k)}"
    else:
        top += f"{info}\n\n全四回のうち第{KANJI[k]}回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。姿かたちや女性について、当時の考え方を含みます。史料として省かずに訳しました。訳者は肯定しません。\n\n{links(k)}"
    txt = top + "\n\n---\n\n" + b
    if k < 4:
        txt += f"\n\n---\n\n次回は、{SUB[k]}です。"
    else:
        txt += "\n\n---\n\n" + fu
    txt += "\n\n---\n\n" + links(k)
    (D / f"note用/{T}_note_{k}.md").write_text(txt + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
