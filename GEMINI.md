# translations 運用ルール（Gemini / Antigravity 側：CLAUDE.md と共通）

翻訳・現代語訳・翻刻を note（`https://note.com/magic_pothos3723`）へ出すリポジトリ。
台帳は `ledger/`（正本は `works.csv`・`articles.csv`、`LEDGER.md` は自動生成のため直接編集禁止）。

## 作品に着手するとき（必須）
1. 作業の最初に `git pull`。
2. `ledger/works.csv` を、題名・原題・著者の全表記と、収録作の個別名で検索（`aliases` / `contains` / `title_ja` / `title_orig`）。`ledger/articles.csv` も照合する。
3. 既訳チェック：商業出版の既訳があれば `skipped` として行を追加し見送る（魔術書は中村心護・大橋喜之、錬金術書は白水社「ヘルメス叢書」に注意）。Kindle 等の自費出版は既訳とみなさない。
4. `status=reserved`、`owner=neon`、`locked_at`（JST ISO形式）で行を追加し、**即コミットして push**（ロック）。`reserved` が7日以上更新なしなら失効。push が競合したら `git pull` し、先に予約されていたら降りる。
5. 着手で `in_progress`、原稿完成で `drafted`、note 公開後に `published` へ更新し、`ledger/articles.csv` に `note_key`・`url`・`work_id`・`part`・`title`・`published_at`・`model`（例：`Gemini 4 Neon`）・`role` を追記。`ledger/check.ps1`（または `ledger/check.py`）で検証して push する。

## 台帳の push
`ledger/` およびルールファイル（`CLAUDE.md` / `GEMINI.md`）の更新に限り、頼まれなくても push してよい（2026-12-12 ユーザー許可）。他のファイルの push は従来どおり頼まれてから。

## 記事体裁（Claude Code / Gemini 共通）
- **書誌・底本・使用モデル・免責はすべて末尾にまとめる**：
  - 記事の冒頭には硬い書誌ブロック（底本・著作権・AIクレジット等）を置かず、導入・本文から読みやすく始める。
  - 記事末尾の「出典」ブロックに、以下をまとめて明記する：
    - 底本タイトル、編者／出版者、年、所蔵機関、URL（NDLは `info:ndljp/pid/...`、国書DBは資料ID併記）
    - `著作権：...`（PDM / CC BY 4.0 等）
    - `翻刻・訳：人工知能（Gemini 4 Neon）`（実際に動いているモデル名）
    - `翻刻・訳文・解説は人工知能（Gemini 4 Neon）によるもので、誤りを含む可能性があります。` の免責
- **他記事へのリンク**：
  - 複数回は「全回の目次」（自分の回に「（この記事）」）＋「関連する投稿」（同じ著者 → 同じ原典・叢書 → 同じ主題の順。別モデルの記事も `articles.csv` から拾って同じ書式で掲載）。
- **画像・挿絵**：著作権切れの表紙・扉・口絵・挿絵・図はすべて収録。挿絵がなくても表紙か本文画像を最低1枚。キャプションは `![図の内容（底本の巻・位置）]`。
- **note 制約**：
  - 1日の公開上限（約16〜22本）に注意。同日に大量公開しない。
  - 本文に `#数字` を書かない（「第◯番」に書き換え）。タグは末尾の1行だけ（5〜8個）。
  - 表は使わず箇条書きに直す。見出しは `##` 以下の3階層まで。
  - 翻刻は必ず原本の版面画像と照合する。
