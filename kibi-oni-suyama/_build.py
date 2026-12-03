"""draft/ の下書きから全訳ファイル・翻刻テキスト・note 用原稿2本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "吉備の鬼退治と陶山氏"
KANJI = "〇一二三四五六七八九"


def num(n):
    if n < 10:
        return KANJI[n]
    t, o = divmod(n, 10)
    return ("" if t == 1 else KANJI[t]) + "十" + (KANJI[o] if o else "")


count = 0


def load(name):
    global count
    t = (D / f"draft/{name}.md").read_text(encoding="utf-8").strip()

    def f(_):
        global count
        count += 1
        return "## " + num(count) + "　"

    return re.sub(r"^## @　", f, t, flags=re.M)


head = (D / "draft/head.md").read_text(encoding="utf-8").strip()
info, about = head.split("\n", 1)[1].strip().split("## この二つの話について", 1)
info, about = info.strip(), "## この二つの話について" + about
body = {n: load(n) for n in ("01", "02", "03")}
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

full = head + "\n\n---\n\n" + "\n\n---\n\n".join([*body.values(), fu]) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：国立国会図書館デジタルコレクション pid/1218638・766139・1913022・1912972）\n"]
for line in "\n".join(body.values()).split("\n"):
    if line.startswith("## "):
        hon.append("\n【" + line[3:] + "】\n")
    elif line.startswith("> "):
        hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

titles = {n: re.findall(r"^## (.+)$", t, flags=re.M) for n, t in body.items()}
PARTS = [
    ("その一　鬼城縁起と温羅", ["01", "02"], "![『鬼城縁起写』の巻頭（『吉備津彦神社史料 文書篇』昭和十一年、国立国会図書館デジタルコレクション）](images/kinojo-engi.jpg)"),
    ("その二　陶山城とニギハヤヒの子", ["03"], "![『古戦場備中府志』の「陶山城」の段（右頁の左端から左頁。『吉備群書集成』第五輯、昭和六年、国立国会図書館デジタルコレクション）](images/suyamajo.jpg)"),
]
# 各回の note の URL
URL = [
    "https://note.com/magic_pothos3723/n/n296fbc5bf1bf",
    "https://note.com/magic_pothos3723/n/nf9805fdc65fb",
]


def with_links(txt, k):
    """全回の相互リンクを、最初の段の前と末尾に入れる"""
    s = "## 全二回のリンク\n\n" + "\n".join(
        f"- {x}" + ("（この記事）" if n == k else f"　{URL[n - 1]}") for n, x in enumerate([x[0] for x in PARTS], 1)
    )
    return txt.replace("\n\n---\n\n", f"\n\n{s}\n\n---\n\n", 1) + "\n\n---\n\n" + s


TAIL = """---

## 出典

> 『鬼城縁起写』『備前吉備津彦神社縁起写』：『吉備津彦神社史料　文書篇』（吉備津彦神社社務所、昭和十一年。国立国会図書館デジタルコレクション、info:ndljp/pid/1218638）。奥田楽淡編『備中略史』：『吉備叢書』第三巻（明治三十二年。同 pid/766139）。平川親忠『古戦場備中府志』：『吉備群書集成』第五輯（昭和六年。同 pid/1913022）。古川古松軒『吉備之志多道』『古川反古』：『吉備群書集成』第一輯（同 pid/1912972）。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#桃太郎 #温羅 #吉備津彦 #鬼ノ城 #陶山氏 #ニギハヤヒ #現代語訳
"""
toc = "## 目次\n\n" + "\n\n".join(
    f"**{sub}**\n\n" + "\n".join("- " + x for n in ns for x in titles[n]) for sub, ns, _ in PARTS
)
for k, (sub, ns, img) in enumerate(PARTS, 1):
    top = f"<!-- note投稿用（draft から生成） -->\n\n# 【翻刻・現代語訳】{T}　{sub}\n\n{img}\n\n{info}\n\n"
    top += about.strip() + "\n\n" + toc if k == 1 else "全二回のうち第二回です。全体の解説と「読むための約束」は、第一回に載せています。番号は第一回からの通し番号です。〔　〕は原文の割注です。収めているのは伝承や軍記をもとにした地誌の文章で、史実の記録ではありません。"
    txt = top + "\n\n---\n\n" + "\n\n---\n\n".join(body[n] for n in ns)
    if k == 1:
        txt += "\n\n---\n\n第二回では、ニギハヤヒの子が開いたという陶山城、笠置山の夜討ちの陶山義高とその子たちの最期、陶山の名のいわれをめぐる証言を訳します。"
    else:
        txt += "\n\n---\n\n" + fu
    (D / f"note用/{T}_note_{k}.md").write_text(with_links(txt, k) + "\n\n" + TAIL, encoding="utf-8", newline="\n")
    print(k, len(txt))
print("段数", count, "全体", len(full))
