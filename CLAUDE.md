# translations 運用ルール（Claude Code / Gemini 共通）

翻訳・現代語訳・翻刻を note（magic_pothos3723）へ出すリポジトリ。台帳は `ledger/`（正本は CSV）。

## 作品に着手するとき（必須）
1. 作業の最初に `git pull`。
2. `ledger/works.csv` を、題名・原題・著者の全表記と、収録作の個別名で grep（`aliases` `contains` `title_*`）。`articles.csv` も引く。
3. 既訳チェック：商業出版の既訳があれば `skipped`。Kindle等の自費出版は既訳とみなさない。
4. `status=reserved`、`owner`、`locked_at` で行を追加し、**即コミットして push**（ロック）。reserved が7日更新なしなら失効。
5. 着手で `in_progress`、原稿完成で `drafted`、note公開後に `published` と `articles.csv` へ追記（note_key・URL・model・role）して push。

## 台帳の push
`ledger/` と CLAUDE.md の更新に限り、頼まれなくても push してよい（2026-12-12 ユーザー許可）。他のファイルの push は従来どおり頼まれてから。

## 記事体裁
- 書誌情報（**原書・底本・翻刻のしかた・著作権・訳者［実際のモデル名］・訳の性格**の6項目）および免責は、冒頭には置かず**末尾の「書誌・出典」ブロックにまとめて記載する**（記事は導入・本文から読みやすく始める）。
- 複数回は全回の目次＋「関連する投稿」（別モデルの記事も。Note上ではクリック可能なリンクにする）。
- 図版は著作権が切れていれば全て収録。挿絵がなくても表紙か本文画像を最低1枚。
- 本文に「#数字」を書かない。タグは末尾の1行だけ。表は箇条書きに直す。
