#!/usr/bin/env python3
"""3-stage quality checker for bicchu-shi-kibitsu-engi manuscript."""
import re
import sys
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent
NOTE_MD = BASE / "bicchu-shi-kibitsu-engi-note.md"
TRANS_TXT = BASE / "bicchu-shi-kibitsu-engi-transcription.txt"
IMG_DIR = BASE / "images"

CONTAMINATION_PATTERNS = [
    ("単独行「続行」「全部」", r"(?m)^\s*(続行|全部)\s*$"),
    ("HTMLコメント", r"<!--[\s\S]*?-->"),
    ("citeマーカー", r"\[cite:\s*\d+\]|cite_marker"),
    ("ゼロ幅文字", r"[\u200b\u200c\u200d\ufeff]"),
    ("添付・提示底本", r"添付ファイル|提示された底本"),
    ("他N件", r"他\s*\d+\s*件"),
    ("プレースホルダ", r"公開後にリンクを入れる|TODO|TBD"),
    ("深掘りおすすめ列挙", r"深掘りおすすめ"),
    ("タブ表", r"(?m)^[^\n]*\t[^\n]*\t[^\n]*$"),
    ("画像埋め込み記法", r"!\[[^\]]*\]\([^)]+\)"),
    ("本文中の#数字", r"(?<!\w)#\d+"),
    ("Markdown表", r"(?m)^\|.*\|.*\|$"),
]

YOMIKUDASHI_PATTERNS = [
    r"付けたり",
    r"こうむる",
    r"念ずれば",
    r"せしむ",
    r"せしめ",
    r"べし[。、\n]",
    r"なり[。、\n]",
    r"けり[。、\n]",
]


def check_contamination(text: str) -> list[tuple[str, int]]:
    hits = []
    for name, pat in CONTAMINATION_PATTERNS:
        m = re.findall(pat, text)
        if m:
            hits.append((name, len(m)))
    return hits


def run_self_test() -> bool:
    sample = (
        "続行\n<!-- secret -->\n[cite: 1]\n\u200b添付ファイル\n他3件\n"
        "公開後にリンクを入れる\n深掘りおすすめ\na\tb\tc\n![img](fig01.jpg)\n#12\n|a|b|\n"
    )
    hits = check_contamination(sample)
    detected_names = {h[0] for h in hits}
    expected_names = {name for name, _ in CONTAMINATION_PATTERNS}
    missing = expected_names - detected_names
    print(f"[SELF-TEST] Detected {len(detected_names)}/{len(expected_names)} contamination patterns.")
    if missing:
        print(f"[SELF-TEST FAIL] Missing: {missing}")
        return False
    print("[SELF-TEST OK] All contamination patterns detected on synthetic sample.")
    return True


def check_brackets(text: str) -> dict[str, tuple[int, int]]:
    pairs = [("（", "）"), ("「", "」"), ("『", "』"), ("〔", "〕"), ("〈", "〉"), ("【", "】")]
    res = {}
    for op, cl in pairs:
        c_op = text.count(op)
        c_cl = text.count(cl)
        res[f"{op}{cl}"] = (c_op, c_cl)
    return res


def extract_units(md: str):
    unit_headers = re.findall(r"(?m)^## 第(\d+)単位\s+(.+)$", md)
    blocks = re.split(r"(?m)^## 第\d+単位\s+.+$", md)[1:]
    # Trim trailing summary section from last unit
    if blocks:
        blocks[-1] = re.split(r"(?m)^---\s*\n+## まとめ", blocks[-1])[0]
    units = []
    for (num, title), blk in zip(unit_headers, blocks):
        m_tr = re.search(r"### 翻刻\s*\n(.*?)\n### 現代語訳", blk, re.S)
        m_ja = re.search(r"### 現代語訳\s*\n(.*?)\n### 解説", blk, re.S)
        m_ex = re.search(r"### 解説\s*\n(.*?)(?:\n---|\Z)", blk, re.S)
        units.append({
            "num": int(num),
            "title": title.strip(),
            "tr": m_tr.group(1).strip() if m_tr else "",
            "ja": m_ja.group(1).strip() if m_ja else "",
            "ex": m_ex.group(1).strip() if m_ex else "",
        })
    return units


def main() -> int:
    if not run_self_test():
        return 1

    md = NOTE_MD.read_text(encoding="utf-8")
    lines = md.splitlines()
    total_chars = len(md)
    print(f"\n=== STAGE 1: STRUCTURE & QUALITY ===")
    print(f"Total chars: {total_chars} (< 290000: {total_chars < 290000})")
    print(f"Line 1 no leading '#': {not lines[0].startswith('#')} | Line 1: {lines[0]}")

    units = extract_units(md)
    nums = [u["num"] for u in units]
    print(f"Unit count: {len(units)}, nums: {nums}, sequential: {nums == list(range(1, len(units)+1))}")

    for sec in ["## はじめに", "## 主な登場人物と用語", "## まとめ",
                "### 深掘り1", "### 深掘り2", "### 深掘り3", "### 深掘り4", "### 深掘り5",
                "## 目次・関連作品", "## 書誌・出典", "## AI注意書き"]:
        ok = sec in md
        print(f"  Section '{sec}': {'OK' if ok else 'MISSING'}")

    print("\nUnit metrics (tr / ja / ex chars, ja/tr ratio):")
    yomikudashi_hits = []
    for u in units:
        tr_len, ja_len, ex_len = len(u["tr"]), len(u["ja"]), len(u["ex"])
        ratio = ja_len / tr_len if tr_len else 0
        print(f"  Unit {u['num']}: tr={tr_len}, ja={ja_len}, ex={ex_len}, ratio={ratio:.2f}")
        for pat in YOMIKUDASHI_PATTERNS:
            for m in re.finditer(pat, u["ja"]):
                ctx = u["ja"][max(0, m.start()-12):m.end()+12].replace("\n", " ")
                yomikudashi_hits.append((u["num"], pat, ctx))

    print(f"Yomikudashi residual hits in modern translation: {len(yomikudashi_hits)}")
    for h in yomikudashi_hits[:20]:
        print("  ", h)

    uncertain = len(re.findall(r"〔判読不確か", md))
    missing_c = len(re.findall(r"〔欠落", md))
    print(f"Uncertain markers: {uncertain}, Missing markers: {missing_c}")

    contam = check_contamination(md)
    print(f"Contamination hits: {len(contam)} {contam}")

    brackets = check_brackets(md)
    print("Brackets balance:")
    for k, (a, b) in brackets.items():
        print(f"  {k}: open={a}, close={b}, diff={a-b}")

    credit_line = "訳者: 人工知能（Antigravity、Gemini Neon、Medium）による翻刻・訳・解説を、人工知能（Muse Spark）が整え、hacchakeが手作業で公開した。"
    print(f"Exact credit line present: {credit_line in md}")
    last_line = [l for l in lines if l.strip()][-1]
    tags = [t for t in last_line.split() if t.startswith("#")]
    print(f"Last line hashtags ({len(tags)}): {last_line}")
    model_in_tags = any(w in last_line.lower() for w in ["gemini", "neon", "claude", "gpt", "antigravity", "muse"])
    print(f"Model name in hashtags: {model_in_tags}")

    print("\n=== STAGE 2: TRANSCRIPTION DIFF & FIGURES ===")
    trans_raw = TRANS_TXT.read_text(encoding="utf-8")
    trans_blocks = [re.sub(r"^【第[一二三四五六七八九十]+単位】.*\n+", "", b).strip()
                    for b in re.split(r"(?m)^(?=【第[一二三四五六七八九十]+単位】)", trans_raw.strip()) if b.strip()]
    diff_count = 0
    for i, (u, tb) in enumerate(zip(units, trans_blocks), 1):
        if u["tr"] != tb:
            diff_count += 1
            print(f"  [DIFF] Unit {i}: md len={len(u['tr'])}, txt len={len(tb)}")
            # show first difference
            for idx, (c1, c2) in enumerate(zip(u["tr"], tb)):
                if c1 != c2:
                    print(f"    at pos {idx}: md={u['tr'][max(0,idx-15):idx+25]!r} vs txt={tb[max(0,idx-15):idx+25]!r}")
                    break
    print(f"Transcription diff units: {diff_count} (total blocks: md={len(units)}, txt={len(trans_blocks)})")

    caps = re.findall(r"（図版：([^｜]+)｜file:\s*([^）]+)）", md)
    img_files = sorted(p.name for p in IMG_DIR.glob("*") if p.is_file()) if IMG_DIR.exists() else []
    cap_files = [c[1].strip() for c in caps]
    print(f"Figure captions: {len(caps)} -> {cap_files}")
    print(f"Image files in images/: {len(img_files)} -> {img_files}")
    print(f"Exact 1-to-1 match: {sorted(cap_files) == img_files}")
    for fn in img_files:
        with Image.open(IMG_DIR / fn) as im:
            print(f"  Verified readable image {fn}: {im.size} {im.format}")

    print("\n=== STAGE 3: GATE & FOLDER ===")
    print(f"Post count: 1 | Total chars: {total_chars} | Avg chars: {total_chars} | Pass (<290k): {total_chars < 290000}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
