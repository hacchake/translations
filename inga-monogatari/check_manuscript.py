#!/usr/bin/env python3
"""3-stage verification script for inga-monogatari-note.md, transcription.txt, and images/."""
import re
import sys
from pathlib import Path
from PIL import Image

DIR = Path(__file__).resolve().parent
NOTE = DIR / "inga-monogatari-note.md"
TRANS = DIR / "inga-monogatari-transcription.txt"
IMAGES = DIR / "images"

CONTAM_PATTERNS = [
    ("standalone_zokkō", r"(?m)^\s*(続行|全部)\s*$"),
    ("html_comment", r"<!--.*?-->"),
    ("attachment_ref", r"添付ファイル|提示された底本"),
    ("other_n", r"他\d+件"),
    ("cite_marker", r"\[cite|cite_start|cite_end"),
    ("zero_width", r"[\u200b\u200c\u200d\ufeff]"),
    ("placeholder_link", r"公開後にリンク|公開後に追記"),
    ("fukabori_list", r"深掘りおすすめ"),
    ("tab_char", r"\t"),
    ("hash_number", r"#\d+"),
    ("md_image_embed", r"!\[[^\]]*\]\([^)]+\)"),
]

ARCHAIC_WORDS = ["付けたり", "こうむる", "賤しめる", "念ずれば", "せしむ", "なり。", "べし", "奉ります", "給ふ", "候ふ"]

def scan_contam(text: str) -> list[tuple[str, list[str]]]:
    hits = []
    for name, pat in CONTAM_PATTERNS:
        m = re.findall(pat, text, re.S)
        if m:
            hits.append((name, m[:5]))
    return hits

def self_test() -> None:
    sample = "続行\n<!-- bad -->\n添付ファイル 他3件 \u200b 公開後にリンク 深掘りおすすめ \t #12 ![a](b.jpg)\n"
    hits = scan_contam(sample)
    found = {h[0] for h in hits}
    expected = {"standalone_zokkō", "html_comment", "attachment_ref", "other_n", "zero_width",
                "placeholder_link", "fukabori_list", "tab_char", "hash_number", "md_image_embed"}
    assert not (expected - found), f"Self-test missed: {expected - found}"
    print(f"[SELF-TEST OK] Detected {len(found)}/{len(expected)} synthetic contamination patterns.")

def main() -> int:
    self_test()
    text = NOTE.read_text(encoding="utf-8")
    trans = TRANS.read_text(encoding="utf-8")
    lines = text.splitlines()

    print("\n=== STAGE 1: MECHANICAL CHECKS ===")
    print(f"Total chars: {len(text)} (limit < 290000: {'OK' if len(text) < 290000 else 'NG'})")
    print(f"Line 1 title: {lines[0]}")
    print(f"Line 1 starts with #: {lines[0].startswith('#')}")

    n_units = len(re.findall(r"(?m)^#### 巻[一二三四五六] ", text))
    n_hon = len(re.findall(r"(?m)^### 翻刻$", text))
    n_gen = len(re.findall(r"(?m)^### 現代語訳$", text))
    n_kai = len(re.findall(r"(?m)^### 解説$", text))
    print(f"Units={n_units}, 翻刻={n_hon}, 現代語訳={n_gen}, 解説={n_kai}")

    req_h = [
        "## はじめに", "## 主な登場人物と用語", "## まとめ",
        "### 深掘り1：", "### 深掘り2：", "### 深掘り3：", "### 深掘り4：", "### 深掘り5：",
        "## 目次・関連作品", "## 書誌・出典", "## AI注意書き"
    ]
    print("Missing required headings:", [h for h in req_h if h not in text])

    # Extract each unit's 翻刻, 現代語訳, 解説
    unit_pat = re.compile(
        r"(?m)^(#### 巻[一二三四五六] [^\n]+)\n+### 翻刻\n+(.*?)\n+### 現代語訳\n+(.*?)\n+### 解説\n+(.*?)(?=\n+#### 巻|\n+---|\Z)",
        re.S,
    )
    units = unit_pat.findall(text)
    print(f"Parsed full 3-section units: {len(units)}")
    short_ja = []
    short_exp = []
    all_ja_text = []
    all_hon_text = []
    for title, hon, gen, kai in units:
        all_hon_text.append(f"{title}\n\n{hon.strip()}")
        all_ja_text.append(gen)
        ratio = len(gen) / max(1, len(hon))
        if ratio < 0.45:
            short_ja.append((title, len(hon), len(gen), round(ratio, 2)))
        if len(kai.strip()) < 130 or len(kai.strip()) > 550:
            short_exp.append((title, len(kai.strip())))
    print(f"Short translation ratios (<0.45): {short_ja[:10]} (count={len(short_ja)})")
    print(f"Commentary length outliers (<130 or >550): {short_exp[:10]} (count={len(short_exp)})")

    joined_hon = "\n\n".join(all_hon_text)
    unc_cnt = len(re.findall(r"〔判読不確か[^〕]*〕", joined_hon))
    lac_cnt = len(re.findall(r"〔欠落[^〕]*〕", joined_hon))
    print(f"Uncertain in 翻刻: {unc_cnt} ({unc_cnt/max(1,len(joined_hon))*100:.3f}%), Lacuna: {lac_cnt}")

    print("Contamination hits:", scan_contam(text))

    # Archaic check on 現代語訳 + non-翻刻 prose
    ja_joined = "\n".join(all_ja_text)
    arch_hits = {w: ja_joined.count(w) for w in ARCHAIC_WORDS if ja_joined.count(w) > 0}
    print(f"Archaic word hits in 現代語訳: {arch_hits}")

    # Bracket balance
    br_issues = []
    for o, c in [("「", "」"), ("『", "』"), ("（", "）"), ("［", "］"), ("〔", "〕")]:
        co, cc = text.count(o), text.count(c)
        if co != cc:
            br_issues.append((o+c, co, cc))
    print(f"Bracket balance issues: {br_issues}")

    # Credit & hashtags
    credit_exact = "訳者: 人工知能（Antigravity、Gemini Neon、Medium）による翻刻・訳・解説を、人工知能（Muse Spark）が整え、hacchakeが手作業で公開した。"
    print(f"Exact credit present: {credit_exact in text} (count={text.count('訳者:')})")
    last_line = lines[-1]
    print(f"Hashtag line: {last_line}")
    print(f"Model name in hashtags: {'Gemini' in last_line or 'Neon' in last_line or 'Antigravity' in last_line}")

    print("\n=== STAGE 2: CROSS-CHECK ===")
    # 3-point figure check
    cap_files = re.findall(r"（図版：[^｜]+｜file:\s*([A-Za-z0-9._-]+)）", text)
    disk_files = sorted(p.name for p in IMAGES.glob("fig*.jpg"))
    bad_imgs = []
    for fn in disk_files:
        try:
            with Image.open(IMAGES / fn) as im:
                im.verify()
        except Exception as e:
            bad_imgs.append((fn, str(e)))
    print(f"Captions={len(cap_files)}, Disk files={len(disk_files)}, Exact set match={sorted(cap_files) == disk_files}, Bad images={bad_imgs}")
    if sorted(cap_files) != disk_files:
        print("  Only in captions:", set(cap_files) - set(disk_files))
        print("  Only on disk:", set(disk_files) - set(cap_files))

    # Transcription diff check (normalize multiple blank lines & header)
    trans_body = "\n".join(trans.splitlines()[5:]).strip()
    def norm(s):
        return re.sub(r"\n{2,}", "\n\n", s.strip())
    match = (norm(joined_hon) == norm(trans_body))
    print(f"Transcription exact match with ### 翻刻: {match}")
    if not match:
        a_lines = norm(trans_body).splitlines()
        b_lines = norm(joined_hon).splitlines()
        print(f"  trans lines={len(a_lines)}, hon lines={len(b_lines)}")
        for i, (a, b) in enumerate(zip(a_lines, b_lines)):
            if a != b:
                print(f"  First diff at line {i+1}:\n    TRANS: {a[:100]}\n    HON  : {b[:100]}")
                break

    sec_hits = re.findall(r"ghp_|AIza|sk-|BEGIN PRIVATE KEY|password\s*=", text, re.I)
    print(f"Secrets check hits: {len(sec_hits)}")

    print("\n=== STAGE 3: START / END PREVIEW ===")
    print("START:", lines[:3])
    print("END:", lines[-6:])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
