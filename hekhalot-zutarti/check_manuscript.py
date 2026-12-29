#!/usr/bin/env python3
"""3-stage verification script for hekhalot-zutarti-note.md and hekhalot-zutarti-transcription.txt."""
import re
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
NOTE = DIR / "hekhalot-zutarti-note.md"
TRANS = DIR / "hekhalot-zutarti-transcription.txt"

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
    ("fig_caption", r"（図版："),
]

ARCHAIC_WORDS = ["付けたり", "こうむる", "念ずれば", "せしむ", "なり。", "べし", "奉ります", "給ふ", "候ふ"]

def scan_contam(text: str) -> list[tuple[str, list[str]]]:
    hits = []
    for name, pat in CONTAM_PATTERNS:
        m = re.findall(pat, text, re.S)
        if m:
            hits.append((name, m[:5]))
    return hits

def self_test() -> None:
    sample = "続行\n<!-- bad -->\n添付ファイル 他3件 \u200b 公開後にリンク 深掘りおすすめ \t #12 ![a](b.jpg) （図版：test｜file: fig01.jpg）\n"
    hits = scan_contam(sample)
    found_names = {h[0] for h in hits}
    expected = {"standalone_zokkō", "html_comment", "attachment_ref", "other_n", "zero_width",
                "placeholder_link", "fukabori_list", "tab_char", "hash_number", "md_image_embed", "fig_caption"}
    missing = expected - found_names
    assert not missing, f"Self-test failed to detect: {missing}"
    print(f"[SELF-TEST OK] Detected {len(found_names)}/{len(expected)} synthetic contamination patterns.")

def main() -> int:
    self_test()
    text = NOTE.read_text(encoding="utf-8")
    trans = TRANS.read_text(encoding="utf-8")
    lines = text.splitlines()

    print("\n=== STAGE 1: MECHANICAL CHECKS ===")
    print(f"Total chars: {len(text)} (limit < 290000: {'OK' if len(text) < 290000 else 'NG'})")
    print(f"Line 1 title: {lines[0]}")
    print(f"Line 1 starts with #: {lines[0].startswith('#')}")

    n_orig = len(re.findall(r"(?m)^### 原文$", text))
    n_ja = len(re.findall(r"(?m)^### 日本語訳$", text))
    n_exp = len(re.findall(r"(?m)^### 解説$", text))
    n_units = len(re.findall(r"(?m)^## 単位\d+：", text))
    print(f"Units={n_units}, 原文={n_orig}, 日本語訳={n_ja}, 解説={n_exp}")

    # Check required headings
    req_headings = [
        "## はじめに", "## 主な登場人物と用語", "## 総括と現代的解説",
        "### 深掘り1：", "### 深掘り2：", "### 深掘り3：", "### 深掘り4：", "### 深掘り5：",
        "## 目次・関連作品", "## 書誌・出典", "## AI注意書き"
    ]
    missing_h = [h for h in req_headings if h not in text]
    print(f"Missing required headings: {missing_h}")

    # Check folios in 原文
    orig_blocks = re.findall(r"(?m)^### 原文\n\n(.*?)\n\n### 日本語訳", text, re.S)
    ja_blocks = re.findall(r"(?m)^### 日本語訳\n\n(.*?)\n\n### 解説", text, re.S)
    exp_blocks = re.findall(r"(?m)^### 解説\n\n(.*?)(?:\n\n---|\Z)", text, re.S)
    all_orig = "\n\n".join(orig_blocks)
    folios = re.findall(r"〔fol\. [0-9]+[ab]〕", all_orig)
    secs = re.findall(r"(?m)^§[0-9–]+$", all_orig)
    print(f"Folios ({len(folios)}): {folios}")
    print(f"Sections ({len(secs)}): {secs[0]} .. {secs[-1]}")

    # Check translation/original ratio per unit
    print("Unit lengths (orig / ja / ratio / exp):")
    for i, (o, j, e) in enumerate(zip(orig_blocks, ja_blocks, exp_blocks), 1):
        ratio = len(j) / max(1, len(o))
        flag = " [SHORT!]" if ratio < 0.4 else ""
        print(f"  Unit {i:2d}: orig={len(o):4d}, ja={len(j):4d} (ratio={ratio:.2f}), exp={len(e):3d}{flag}")

    # Uncertain & lacuna
    unc = re.findall(r"〔判読不確か[^〕]*〕", all_orig)
    lac = re.findall(r"〔欠落[^〕]*〕", all_orig)
    heb = re.findall(r"[\u0590-\u05FF]", all_orig)
    print(f"Uncertain={len(unc)}, Lacuna={len(lac)}, Hebrew chars={len(heb)} (unc+lac ratio={(len(unc)+len(lac))/len(heb)*100:.4f}%)")

    # Contamination
    contam = scan_contam(text)
    print(f"Contamination hits: {contam}")

    # Archaic words
    arch_hits = {w: text.count(w) for w in ARCHAIC_WORDS if text.count(w) > 0}
    print(f"Archaic word hits: {arch_hits}")

    # Bracket balance
    pairs = [("「", "」"), ("『", "』"), ("（", "）"), ("［", "］"), ("〔", "〕")]
    br_issues = []
    for o, c in pairs:
        co, cc = text.count(o), text.count(c)
        if co != cc:
            br_issues.append((o+c, co, cc))
    print(f"Bracket balance issues: {br_issues}")

    # Glossary check
    gloss_m = re.search(r"## 主な登場人物と用語\n(.*?)\n---", text, re.S)
    gloss = gloss_m.group(1) if gloss_m else ""
    key_entities = ["ラビ・アキヴァ", "ラビ・イシュマエル", "モーセ", "バラム", "ダビデ", "ソロモン",
                    "エレミヤ", "ヤコブ", "アディリロン", "スリア", "アナフィエル", "パニオン",
                    "モハシャ", "死の天使", "サタン", "メルカバー", "ヘーハーロート", "パルデス",
                    "ハヨート", "オファニム", "ケルビム", "セラフィム", "ハシュマル", "バト・コル"]
    missing_ent = [e for e in key_entities if e not in gloss]
    print(f"Missing glossary entities: {missing_ent}")

    # Credit & hashtags
    credit_exact = "訳者: 人工知能（Antigravity、Gemini Neon、Medium）による翻刻・訳・解説を、人工知能（Muse Spark）が整え、hacchakeが手作業で公開した。"
    print(f"Exact credit present: {credit_exact in text} (count={text.count('訳者:')})")
    last_line = lines[-1]
    print(f"Hashtag line: {last_line}")
    print(f"Model name in hashtags: {'Gemini' in last_line or 'Neon' in last_line or 'Antigravity' in last_line}")

    print("\n=== STAGE 2: CROSS-CHECK ===")
    # Extract body of transcription.txt (skip 3 header lines + blank line)
    trans_body = "\n".join(trans.splitlines()[4:]).strip()
    exact_match = (all_orig.strip() == trans_body)
    print(f"Transcription exact match with ### 原文: {exact_match}")
    if not exact_match:
        t_lines = trans_body.splitlines()
        o_lines = all_orig.strip().splitlines()
        print(f"  trans lines={len(t_lines)}, orig lines={len(o_lines)}")
        for idx, (a, b) in enumerate(zip(t_lines, o_lines)):
            if a != b:
                print(f"  First diff at line {idx+1}:\n    TRANS: {a[:80]}\n    ORIG : {b[:80]}")
                break

    # Secrets check
    sec_hits = re.findall(r"ghp_|AIza|sk-|BEGIN PRIVATE KEY|password\s*=", text, re.I)
    print(f"Secrets check hits: {len(sec_hits)}")

    print("\n=== STAGE 3: START / END PREVIEW ===")
    print("START:", lines[:3])
    print("END:", lines[-6:])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
