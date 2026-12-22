# 作業メモ：『隠岐国産物絵図註書』

- 作業者：Claude Code（Claude Opus 5.6）、2026-12-22着手・完成
- 選んだ理由：神道の『大社雑記』の次に別ジャンル（本草・風土）。画像のみの公開で、彩色図が美しく、短い文で読みやすい。
- 底本：島根大学附属図書館所蔵 桑原文庫、写本1冊、資料番号1427889、39コマ。https://da.lib.shimane-u.ac.jp/content/ja/783
- 画像：https://da.lib.shimane-u.ac.jp/image/open/1427889/コマ番号.tif/full/full/0/default.jpg
- 利用条件：https://da.lib.shimane-u.ac.jp/static/license/SUL-Open-NoC_license.html （2026-12-22確認）
- 既訳：現代語訳はWeb検索では見つからず。NDLサーチは未確認。別写本＝東大総合図書館 田中芳男文庫 T83:207。関連＝『享保・元文諸国産物帳集成』第7巻（1987）、田籠博の諸本論文（1988）。いずれも未照合
- 範囲：1〜37コマ全文、67点。38白紙、39裏表紙。38段落、note1回
- 読み不確か：31か所（0.91%）。方言の呼び名が中心
- 図版8点（要アップロード）：images/ の k30-wani（登場人物欄の後）、k09-kikokuidu（段落9の前）、k18-imoduru（18）、k28-tsukinowa（28）、k29-tobisame（29）、k31-shachihoko（31）、k32-beko（32）、k34-komori（34）。頭に okinokuni-sanbutsu-ezu- が付く
- 照合：拡大画像で翻刻し、疑問字を切り出して見直し。全文の二度読みはしていない
- 判断した所：3左「雜穎萬束」は一万束と解した／29左「届出ス尤題号認やう如左」／34右「八九歩」は八、九分と解した／4右の版心は「存済館」（松江藩の医学校）と読めそうで、丙午＝弘化3年の可能性があるが断定せず
- 生き物の現在名は絵と文からの推定。同定ではない
- 組立：src/split.py → src/build.py（素材 draft.txt、t1〜t3.txt、head.md、tail.md、parts.txt、sokatsu.txt、figs.txt）
