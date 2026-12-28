#!/usr/bin/env python3
"""3-stage verification script for kaso-hiden-shu."""
import re
import sys
from pathlib import Path
from PIL import Image

WORK_DIR = Path(__file__).resolve().parent
NOTE_MD = WORK_DIR / "kaso-hiden-shu-note.md"
TRANS_TXT = WORK_DIR / "kaso-hiden-shu-transcription.txt"
IMAGES_DIR = WORK_DIR / "images"

CONTAMINATION_PATTERNS = [
    ("単独行の続行/全部", r"(?m)^(続行|全部)\s*$"),
    ("依頼文・問いかけ", r"(全部お願い|下さい|いただければ|してください|しましょうか)"),
    ("UI残骸", r"(他\s*\d+\s*件|この回答を停止しました)"),
    ("citeマーカー", r"\[cite[:\s]|cite_start|cite_end"),
    ("添付・作業ファイル名混入", r"(添付ファイル|提示された底本|frame_\d+\.jpg|kaso-hiden-shu-note\.md)"),
    ("HTMLコメント", r"<!--.*?-->"),
    ("深掘りおすすめ残存", r"深掘りおすすめ"),
    ("タブ表", r"\t"),
    ("#数字", r"#\d+"),
    ("未公開プレースホルダ", r"(公開後にリンクを入れ|公開後に追記|URLは公開後)"),
    ("ゼロ幅文字", r"[\u200b\u200c\u200d\ufeff]"),
    ("画像埋め込み記法", r"!\[.*?\]\(.*?\)"),
]

ARCHAIC_TERMS = [
    "付けたり", "こうむる", "賤しめる", "念ずれば", "せしむ", "なり。", "べし",
    "すべからず", "云々", "伏して惟みるに", "敬って白す", "仰ぎ願わくは", "給へ",
]


def check_text(text: str) -> dict:
    res = {}
    lines = text.splitlines()
    res["line1_ok"] = bool(lines and lines[0].strip() and not lines[0].lstrip().startswith("#"))
    res["char_count"] = len(text)
    res["honkoku_count"] = len(re.findall(r"(?m)^### 翻刻\s*$", text))
    res["yaku_count"] = len(re.findall(r"(?m)^### 現代語訳\s*$", text))
    res["kaisetsu_count"] = len(re.findall(r"(?m)^### 解説\s*$", text))
    res["fukabori_count"] = len(re.findall(r"(?m)^### 深掘り[1-5]", text))
    res["uncertain_total"] = text.count("〔読み不確か〕")

    contam = {}
    for name, pat in CONTAMINATION_PATTERNS:
        matches = re.findall(pat, text, flags=re.DOTALL)
        if matches:
            contam[name] = len(matches)
    res["contamination"] = contam

    yaku_blocks = re.findall(r"(?ms)^### 現代語訳\s*\n(.*?)(?=^### |\Z)", text)
    yaku_text = "\n".join(yaku_blocks)
    archaic_hits = {}
    for term in ARCHAIC_TERMS:
        c = yaku_text.count(term)
        if c:
            archaic_hits[term] = c
    res["archaic_in_yaku"] = archaic_hits

    pairs = [("「", "」"), ("『", "』"), ("（", "）"), ("［", "］"), ("〔", "〕")]
    brackets = {}
    for o, cl in pairs:
        co, cc = text.count(o), text.count(cl)
        if co != cc:
            brackets[f"{o}{cl}"] = (co, cc)
    res["bracket_mismatch"] = brackets

    honkoku_blocks = re.findall(r"(?ms)^### 翻刻\s*\n(.*?)(?=^### |\Z)", text)
    ratios = []
    for i, (h, y) in enumerate(zip(honkoku_blocks, yaku_blocks), 1):
        hl, yl = len(h.strip()), len(y.strip())
        ratios.append((i, hl, yl, round(yl / hl, 2) if hl else 0))
    res["unit_ratios"] = ratios

    res["captions"] = re.findall(r"（図版：([^｜]+)｜file:\s*([^）]+)）", text)
    return res


def run_self_test():
    sample = (
        "# Bad title\n続行\n全部お願いします\n<!-- c -->\n![a](fig01.jpg)\n"
        "公開後にリンクを入れます\n\u200b #99\n### 現代語訳\n付けたりこうむるべし。\n開いた「括弧\n"
    )
    r = check_text(sample)
    assert not r["line1_ok"]
    assert len(r["contamination"]) >= 6
    assert len(r["archaic_in_yaku"]) >= 3
    assert "「」" in r["bracket_mismatch"]
    print("[SELF-TEST PASS]")


def main():
    run_self_test()
    text = NOTE_MD.read_text(encoding="utf-8")
    r = check_text(text)
    print("=== Stage 1 ===")
    print("Line 1 no-# OK:", r["line1_ok"])
    print("Total chars:", r["char_count"])
    print(f"Units: 翻刻={r['honkoku_count']}, 現代語訳={r['yaku_count']}, 解説={r['kaisetsu_count']}, 深掘り={r['fukabori_count']}")
    print("〔読み不確か〕 total in md:", r["uncertain_total"])
    print("Contamination:", r["contamination"])
    print("Archaic in 現代語訳:", r["archaic_in_yaku"])
    print("Bracket mismatches:", r["bracket_mismatch"])
    print("Unit ratios:", r["unit_ratios"])

    print("\n=== Stage 2 ===")
    honkoku_blocks = re.findall(r"(?ms)^### 翻刻\s*\n(.*?)(?=^### |\Z)", text)
    trans_text = TRANS_TXT.read_text(encoding="utf-8").strip()
    norm_note = re.sub(r"\n{2,}", "\n", "\n".join(b.strip() for b in honkoku_blocks))
    norm_trans = re.sub(r"\n{2,}", "\n", trans_text)
    diff_ok = (norm_note == norm_trans)
    print("Transcription exact match:", diff_ok)
    print("〔読み不確か〕 in transcription.txt:", trans_text.count("〔読み不確か〕"))

    cap_files = [fn.strip() for _, fn in r["captions"]]
    disk_files = sorted(f.name for f in IMAGES_DIR.iterdir() if f.is_file())
    print("Captions:", len(cap_files), "Disk:", len(disk_files), "Match:", sorted(cap_files) == disk_files)
    bad_imgs = []
    for fn in disk_files:
        try:
            with Image.open(IMAGES_DIR / fn) as im:
                im.verify()
        except Exception as e:
            bad_imgs.append((fn, str(e)))
    print("Invalid images:", bad_imgs)

    intro_chars = re.search(r"(?ms)^## 主な登場人物と用語\s*\n(.*?)(?=^---)", text)
    char_section = intro_chars.group(1) if intro_chars else ""
    entities = ["松浦琴鶴", "孔子", "士農工商", "林平次郎", "杉本七百丸", "文魁堂", "鬼門", "天星尺", "中央領度", "歳徳神", "心相"]
    missing = [e for e in entities if e not in char_section]
    print("Missing entities:", missing)

    lines = text.splitlines()
    print("\n=== Stage 3 ===")
    print("Head:", lines[:3])
    print("Tail:", lines[-5:])

    ok = (
        r["line1_ok"]
        and r["honkoku_count"] == r["yaku_count"] == r["kaisetsu_count"] == 6
        and r["fukabori_count"] == 5
        and not r["contamination"]
        and not r["archaic_in_yaku"]
        and not r["bracket_mismatch"]
        and diff_ok
        and sorted(cap_files) == disk_files
        and not bad_imgs
        and not missing
        and r["char_count"] < 290000
    )
    print("\nALL CHECKS PASSED:", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
