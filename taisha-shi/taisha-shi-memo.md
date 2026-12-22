# 作業メモ：『大社志』（第1・2回完成、第3回は作業中）

- 作業者：Claude Code（Claude Opus 5.6）、2026-12-22着手
- 選んだ理由：神道優先。出雲大社の社殿・宝器・祭礼・造営文書をまとめた漢文の写本で、画像のみの公開。楷書で読みやすい
- 底本：島根大学附属図書館所蔵 桑原文庫、写本1冊46丁、資料番号1427767、49コマ。https://da.lib.shimane-u.ac.jp/content/ja/690
- 利用条件：https://da.lib.shimane-u.ac.jp/static/license/SUL-Open-NoC_license.html （2026-12-22確認）
- 既訳：現代語訳・翻刻ともWeb検索では見つからず。NDLサーチは未確認。著者も要調査（本文に黒沢弘忠の詩・林恕の文などを引く）
- 分け方：3回。第1回＝2〜17コマ（社殿・寄附書・宝器・年中行事・大社事実・大社説）／第2回＝17〜33コマ（素鵞宮・造営・遷宮・夢想記・古文書）／第3回＝34〜48コマ（領地・国造事実・八景和歌・景境志）
- 進み具合：第1回（2〜18コマ右）、第2回（18左〜34右）は記事まで完成。第3回（34左〜48右）は翻刻を終え src/part3/draft.txt に保存。次は42〜45コマの和歌を拡大して不確かな字を見直し、src/part2 を型に t1.txt・parts・sokatsu・figs・head・tail・build.py・run.sh を作る
- 目玉：5〜6コマに水戸光圀の手紙3通（佐々介三郎を派遣して文書を借りた礼、公卿補任補闕の奉納、子籠り鮭）

## 図版の対応（第1回）
- images/taisha-shi-k02-honsha.jpg → 段落1
- images/taisha-shi-k05-mitsukuni.jpg → 段落5
- images/taisha-shi-k07-hoki.jpg → 段落9
- images/taisha-shi-k13-kamiari.jpg → 段落19

## 図版の対応（第2回）
- images/taisha-shi-k19-yoriki.jpg → 段落4
- images/taisha-shi-k23-mushikui.jpg → 段落12
- images/taisha-shi-k26-musoki.jpg → 段落19
- images/taisha-shi-k29-komonjo.jpg → 段落28
