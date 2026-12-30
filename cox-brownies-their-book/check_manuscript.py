import os, re, sys, json
from PIL import Image

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
NOTE_PATH = os.path.join(WORK_DIR, 'cox-brownies-their-book-note.md')
TRANS_PATH = os.path.join(WORK_DIR, 'cox-brownies-their-book-transcription.txt')
MEMO_PATH = os.path.join(WORK_DIR, 'cox-brownies-their-book-memo.md')
IMG_DIR = os.path.join(WORK_DIR, 'images')

CONTAMINATION_PATTERNS = [
    ('standalone_continue', r'^(?:続行|全部)\s*$'),
    ('html_comment', r'<!--.*?-->'),
    ('cite_marker', r'\[cite[^\]]*\]|cite\s*:\s*\d+'),
    ('zero_width', r'[\u200b\u200c\u200d\ufeff]'),
    ('placeholder_link', r'公開後にリンクを入れる|リンクは後日|TBD|TODO'),
    ('deep_dive_rec_list', r'深掘りおすすめ'),
    ('attached_file_ref', r'添付ファイル|提示された底本|他\d+件'),
    ('prompt_leak', r'最優先の注意|着手前ゲート|投稿単位ゲート|キュー保存|プロンプト文'),
    ('markdown_image_embed', r'!\[[^\]]*\]\([^\)]+\)'),
    ('hash_digits_in_body', r'(?<!\S)#\d+'),
    ('markdown_table_in_body', r'^\|.+\|\s*$'),
    ('tab_table', r'^[^\n]*\t[^\n]*\t[^\n]*$'),
    ('numbered_line_in_deep_dive', r'^\d+\.\s+'),
]

YOMIKUDASHI_PATTERNS = [
    r'付けたり', r'こうむる', r'念ずれば', r'せしむ', r'なり。', r'べし。', r'ごとし。', r'たりき'
]

def run_contamination_scan(text, deep_dive_text=''):
    hits = {}
    for name, pat in CONTAMINATION_PATTERNS:
        target = deep_dive_text if name == 'numbered_line_in_deep_dive' else text
        flags = re.M | re.S if name == 'html_comment' else re.M
        ms = re.findall(pat, target, flags)
        hits[name] = len(ms)
    return hits

def self_test():
    sample = "\n".join([
        "続行",
        "<!-- comment -->",
        "[cite:1]",
        "abc\u200bdef",
        "公開後にリンクを入れる",
        "深掘りおすすめ一覧",
        "添付ファイルを参照",
        "着手前ゲート確認",
        "![alt](images/fig001.jpg)",
        "本文中の #123 参照",
        "| col1 | col2 |",
        "a\tb\tc",
    ])
    dd_sample = "1. 番号付き行"
    hits = run_contamination_scan(sample, dd_sample)
    detected = sum(1 for v in hits.values() if v > 0)
    total = len(CONTAMINATION_PATTERNS)
    print(f"[SELF-TEST] Contamination detection: {detected}/{total} patterns detected")
    for k, v in hits.items():
        if v == 0:
            print(f"  FAILED TO DETECT: {k}")
    assert detected == total, f"Self-test failed: {detected}/{total}"
    return detected, total

def check_all():
    det, tot = self_test()
    with open(NOTE_PATH, encoding='utf-8') as f:
        note = f.read()
    with open(TRANS_PATH, encoding='utf-8') as f:
        trans = f.read()
    with open(MEMO_PATH, encoding='utf-8') as f:
        memo = f.read()

    lines = note.splitlines()
    print("\n=== STAGE 1: STRUCTURE & QUALITY ===")
    # 1. Line 1 no leading #
    line1_ok = bool(lines) and not lines[0].startswith('#') and len(lines[0].strip()) > 0
    print(f"Line 1 title (no #): {line1_ok} -> {lines[0]}")

    # 2. Required top-level sections
    req_secs = ['## はじめに', '## 主な登場人物と用語', '## まとめ', '## 目次・関連作品', '## 書誌・出典', '## AI注意書き']
    missing_secs = [s for s in req_secs if s not in note]
    print(f"Missing required sections: {len(missing_secs)} {missing_secs}")

    # 3. Deep dives 1..5
    dds = re.findall(r'^### 深掘り(\d+)\s+.+$', note, re.M)
    print(f"Deep dive headings: {dds} (expected 1..5)")

    # 4. Units count: ### 原文, ### 日本語訳, ### 解説
    h_orig = re.findall(r'^### 原文$', note, re.M)
    h_tr = re.findall(r'^### 日本語訳$', note, re.M)
    h_cm = re.findall(r'^### 解説$', note, re.M)
    print(f"Unit headings: 原文={len(h_orig)}, 日本語訳={len(h_tr)}, 解説={len(h_cm)} (expected 25 each)")

    # Chapter numbering sequence 1..24
    ch_nums = [int(x) for x in re.findall(r'^## 第(\d+)編 ', note, re.M)]
    seq_ok = (ch_nums == list(range(1, 25)))
    print(f"Chapter sequence 1..24 exact: {seq_ok} (count={len(ch_nums)})")

    # 5. Translation vs Original length ratio per unit
    orig_blocks = re.findall(r'^### 原文\n(.*?)\n\n### 日本語訳', note, re.S | re.M)
    tr_blocks = re.findall(r'^### 日本語訳\n(.*?)\n\n### 解説', note, re.S | re.M)
    cm_blocks = re.findall(r'^### 解説\n(.*?)(?:\n\n## |\Z)', note, re.S | re.M)
    min_ratio = 999.0
    short_tr = []
    for i, (ob, tb) in enumerate(zip(orig_blocks, tr_blocks)):
        # strip captions from tb for pure translation ratio
        tb_no_cap = re.sub(r'^（図版：.+?）$', '', tb, flags=re.M).strip()
        ratio = len(tb_no_cap) / max(1, len(ob))
        if ratio < min_ratio:
            min_ratio = ratio
        if ratio < 0.35:
            short_tr.append((i, len(ob), len(tb_no_cap), round(ratio, 2)))
    cm_lens = [len(c.strip()) for c in cm_blocks]
    print(f"Translation/Original ratio min: {min_ratio:.2f}, short(<0.35): {len(short_tr)} {short_tr}")
    print(f"Commentary char range: min={min(cm_lens)}, max={max(cm_lens)}")

    # 6. Uncertain / Missing markers
    uncertain = len(re.findall(r'〔判読不確か', note))
    missing_m = len(re.findall(r'〔欠落', note))
    print(f"Uncertain markers: {uncertain}, Missing markers: {missing_m}")

    # 7. Contamination scan (note body)
    dd_start = note.find('### 深掘り1')
    dd_end = note.find('## 目次・関連作品')
    dd_text = note[dd_start:dd_end] if dd_start != -1 and dd_end != -1 else ''
    contam = run_contamination_scan(note, dd_text)
    contam_total = sum(contam.values())
    print(f"Contamination total: {contam_total} -> { {k:v for k,v in contam.items() if v>0} }")

    # 8. Yomikudashi check in translations only
    all_tr_text = '\n'.join(tr_blocks)
    yomi_hits = {p: len(re.findall(p, all_tr_text)) for p in YOMIKUDASHI_PATTERNS}
    yomi_total = sum(yomi_hits.values())
    print(f"Yomikudashi remnants in translations: {yomi_total} -> { {k:v for k,v in yomi_hits.items() if v>0} }")

    # 9. Bracket balance across entire manuscript
    pairs = [('（', '）'), ('「', '」'), ('『', '』'), ('〔', '〕'), ('(', ')')]
    b_diffs = {}
    for op, cl in pairs:
        diff = note.count(op) - note.count(cl)
        b_diffs[op+cl] = (note.count(op), note.count(cl), diff)
    print(f"Bracket balance: {b_diffs}")

    # 10. Credit line, hacchake, hashtags
    credit_exact = '訳者: 人工知能（Antigravity、Gemini Neon、Medium）による翻刻・訳・解説を、人工知能（Muse Spark）が整え、hacchakeが手作業で公開した。'
    credit_cnt = note.count(credit_exact)
    last_line = lines[-1].strip()
    tags = re.findall(r'#\S+', last_line)
    model_in_tags = any(m in last_line.lower() for m in ['gemini', 'neon', 'antigravity', 'gpt', 'claude', 'muse'])
    print(f"Credit exact count: {credit_cnt}, Last line tags ({len(tags)}): {last_line}, model_in_tags={model_in_tags}")

    print("\n=== STAGE 2: TRANSCRIPTION & FIGURES 3-WAY CHECK ===")
    # Transcription diff
    trans_blocks = re.findall(r'^=== .+? ===\n(.*?)(?=\n\n=== |\Z)', trans, re.S | re.M)
    trans_blocks = [b.strip() for b in trans_blocks]
    orig_blocks_s = [b.strip() for b in orig_blocks]
    diff_units = [i for i in range(min(len(trans_blocks), len(orig_blocks_s))) if trans_blocks[i] != orig_blocks_s[i]]
    print(f"Transcription blocks: {len(trans_blocks)} vs Note 原文 blocks: {len(orig_blocks_s)}, diffs: {len(diff_units)} {diff_units}")

    # 3-way figure check: Note captions == Memo table == images/ actual files
    note_figs = re.findall(r'^（図版：.+?｜file: ([^）]+)）$', note, re.M)
    memo_figs = re.findall(r'\b(fig\d{3}\.(?:jpg|png))\b', memo)
    # deduplicate preserving order only for table rows (count lines starting with | fig or - fig)
    memo_table_figs = re.findall(r'^- (fig\d{3}\.(?:jpg|png))\b', memo, re.M)
    dir_figs = sorted(os.listdir(IMG_DIR))
    print(f"Figure counts: Note={len(note_figs)}, Memo list={len(memo_table_figs)}, images/={len(dir_figs)}")
    print(f"Exact set match Note==images/: {set(note_figs) == set(dir_figs)}, Note==Memo: {set(note_figs) == set(memo_table_figs)}")
    print(f"Order match Note==sorted(images/): {note_figs == dir_figs}")

    # Verify all images openable
    unreadable = []
    for fn in dir_figs:
        try:
            with Image.open(os.path.join(IMG_DIR, fn)) as im:
                im.verify()
        except Exception as e:
            unreadable.append((fn, str(e)))
    print(f"Unreadable images: {len(unreadable)}")

    print("\n=== STAGE 3: POST-UNIT GATE & FOLDER CHECK ===")
    total_chars = len(note)
    gate_ok = total_chars < 290000
    print(f"Posts: 1, Total chars: {total_chars:,}, Avg chars: {total_chars:,}, <290,000 gate: {gate_ok}")
    folder_items = sorted(os.listdir(WORK_DIR))
    print(f"Work folder items: {folder_items}")
    print(f"First 3 lines:\n  " + "\n  ".join(lines[:3]))
    print(f"Last 4 lines:\n  " + "\n  ".join(lines[-4:]))

    # Summary assertion
    ok_all = (
        det == tot and line1_ok and not missing_secs and dds == ['1','2','3','4','5']
        and len(h_orig) == 25 and len(h_tr) == 25 and len(h_cm) == 25 and seq_ok
        and contam_total == 0 and yomi_total == 0
        and all(v[2] == 0 for v in b_diffs.values())
        and credit_cnt == 1 and 3 <= len(tags) <= 5 and not model_in_tags
        and len(trans_blocks) == 25 and len(diff_units) == 0
        and len(note_figs) == 269 and len(memo_table_figs) == 269 and len(dir_figs) == 269
        and note_figs == dir_figs and set(note_figs) == set(memo_table_figs)
        and len(unreadable) == 0 and gate_ok
    )
    print(f"\n>>> OVERALL STATUS: {'ALL PASS' if ok_all else 'NEEDS ATTENTION'} <<<")
    return 0 if ok_all else 1

if __name__ == '__main__':
    sys.exit(check_all())
