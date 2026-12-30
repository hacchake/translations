import os, re, sys
from PIL import Image

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
NOTE_PATH = os.path.join(WORK_DIR, 'shui-ojo-den-note.md')
TRANS_PATH = os.path.join(WORK_DIR, 'shui-ojo-den-transcription.txt')
MEMO_PATH = os.path.join(WORK_DIR, 'shui-ojo-den-memo.md')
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
        hits[name] = len(re.findall(pat, target, flags))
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
        "![alt](images/fig01.jpg)",
        "本文中の #123 参照",
        "| col1 | col2 |",
        "a\tb\tc",
    ])
    hits = run_contamination_scan(sample, "1. 番号付き行")
    det = sum(1 for v in hits.values() if v > 0)
    tot = len(CONTAMINATION_PATTERNS)
    print(f"[SELF-TEST] Contamination detection: {det}/{tot} patterns detected")
    assert det == tot, f"Self-test failed: {det}/{tot}"
    return det, tot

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
    line1_ok = bool(lines) and not lines[0].startswith('#') and len(lines[0].strip()) > 0
    print(f"Line 1 title (no #): {line1_ok} -> {lines[0]}")

    req_secs = ['## はじめに', '## 主な登場人物と用語', '## まとめ', '## 目次・関連作品', '## 書誌・出典', '## AI注意書き']
    missing_secs = [s for s in req_secs if s not in note]
    print(f"Missing required sections: {len(missing_secs)} {missing_secs}")

    dds = re.findall(r'^### 深掘り(\d+)\s+.+$', note, re.M)
    print(f"Deep dive headings: {dds} (expected 1..5)")

    h_hon = re.findall(r'^### 翻刻$', note, re.M)
    h_tr = re.findall(r'^### 現代語訳$', note, re.M)
    h_cm = re.findall(r'^### 解説$', note, re.M)
    print(f"Unit headings: 翻刻={len(h_hon)}, 現代語訳={len(h_tr)}, 解説={len(h_cm)} (expected 99 each)")

    # Check sequence per volume: 巻上 1..29, 巻中 1..34, 巻下 1..31
    u_nums = [int(x) for x in re.findall(r'^## 巻上 第(\d+)伝 ', note, re.M)]
    m_nums = [int(x) for x in re.findall(r'^## 巻中 第(\d+)伝 ', note, re.M)]
    l_nums = [int(x) for x in re.findall(r'^## 巻下 第(\d+)伝 ', note, re.M)]
    seq_ok = (u_nums == list(range(1, 30)) and m_nums == list(range(1, 35)) and l_nums == list(range(1, 32)))
    print(f"Volume biography sequences: 上={len(u_nums)}(1..29), 中={len(m_nums)}(1..34), 下={len(l_nums)}(1..31), exact={seq_ok}")

    hon_blocks = re.findall(r'^### 翻刻\n(.*?)\n\n### 現代語訳', note, re.S | re.M)
    tr_blocks = re.findall(r'^### 現代語訳\n(.*?)\n\n### 解説', note, re.S | re.M)
    cm_blocks = re.findall(r'^### 解説\n(.*?)(?:\n\n## |\Z)', note, re.S | re.M)
    ratios = []
    short_tr = []
    for i, (hb, tb) in enumerate(zip(hon_blocks, tr_blocks)):
        tb_c = re.sub(r'^（図版：.+?）$', '', tb, flags=re.M).strip()
        r = len(tb_c) / max(1, len(hb))
        ratios.append(r)
        if r < 0.7:
            short_tr.append((i, len(hb), len(tb_c), round(r, 2)))
    cm_lens = [len(c.strip()) for c in cm_blocks]
    print(f"Translation/Transcription ratio min={min(ratios):.2f}, max={max(ratios):.2f}, short(<0.7)={len(short_tr)} {short_tr}")
    print(f"Commentary char range: min={min(cm_lens)}, max={max(cm_lens)}")

    uncertain = len(re.findall(r'〔判読不確か', '\n'.join(hon_blocks)))
    missing_m = len(re.findall(r'〔欠落', '\n'.join(hon_blocks)))
    hon_total_chars = sum(len(b) for b in hon_blocks)
    print(f"Uncertain in 翻刻: {uncertain} ({uncertain/max(1,hon_total_chars)*100:.3f}%), Missing: {missing_m}")

    dd_start = note.find('### 深掘り1')
    dd_end = note.find('## 目次・関連作品')
    dd_text = note[dd_start:dd_end] if dd_start != -1 and dd_end != -1 else ''
    contam = run_contamination_scan(note, dd_text)
    contam_total = sum(contam.values())
    print(f"Contamination total: {contam_total} -> { {k:v for k,v in contam.items() if v>0} }")

    all_tr_text = '\n'.join(tr_blocks)
    yomi_hits = {p: len(re.findall(p, all_tr_text)) for p in YOMIKUDASHI_PATTERNS}
    yomi_total = sum(yomi_hits.values())
    print(f"Yomikudashi remnants in translations: {yomi_total} -> { {k:v for k,v in yomi_hits.items() if v>0} }")

    pairs = [('（', '）'), ('「', '」'), ('『', '』'), ('〔', '〕'), ('(', ')')]
    b_diffs = {op+cl: (note.count(op), note.count(cl), note.count(op) - note.count(cl)) for op, cl in pairs}
    print(f"Bracket balance: {b_diffs}")

    credit_exact = '訳者: 人工知能（Antigravity、Gemini Neon、Medium）による翻刻・訳・解説を、人工知能（Muse Spark）が整え、hacchakeが手作業で公開した。'
    credit_cnt = note.count(credit_exact)
    last_line = lines[-1].strip()
    tags = re.findall(r'#\S+', last_line)
    model_in_tags = any(m in last_line.lower() for m in ['gemini', 'neon', 'antigravity', 'gpt', 'claude', 'muse'])
    print(f"Credit exact count: {credit_cnt}, Last line tags ({len(tags)}): {last_line}, model_in_tags={model_in_tags}")

    print("\n=== STAGE 2: TRANSCRIPTION & FIGURES 3-WAY CHECK ===")
    trans_blocks = [b.strip() for b in re.findall(r'^=== .+? ===\n(.*?)(?=\n\n=== |\Z)', trans, re.S | re.M)]
    hon_blocks_s = [b.strip() for b in hon_blocks]
    diff_units = [i for i in range(min(len(trans_blocks), len(hon_blocks_s))) if trans_blocks[i] != hon_blocks_s[i]]
    print(f"Transcription blocks: {len(trans_blocks)} vs Note 翻刻 blocks: {len(hon_blocks_s)}, diffs: {len(diff_units)} {diff_units}")

    note_figs = re.findall(r'^（図版：.+?｜file: ([^）]+)）$', note, re.M)
    memo_figs = re.findall(r'^- (fig\d+\.(?:jpg|png))\b', memo, re.M)
    dir_figs = sorted(os.listdir(IMG_DIR))
    print(f"Figure counts: Note={len(note_figs)}, Memo={len(memo_figs)}, images/={len(dir_figs)}")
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
    print(f"Work folder items: {sorted(os.listdir(WORK_DIR))}")
    print("First 3 lines:\n  " + "\n  ".join(lines[:3]))
    print("Last 4 lines:\n  " + "\n  ".join(lines[-4:]))

    ok_all = (
        det == tot and line1_ok and not missing_secs and dds == ['1','2','3','4','5']
        and len(h_hon) == 99 and len(h_tr) == 99 and len(h_cm) == 99 and seq_ok
        and contam_total == 0 and yomi_total == 0
        and all(v[2] == 0 for v in b_diffs.values())
        and credit_cnt == 1 and 3 <= len(tags) <= 5 and not model_in_tags
        and len(trans_blocks) == 99 and len(diff_units) == 0
        and note_figs == dir_figs == memo_figs and len(note_figs) == 1
        and len(unreadable) == 0 and gate_ok
    )
    print(f"\n>>> OVERALL STATUS: {'ALL PASS' if ok_all else 'NEEDS ATTENTION'} <<<")
    return 0 if ok_all else 1

if __name__ == '__main__':
    sys.exit(check_all())
