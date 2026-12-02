"""draft/ の下書きから全訳ファイル・翻刻テキスト・note 用原稿1本を生成する。

見出しの「@」は通し番号に置き換える。
"""
import pathlib
import re

D = pathlib.Path(__file__).parent
T = "五嶽真形図集"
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
info, about = head.split("\n", 1)[1].strip().split("## この本について", 1)
info, about = info.strip(), "## この本について" + about
body = {n: load(n) for n in ("01", "02", "03")}
fu = (D / "draft/fu.md").read_text(encoding="utf-8").strip()

full = head + "\n\n---\n\n" + "\n\n---\n\n".join([*body.values(), fu]) + "\n"
(D / f"{T}_翻刻と現代語訳.md").write_text(full, encoding="utf-8", newline="\n")

# 翻刻だけのテキスト
hon = [f"{T}　翻刻（底本：国立国会図書館デジタルコレクション pid/2539652）\n"]
for line in "\n".join(body.values()).split("\n"):
    if line.startswith("## "):
        hon.append("\n【" + line[3:] + "】\n")
    elif line.startswith("> "):
        hon.append(line[2:])
(D / f"{T}_翻刻.txt").write_text("\n".join(hon) + "\n", encoding="utf-8", newline="\n")

hyoshi = "![『五嶽真形図集』の表紙（国立国会図書館デジタルコレクション）](images/00-hyoshi.jpg)"
TAIL = """---

## 出典

> 横山潤輯考『五嶽真形図集』。国立国会図書館デジタルコレクション、info:ndljp/pid/2539652。図版も同館の公開画像による。
> 翻刻・訳文・解説は人工知能（Claude Opus 5.5）によるもので、誤りを含む可能性があります。お気づきの点があれば、お知らせください。

#五岳真形図 #道教 #霊符 #護符 #泰山 #江戸時代 #現代語訳
"""
t = f"<!-- note投稿用（draft から生成） -->@@# 【翻刻・現代語訳】横山潤『{T}』　霊符の図をすべて収録@@{hyoshi}@@{info}@@{about.strip()}@@---@@"
t += "@@---@@".join([*body.values(), fu]) + "@@" + TAIL
t = t.replace("@@", chr(10) * 2)
(D / f"note用/{T}_note.md").write_text(t, encoding="utf-8", newline=chr(10))
for p in re.findall(r"\]\((images/.+?)\)", t):
    assert (D / p).exists(), p
print("段数", count, "全体", len(full), "note", len(t), "図", t.count("]("))
