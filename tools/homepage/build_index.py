#!/usr/bin/env python3
"""Regenerate docs/index.html from the ledger + actual body pages.

Body links are derived from docs/works/<work_id>/*.html on disk, keyed by
work_id. The previous version inherited links from the old index keyed by
title, which (a) gave new/title-mismatched works no link and (b) gave
same-title works each other's links (2026-12-27: 6 duplicated, 6 missing).

Usage: build_index.py [repo_path]   (default: repo root relative to script)
"""
import csv, html, json, os, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import GENRES, GENRE_GROUPS, genres_of, work_genres, esc, CSS, GOATCOUNTER

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
works = list(csv.DictReader(open(os.path.join(REPO, "ledger/works.csv"), encoding="utf-8")))
header_images = json.load(open(os.path.join(REPO, "docs/assets/header-images.json"), encoding="utf-8"))
arts = list(csv.DictReader(open(os.path.join(REPO, "ledger/articles.csv"), encoding="utf-8")))
art_by_work = defaultdict(list)
for a in arts:
    art_by_work[a["work_id"]].append(a)

def _natural(name):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", name)]

def body_pages(work_id):
    """[(relpath, label)] for docs/works/<work_id>/*.html, natural order."""
    wdir = os.path.join(REPO, "docs/works", work_id)
    if not os.path.isdir(wdir):
        return []
    names = sorted((f for f in os.listdir(wdir) if f.endswith(".html")), key=_natural)
    # index.html first, digest last
    names.sort(key=lambda f: (f == "digest.html", f != "index.html"))
    out = []
    for i, fn in enumerate(names, 1):
        stem = fn[:-5]
        if len(names) == 1:
            label = "本文"
        elif stem == "digest":
            label = "ダイジェスト"
        elif stem == "index":
            label = "本文1"
        elif re.fullmatch(r"part\d+", stem):
            label = f"本文{stem[4:]}"
        else:
            label = stem
        out.append((f"works/{work_id}/{fn}", label))
    return out

total_pages = 0
_works_root = os.path.join(REPO, "docs/works")
if os.path.isdir(_works_root):
    for _d in os.listdir(_works_root):
        _p = os.path.join(_works_root, _d)
        if os.path.isdir(_p):
            total_pages += sum(1 for f in os.listdir(_p) if f.endswith(".html"))

# work_genres は gen.py と共通（複数ジャンル所属、2026-12-28）。
# 関連作品カードのジャンル判定と索引のジャンル判定を一致させるため。

work_date = {}
for a in arts:
    if (a.get("published_at") or "") > work_date.get(a["work_id"], ""):
        work_date[a["work_id"]] = a["published_at"]
published_works = [w for w in works if w["status"] == "published"]  # reserved/in_progress/drafted are unpublished: keep off works list
_missing_hdr = [w["work_id"] for w in published_works if w["work_id"] not in header_images]
if _missing_hdr:
    print(f"WARNING: {len(_missing_hdr)} published works have no header image "
          f"in the manifest (purple placeholder): {_missing_hdr}", file=sys.stderr)
published_works.sort(key=lambda w: (bool(work_date.get(w["work_id"])),
                                    work_date.get(w["work_id"], "")), reverse=True)
candidates = [w for w in works if w["status"] == "candidate"]
# ボタン件数は重複込み（複数所属の作品は各ジャンルで数える）。
# 表示は合算でなく「公開◯／候補◯」に分ける（2026-12-28）。
genre_counts_pub = Counter(g for w in published_works for g in work_genres(w))
genre_counts_cand = Counter(g for w in candidates for g in work_genres(w))
genre_counts = genre_counts_pub + genre_counts_cand
REGIONS = ["日本","中国","朝鮮・韓国","東南アジア","インド・南アジア","中央アジア","イラン・ペルシア","中東・アラブ","トルコ","ユダヤ","エジプト・古代近東","ギリシア・ローマ","ヨーロッパ","ロシア・東欧","アフリカ","アメリカ","オセアニア","シベリア・北極圏"]
ERAS = ["紀元前","1〜5世紀","6〜10世紀","11〜15世紀","16〜18世紀","19世紀","20世紀以降"]
region_counts = Counter((w.get("region") or "") for w in published_works + candidates)
era_counts = Counter((w.get("era") or "") for w in published_works + candidates)

def work_li(w):
    gs = work_genres(w)
    g = "|".join(gs)
    glabel = "・".join(gs)
    links = [f'<a href="{rel}">本文:{esc(label)}</a>' for rel, label in body_pages(w["work_id"])]
    arts_w = art_by_work.get(w["work_id"], [])
    for a in arts_w[:3]:
        links.append(f'<a href="{a["url"]}">note:{esc(a["part"])}</a>')
    if len(arts_w) > 3:
        links.append(f"note全{len(arts_w)}回")
    st = esc(" ".join([w["title_ja"], w.get("title_orig", ""), w.get("author", ""), w.get("aliases", ""), w.get("aliases_author", ""), glabel, w.get("region", ""), w.get("era", "")]).lower())
    d = work_date.get(w["work_id"], "")
    datemeta = f' <span class="meta">{esc(d[:10])}</span>' if d else ""
    reg = w.get("region") or ""; era = w.get("era") or ""
    hdr = header_images.get(w["work_id"]) or {}
    thumb = (f'<img class="thumb" src="assets/headers/{esc(hdr["file"])}" alt="" loading="lazy">'
             if hdr.get("file") else '<span class="thumb thumb-none" aria-hidden="true"></span>')
    return (f'<li class="work" data-date="{esc(d)}" data-title="{esc(w["title_ja"])}" '
            f'data-genre="{esc(g)}" data-region="{esc(reg)}" data-era="{esc(era)}" data-search="{st}">{thumb}'
            f'<span class="work-body"><strong>{esc(w["title_ja"])}</strong> '
            f'<span class="meta">[{esc(glabel)}]</span>{datemeta} ' + " ／ ".join(links) + "</span></li>")

def cand_li(w):
    gs = work_genres(w)
    g = "|".join(gs)
    glabel = "・".join(gs)
    st = esc(" ".join([w["title_ja"], w.get("title_orig", ""), w.get("author", ""), w.get("aliases", ""), w.get("aliases_author", ""), glabel, w.get("region", ""), w.get("era", "")]).lower())
    reg = w.get("region") or ""; era = w.get("era") or ""
    return f'<li data-genre="{esc(g)}" data-region="{esc(reg)}" data-era="{esc(era)}" data-search="{st}">{esc(w["title_ja"])} <span class="meta">[{esc(glabel)}]</span></li>'

def _genre_button(g):
    return (f'<button data-genre="{esc(g)}" onclick="setGenre(\'{esc(g)}\')">'
            f'{esc(g)} (公開{genre_counts_pub.get(g,0)}／候補{genre_counts_cand.get(g,0)})</button>')

# ジャンルは大分類の見出しの下に並べる（2026-12-28）。大分類に入っていない
# ジャンルがあれば末尾に出して、ボタンが消えないようにする。
_grouped = [g for _, gs in GENRE_GROUPS for g in gs]
genre_buttons = "".join(
    f'<div class="genre-group"><span class="meta">{esc(group)}:</span>'
    + "".join(_genre_button(g) for g in gs if genre_counts.get(g, 0)) + "</div>"
    for group, gs in GENRE_GROUPS if any(genre_counts.get(g, 0) for g in gs))
genre_buttons += "".join(_genre_button(g) for g in GENRES
                         if g not in _grouped and genre_counts.get(g, 0))
region_buttons = "".join(
    f'<button data-region="{esc(r)}" onclick="setRegion(\'{esc(r)}\')">{esc(r)} ({region_counts.get(r,0)})</button>'
    for r in REGIONS if region_counts.get(r, 0))
era_buttons = "".join(
    f'<button data-era="{esc(e)}" onclick="setEra(\'{esc(e)}\')">{esc(e)} ({era_counts.get(e,0)})</button>'
    for e in ERAS if era_counts.get(e, 0))

index = f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>古典を、現代語で開く。— hacchake 翻訳アーカイブ</title>
<meta name="description" content="世界各地の古典を原典から現代語訳し、解説とともに公開する翻訳アーカイブ。公開記事{len(arts)}本、翻訳候補{len(candidates)}作。本文は日本語訳・英語訳・原典・解説を切り替えて読めます。">
<meta property="og:type" content="website">
<meta property="og:title" content="古典を、現代語で開く。— hacchake 翻訳アーカイブ">
<meta property="og:description" content="世界各地の古典を原典から現代語訳し、解説とともに公開しています。公開記事{len(arts)}本／翻訳候補{len(candidates)}作。">
<meta property="og:url" content="https://hacchake.github.io/translations/">
<link rel="canonical" href="https://hacchake.github.io/translations/">
<style>{CSS}
input{{width:100%;padding:10px;font-size:16px;box-sizing:border-box}}
.genres button,.sorts button,.regions button,.eras button{{font-size:14px;padding:5px 12px;margin:0 6px 8px 0;border:1px solid #5b2a86;background:#fff;color:#5b2a86;border-radius:20px;cursor:pointer}}
.genres button.on,.sorts button.on,.regions button.on,.eras button.on{{background:#5b2a86;color:#fff}}li{{margin:4px 0}}
.genre-group{{margin:2px 0}}.genre-group .meta{{font-weight:bold;margin-right:8px}}
#works li.work{{display:flex;gap:10px;align-items:flex-start;margin:8px 0;list-style:none}}
#works{{padding-left:0}}
.thumb{{width:96px;height:64px;object-fit:cover;border-radius:6px;flex:0 0 96px;background:#eee}}
.thumb-none{{background:linear-gradient(135deg,#efe7f7,#d9c8ee)}}
.work-body{{min-width:0}}
</style>{GOATCOUNTER}</head><body>
<h1>古典を、現代語で開く。</h1>
<p>世界各地の古典を原典から現代語訳し、解説とともに公開しています。本文ページでは「日本語のみ」（現代語訳と解説）「現代語訳のみ」「英語のみ」「原典のみ」「並列」を切り替えて読めます。</p>
<p class="meta">公開記事 {len(arts)} 本 ／ 翻訳候補 {len(candidates)} 作 ／ 本文ページ {total_pages} ページ</p>
<div id="recent" style="display:none"><h2>最近読んだ作品</h2><ul id="recent-list"></ul></div>
<input id="q" type="search" placeholder="キーワード検索（作品名・原題・著者・別名。スペース区切りで複数語）" oninput="applyFilter()">
<div class="genres" style="margin-top:12px">
<span class="meta">ジャンル:</span>
<button data-genre="すべて" class="on" onclick="setGenre('すべて')">すべて</button>{genre_buttons}
</div>
<div class="regions" style="margin-top:4px">
<span class="meta">地域:</span>
<button data-region="すべて" class="on" onclick="setRegion('すべて')">すべて</button>{region_buttons}
</div>
<div class="eras" style="margin-top:4px">
<span class="meta">年代:</span>
<button data-era="すべて" class="on" onclick="setEra('すべて')">すべて</button>{era_buttons}
</div>
<div class="sorts" style="margin-top:4px">
<span class="meta">並び順:</span>
<button data-sort="new" class="on" onclick="setSort('new')">新しい順</button><button data-sort="old" onclick="setSort('old')">古い順</button><button data-sort="name" onclick="setSort('name')">名前順</button>
</div>
<p class="meta" id="count">{len(published_works)+len(candidates)} 件表示中</p>
<h2 id="works-heading">作品一覧（新しい順）</h2>
<ul id="works">
{chr(10).join(work_li(w) for w in published_works)}
</ul>
<h2>翻訳候補</h2>
<ul id="candidates">
{chr(10).join(cand_li(w) for w in candidates)}
</ul>
<footer>翻訳・解説は人工知能によるもので、誤りを含む可能性があります。各記事に底本とライセンスを明記しています。</footer>
<script>
var curGenre='すべて';var curRegion='すべて';var curEra='すべて';var curSort='new';
function setSort(mode){{curSort=mode;
document.querySelectorAll('.sorts button').forEach(function(b){{b.classList.toggle('on',b.dataset.sort===mode);}});
var ul=document.getElementById('works');
var items=Array.prototype.slice.call(ul.querySelectorAll('li'));
items.sort(function(a,b){{
var da=a.dataset.date||'',db=b.dataset.date||'';
if(mode==='name')return (a.dataset.title||'').localeCompare(b.dataset.title||'','ja');
if(!da&&!db)return 0;
if(!da)return 1;
if(!db)return -1;
return mode==='new'?(da<db?1:da>db?-1:0):(da<db?-1:da>db?1:0);}});
items.forEach(function(li){{ul.appendChild(li);}});
document.getElementById('works-heading').textContent='作品一覧（'+(mode==='new'?'新しい順':mode==='old'?'古い順':'名前順')+'）';}}
function setGenre(g){{curGenre=g;
document.querySelectorAll('.genres button').forEach(function(b){{b.classList.toggle('on',b.dataset.genre===g);}});
applyFilter();}}
function setRegion(r){{curRegion=r;
document.querySelectorAll('.regions button').forEach(function(b){{b.classList.toggle('on',b.dataset.region===r);}});
applyFilter();}}
function setEra(e){{curEra=e;
document.querySelectorAll('.eras button').forEach(function(b){{b.classList.toggle('on',b.dataset.era===e);}});
applyFilter();}}
function applyFilter(){{var q=document.getElementById('q').value.toLowerCase();var n=0;
document.querySelectorAll('#works li,#candidates li').forEach(function(li){{
var words=q.split(/\s+/).filter(Boolean);var ok=(curGenre==='すべて'||li.dataset.genre.split('|').indexOf(curGenre)>=0)&&(curRegion==='すべて'||li.dataset.region===curRegion)&&(curEra==='すべて'||li.dataset.era===curEra)&&words.every(function(w){{return li.dataset.search.indexOf(w)>=0;}});
li.style.display=ok?(li.classList.contains('work')?'flex':''):'';if(!ok)li.style.display='none';if(ok)n++;}});
document.getElementById('count').textContent=n+' 件表示中';}}
setSort('new');
applyFilter();
(function(){{try{{var list=JSON.parse(localStorage.getItem('recentWorks')||'[]');if(!list.length)return;var ul=document.getElementById('recent-list');list.slice(0,5).forEach(function(x){{var li=document.createElement('li');var a=document.createElement('a');a.href=x.url;a.textContent=x.title;li.appendChild(a);ul.appendChild(li);}});document.getElementById('recent').style.display='';}}catch(e){{}}}})();
</script></body></html>"""
open(os.path.join(REPO, "docs/index.html"), "w", encoding="utf-8").write(index)
# --- Self-check ---
_no_page = [w["work_id"] for w in published_works if not body_pages(w["work_id"])]
_linked = set(re.findall(r'href="(works/[^"]+\.html)"', index))
_missing_link = [w["work_id"] for w in published_works
                 if body_pages(w["work_id"]) and not any(r in _linked for r, _ in body_pages(w["work_id"]))]
_unpub_dirs = sorted(d for d in os.listdir(_works_root)
                      if os.path.isdir(os.path.join(_works_root, d))
                      and d not in {w["work_id"] for w in published_works}) if os.path.isdir(_works_root) else []
if _no_page:
    print(f"WARNING: {len(_no_page)} published works have no body page: {_no_page}", file=sys.stderr)
if _missing_link:
    print(f"WARNING: {len(_missing_link)} published works have pages but no index link: {_missing_link}", file=sys.stderr)
if _unpub_dirs:
    print(f"NOTE: body-page folders for non-published works (not linked): {_unpub_dirs}", file=sys.stderr)
if not _no_page and not _missing_link:
    print(f"self-check OK: all {len(published_works)} published works have a body page and an index link", file=sys.stderr)
print("works", len(published_works), "candidates", len(candidates), "total_pages", total_pages)
print("region", dict(region_counts))
print("era", dict(era_counts))
