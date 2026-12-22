# 作業メモ：『白瀉天満宮由緒書出』

- 作業者：Claude Code（Claude Opus 5.6）、2026-12-22着手・完成
- 選んだ理由：敵討の実録の次に神道・縁起。画像のみの公開で、景清伝説・祟る金屏風・棟札の写しを含み、短くて読みやすい。
- 底本：島根大学附属図書館所蔵 桑原文庫、写本1冊7丁、資料番号1427766、12コマ。https://da.lib.shimane-u.ac.jp/content/ja/689
- 利用条件：https://da.lib.shimane-u.ac.jp/static/license/SUL-Open-NoC_license.html （2026-12-22確認）
- 既訳：現代語訳・翻刻ともWeb検索では見つからず。NDLサーチは未確認
- 範囲：1〜10コマ全文、20段落、note1回。2・3コマは貼り紙の上下で同じ見開き。11白紙、12裏表紙
- 読み不確か：5か所（0.33%）
- 図版3点（要アップロード）：images/ の k02-kakidashi（段落1の前）、k05-munafuda（5の前）、k09-kagekiyo（16の前）。頭に shirakata-tenmangu-yuisho- が付く
- 照合：拡大画像で翻刻し、疑問字を切り出して見直し。全文の二度読みはしていない
- 判断した所：棟札の裏の年月日は直前の表とつなげて読んだ（延宝5綱近／元禄14綱近／享保12宣維／寛延元宗衍）／「慎守」＝鎮守、「住連」＝注連／「畢一厥以往」の「一」は意味不明のまま残した
- 組立：src/split.py → src/build.py（素材 draft.txt、t1.txt、head.md、tail.md、parts.txt、sokatsu.txt、figs.txt）
