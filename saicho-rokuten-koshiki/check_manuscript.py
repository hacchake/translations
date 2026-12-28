#!/usr/bin/env python3
"""3-stage verification script for saicho-rokuten-koshiki."""
import os
import re
import sys
from pathlib import Path
from PIL import Image

WORK_DIR = Path(__file__).resolve().parent
NOTE_MD = WORK_DIR / "saicho-rokuten-koshiki-note.md"
TRANS_TXT = WORK_DIR / "saicho-rokuten-koshiki-transcription.txt"
IMAGES_DIR = WORK_DIR / "images"

CONTAMINATION_PATTERNS = [
    ("単独行の続行/全部", r"(?m)^(続行|全部)\s*$"),
    ("依頼文・問いかけ", r"(全部お願い|下さい|いただければ|してください|しましょうか)"),
    ("UI残骸", r"(他\s*\d+\s*件|この回答を停止しました)"),
    ("citeマーカー", r"\[cite[:\s]|cite_start|cite_end"),
    ("添付・作業ファイル名混入", r"(添付ファイル|提示された底本|frame_\d+\.jpg|saicho-rokuten-koshiki-note\.md)"),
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
    "伏して惟みるに", "敬って白す", "仰ぎ願わくは", "云々", "給へ", "給うべし",
]


def check_text(text: str, label: str = "target") -> dict:
    res = {}
    lines = text.splitlines()
    res["line1_ok"] = bool(lines and lines[0].strip() and not lines[0].lstrip().startswith("#"))
    res["char_count"] = len(text)
    res["honkoku_count"] = len(re.findall(r"(?m)^### 翻刻\s*$", text))
    res["yaku_count"] = len(re.findall(r"(?m)^### 現代語訳\s*$", text))
    res["kaisetsu_count"] = len(re.findall(r"(?m)^### 解説\s*$", text))
    res["fukabori_count"] = len(re.findall(r"(?m)^### 深掘り[1-5]", text))
    res["uncertain_count"] = text.count("〔読み不確か〕")

    # Contamination checks
    contam = {}
    for name, pat in CONTAMINATION_PATTERNS:
        matches = re.findall(pat, text, flags=re.DOTALL)
        if matches:
            contam[name] = len(matches)
    res["contamination"] = contam

    # Extract modern translation sections for archaic check
    yaku_blocks = re.findall(r"(?ms)^### 現代語訳\s*\n(.*?)(?=^### |\Z)", text)
    yaku_text = "\n".join(yaku_blocks)
    archaic_hits = {}
    for term in ARCHAIC_TERMS:
        c = yaku_text.count(term)
        if c:
            archaic_hits[term] = c
    res["archaic_in_yaku"] = archaic_hits

    # Bracket balance
    pairs = [("「", "」"), ("『", "』"), ("（", "）"), ("［", "］"), ("〔", "〕")]
    brackets = {}
    for o, cl in pairs:
        co, cc = text.count(o), text.count(cl)
        if co != cc:
            brackets[f"{o}{cl}"] = (co, cc)
    res["bracket_mismatch"] = brackets

    # Ratio check per unit
    honkoku_blocks = re.findall(r"(?ms)^### 翻刻\s*\n(.*?)(?=^### |\Z)", text)
    ratios = []
    for i, (h, y) in enumerate(zip(honkoku_blocks, yaku_blocks), 1):
        hl, yl = len(h.strip()), len(y.strip())
        ratios.append((i, hl, yl, round(yl / hl, 2) if hl else 0))
    res["unit_ratios"] = ratios

    # Captions
    caps = re.findall(r"（図版：([^｜]+)｜file:\s*([^）]+)）", text)
    res["captions"] = caps
    return res


def run_self_test():
    sample = (
        "# Bad title\n"
        "続行\n"
        "全部お願いします\n"
        "<!-- comment -->\n"
        "![alt](fig01.jpg)\n"
        "公開後にリンクを入れます\n"
        "テスト\u200b文字 #123\n"
        "### 現代語訳\n"
        "薬師を念ずれば付けたりこうむるべし。\n"
        "開いたままの「括弧\n"
    )
    r = check_text(sample, "self_test")
    assert not r["line1_ok"], "Failed to catch # in title"
    assert len(r["contamination"]) >= 6, f"Expected >=6 contamination hits, got {r['contamination']}"
    assert len(r["archaic_in_yaku"]) >= 3, f"Expected >=3 archaic hits, got {r['archaic_in_yaku']}"
    assert "「」" in r["bracket_mismatch"], "Failed to catch unclosed bracket"
    print("[SELF-TEST PASS] Detected:", list(r["contamination"].keys()), r["archaic_in_yaku"], r["bracket_mismatch"])


def main():
    run_self_test()
    text = NOTE_MD.read_text(encoding="utf-8")
    r = check_text(text, "note.md")
    print("=== Stage 1: Mechanical Checks ===")
    print("Line 1 no-# OK:", r["line1_ok"])
    print("Total chars:", r["char_count"])
    print(f"Units: 翻刻={r['honkoku_count']}, 現代語訳={r['yaku_count']}, 解説={r['kaisetsu_count']}, 深掘り={r['fukabori_count']}")
    print("〔読み不確か〕:", r["uncertain_count"])
    print("Contamination hits:", r["contamination"])
    print("Archaic terms in 現代語訳:", r["archaic_in_yaku"])
    print("Bracket mismatches:", r["bracket_mismatch"])
    print("Unit yaku/honkoku ratios:", r["unit_ratios"])

    print("\n=== Stage 2: Cross-Checks ===")
    # 1. Exact transcription diff
    honkoku_blocks = re.findall(r"(?ms)^### 翻刻\s*\n(.*?)(?=^### |\Z)", text)
    joined_honkoku = "\n\n\n".join(b.strip() for b in honkoku_blocks)
    # Compare normalized blank lines (exact characters per block)
    trans_text = TRANS_TXT.read_text(encoding="utf-8").strip()
    norm_note = re.sub(r"\n{2,}", "\n", "\n".join(b.strip() for b in honkoku_blocks))
    norm_trans = re.sub(r"\n{2,}", "\n", trans_text)
    diff_ok = (norm_note == norm_trans)
    print("Transcription exact match:", diff_ok)
    if not diff_ok:
        for i, (a, b) in enumerate(zip(norm_note.splitlines(), norm_trans.splitlines()), 1):
            if a != b:
                print(f"  First diff at line {i}:\n    NOTE : {a}\n    TRANS: {b}")
                break

    # 2. Image 3-way match
    cap_files = [fn.strip() for _, fn in r["captions"]]
    disk_files = sorted(f.name for f in IMAGES_DIR.iterdir() if f.is_file())
    print("Caption count:", len(cap_files), "Disk files:", len(disk_files))
    print("Exact filename match:", sorted(cap_files) == disk_files)
    for fn in disk_files:
        im = Image.open(IMAGES_DIR / fn)
        im.verify()
        print(f"  Verified image {fn}: {im.format} {im.size}")

    # 3. Speaker / character coverage check
    intro_chars = re.search(r"(?ms)^## 主な登場人物と用語\s*\n(.*?)(?=^---)", text)
    char_section = intro_chars.group(1) if intro_chars else ""
    key_entities = [
        "弟子", "伝教大師", "大黒天神", "不動明王", "堅牢地神", "吒枳尼天", "辰狐王",
        "文殊師利菩薩", "毘沙門天", "多聞天王", "宝性如来", "吉祥天女", "禅尼子童子",
        "聖徳太子", "歓喜尊天", "摩訶毘盧遮那", "三宝荒神", "大弁財天", "宇賀神",
        "道祖神", "舜興師",
    ]
    missing = [e for e in key_entities if e not in char_section]
    print("Missing entities in 主な登場人物と用語:", missing)

    # 4. Head & Tail check
    lines = text.splitlines()
    print("\n=== Stage 3: Head & Tail Check ===")
    print("First 3 lines:", lines[:3])
    print("Last 5 lines:", lines[-5:])

    # Final gate assertion
    ok = (
        r["line1_ok"]
        and r["honkoku_count"] == r["yaku_count"] == r["kaisetsu_count"] == 7
        and r["fukabori_count"] == 5
        and not r["contamination"]
        and not r["archaic_in_yaku"]
        and not r["bracket_mismatch"]
        and diff_ok
        and sorted(cap_files) == disk_files
        and not missing
        and r["char_count"] < 290000
    )
    print("\nALL CHECKS PASSED:", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
