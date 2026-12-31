# 作業メモ：avesta-yasht（全21篇）

担当：Claude Duet（Claude Opus 5.6・effort medium）／2026-12-31

## 1. 底本と頁対応
底本：Geldner, Avesta II（1889）。https://archive.org/details/avestasacredbook02geld
画像番号（archive.org の0始まり）＋2＝印刷頁。第1巻（ヤスナ）は画像番号−57＝印刷頁。

- 第1ヤシュト：60頁 導入〜3節／61頁 4〜8節／62頁 9〜13節／63頁 13〜15節／64頁 15〜19節／65頁 19〜23節／66頁 24〜25節／67頁 26〜28節／68頁 28〜33節
- 第2ヤシュト：69頁 導入〜4節／70頁 5〜9節／71頁 9〜12節／72頁 12〜15節
- 第3ヤシュト：73頁 導入〜3節／74頁 3〜6節／75頁 6〜11節頃／76頁 12〜15節／77頁 15〜19節
- 第4ヤシュト：78頁 導入〜3節／79頁 3〜5節／80頁 5〜8節／81頁 8〜11節／82頁 11節末（同じ頁から第5ヤシュト）

## 2. 単位の機械照合
導入＋節番号で 34・16・20・12、合計82単位。欠番・重複なし（tenken.py で確認）。

## 3. 略記の補い（⟨ ⟩）の出典
- アシェム・ヴォフー：第1巻98頁（ヤスナ27.14）
- アフナ・ヴァイリヤ：第1巻97頁（ヤスナ27.13）
- イェンヘー・ハータンム：第1巻98頁（ヤスナ27.15）、第2巻42頁
- 信仰告白フラヴァラーネ：第1巻97頁（ヤスナ27.12）、58〜59頁（ヤスナ11.16）。底本の略号がどこまでを指すか一義でなく、最初の「フラサスタヤエーチャ」までを補った。TITUS は続く「サーヴァンヘーエ…」の段まで展開している。
- フェラストゥイェー：第1巻58〜59頁（ヤスナ11.17〜18）
- フシュナオスラ：第1ヤシュト導入の全文（第2巻60頁）
- 懺悔文（əž hamā gunāh …）と ǰasa.mē auuaŋhe mazda：第2巻35頁（ニーラング・イ・クスティー）
- kərba mažd …：第2巻36頁（スローシュ・バージュ5）
- hōrməzd i xᵛadāe …、haomaiiō gauua …：第2巻42頁（フルシェード・ニヤーイシュン16）
- ahmāi raēšca …：第1巻227頁（ヤスナ68.11）
- hazaŋrəm …：第1巻229頁（ヤスナ68.15）
- 1.32後半：第1巻95頁（ヤスナ27.1〜2）

## 4. 電子テキストとの付け合わせ（照合だけに使用。転載していない）
### 照合先
- avesta.org：https://www.avesta.org/ka/yt1.htm 〜 yt4.htm … 第1〜4、全節照合済み
- TITUS：https://titus.uni-frankfurt.de/texte/etcs/iran/airan/avesta/avest074.htm 〜 avest077.htm … 第1〜4、全節照合済み
- CAB（ベルリン自由大学）：接続がタイムアウトし、使えなかった。
- MUYA：ヤスナのみのため使っていない。
- これとは別に、同じ画像を自作の文字認識で読み、転写と突き合わせた。

### 結果
- 自作の文字認識との突き合わせ：補いを除く15,788字のうち、少なくとも一つの読み取り結果と一致したのは15,406字（約97.6%）。残る382字は、下線の長い d・b、合字、小さな活字のパーザンドに集中する。このうち主な語は頁画像を拡大して確かめた。残りは電子テキストとの一致で確かめただけで、画像での一字ずつの再確認はしていない。
- avesta.org（正規化後）：相違63箇所（第1：21、第2：14、第3：10、第4：18）。(3) に挙げたもの以外は、電子側が定型句を略記していることによる。
- TITUS：相違251箇所（第1：55、第2：45、第3：95、第4：56）。うち120箇所は転写の流儀（ǰ と j）。残り131箇所の多くは、電子側が反復を展開していること、結びのパーザンドの欠落による。それ以外の主なものを (3) に挙げた。

### (1) 自分の読み違いとして直したもの（底本画像で確認）
- 1.7 nåmō → nāumō
- 1.13 fṣūṣə.mąθra → fṣūṣe.mąθra
- 1.32 yeŋ́he dāθre → yehe dāθre
- アフナ・ヴァイリヤの š́iiaoθnanąm → š́iiaoθananąm（各篇の該当箇所すべて）
- 2.0・3.0・4.0 aməhə̄spəṇd → aməšāspəṇd、3.0 ardabahəšt → ardabahišt
- 導入の刻限指示 (gāh i rōž) → (gāh ci bə̄t̰)（1.0）
- 結びのパーザンド vaēm vahe → vaem vahə、āgahī → āgāhī

### (2) 転写の流儀の違い（自前の凡例に統一）
ǰ／j、θ／ϑ、ṣ／ṣ̌、å／ā̊、xᵛ／xv、uu・ii／v・y、ə̄／ê、γ／kh など。照合の前に正規化して除いた。TITUS の ǰ→j だけは集計に残っている。

### (3) 校訂の違い・電子側の誤り（底本のまま）
- 1.0 ほか hōrməzd：両サイトとも hōrmezd。底本の字は ə。
- 1.0 ほか gə̄θī：TITUS は gəθī。avesta.org は gêthî で底本と一致。
- 1.0 ほか ōxe：TITUS は ōxš。底本と avesta.org は e。
- 1.5 tauruuaiiąstəməmca：TITUS は u が一つ少ない。
- 1.11 pərəθuuainikaiiå：TITUS は n が r。
- 1.13 fṣūmå：TITUS は短い u。
- 1.22 ahunəm：TITUS は ahurəm。
- 1.29 maire：TITUS は maine。
- 1.33・4.11：電子テキストは aθa ǰamiiāt̰ yaθa āfrīnāmi を入れる。底本のこの箇所には無い。
- 2.0・3.0・4.0 staomi：電子テキストは語末が長い ī。底本は第1ヤシュトだけ長く、あとは短い。
- 2.14 utauuata：TITUS は upauuata。
- 3.10・3.13 baēuuanō：TITUS は baēuuarō。
- 3.11 bizəṇgrō.ciθra の次の ǰaiṇti：TITUS に脱落。
- 3.17 mərəṇcainīš：TITUS は c が j。
- 4.0 aβərdāt̰：TITUS は語末 d。
- 4.10 hauruuatātəm：TITUS は第3ヤシュトの句（アシャ・ヴァヒシュタ）が混入。
- 結びのパーザンド：TITUS は xᵛadāe、hamā sardagą と、kərba mažd の一部を欠く。
- 1.31・2.14・2.15：avesta.org は底本どおり略記のまま。
訳の意味が変わる相違は、1.22（アフナ・ヴァイリヤの祈り／主）と 4.10（神の名）だけで、どちらも底本の読みが文脈に合う。TITUS側の入力の誤りとみられるため、記事の語釈では触れていない。

## 5. 底本の校訂記号
- 疑いの印（†）：1.19 mąnaiiən、1.24 mā.təm、1.28 uṣi、1.31 ahe（記事では1.30の語釈で触れた）
- 補正の印（*…*）：3.3末尾、3.5 aŋrō mainiiuš、4.5 kąmcit̰ vā aipiiaēnąm … raēθβanąm

## 6. 図版の対応表
- fig01.jpg：第2巻の扉（画像0）→「はじめに」
- fig02.jpg：60頁（画像58）→ 第1ヤシュト冒頭
- fig03.jpg：69頁（画像67）→ 第2ヤシュト冒頭
- fig04.jpg：73頁（画像71）→ 第3ヤシュト冒頭
- fig05.jpg：78頁（画像76）→ 第4ヤシュト冒頭
底本のこの範囲に、扉の図案のほか挿絵・図表はない。載せなかった図版はない。

## 7. 訳が不確かな箇所
第1：7・19・24・26・29・32節／第2：11〜14節／第3：1・9節／第4：1・3・7・8・9節。記事では〔訳不確か〕〔語義不確か〕または語釈で示した。判読できない字は無かった。

## 8. ダルメステテール英訳（SBE 23）の使用範囲
avesta.org に載る第1〜4の英訳を、節の区切りと文意の確認に参照した。訳の底本にはしていない。日本語既訳は参照していない。

## 9. 作り方
text_yt01-04.py（転写）、yaku_yt01-04.py（訳・語釈）、honbun_kiji1.py（その他の文章）→ `python3 build.py 1` で ../avesta-yasht-01.md を生成。第5ヤシュト以降は text_ytNN.txt・yaku_ytNN.py、共通の定型句は teikei.py。kana.py がカナの読みを作る。tenken.py が自己点検。collate.py は作業用の保存先にある底本読み取り結果と取得頁を使うため、そのままでは他の環境で動かない。

# 第5〜7ヤシュトの追加分（2026-12-31）

## 10. 底本の頁対応（画像番号＋2＝印刷頁）
- 第5：第2巻82〜102頁（画像80〜100）／第6：102〜104頁（画像100〜102）／第7：104〜105頁（画像102〜103）

## 11. 翻刻の手順
頁画像を自作の文字認識で読み（濃度の基準を3通りに変えて突き合わせ）、TITUS の本文と一字ずつ整列させ、食い違った語を一覧にした（第5は244語、第6は8語、第7は4語）。多くは、隣とくっついた字の切り分け損ないだった。綴りの相違に当たりうる行は切り出して画像で見た。くっつき字と分かる語は、一つずつは拡大していない。底本に印刷されていない部分は、読み取りに現れないことを手がかりに ⟨ ⟩ で囲んだ。

## 12. 付け合わせの結果（shogo.py。導入と結びの祈りを除く）
- 第5：TITUS と相違13箇所、avesta.org と相違17箇所（同サイトの綴りの揺れや入力の誤りとみられるものを含む）。https://titus.uni-frankfurt.de/texte/etcs/iran/airan/avesta/avest078.htm 、https://www.avesta.org/ka/yt5.htm
- 第6・第7：どちらとも相違0。avest079.htm・avest080.htm、yt6.htm・yt7.htm
- 判定
  - 自分の下書きの誤りを直したもの：5.26 saokāca、5.95 haiti（2度）、5.131 aruuaṇtəm
  - TITUS が底本と異なり、底本を採ったもの：5.11 paouruua vāṣəm、5.26 saokāca、5.33 vīsō（2度目）、5.34 ǰaiδiiat̰、5.49 caēcistahe、5.63 moṣu、5.95 haiti（2度）、5.120 mīšti・friiaŋhuṇtaēca、5.124 pairiaŋharštābiiō、5.131 aruuaṇtəm
  - avesta.org だけが異なるもの：5.35 dāθriš（底本と TITUS は kāθriš）、5.77・78 huškəm の k 脱落など
- 訳に影響：5.95 haiti は語の働きが不明なので語釈に記した。5.50 xᵛarətąm は carətąm と読む説で訳し、語釈に記した

## 13. 略記の補い
- 第5の導入は第1〜4と同じ。女神への礼拝句（5.9）、呼びかけ（5.1）、供物の句は、同じ讃歌の初出箇所の全文。第6の導入「不死の太陽」の後は第2巻37頁（フルシェード・ニヤーイシュン冒頭）

## 14. 図版の追加
- fig06.jpg：82頁（画像80）→ 第5冒頭／fig07.jpg：103頁（画像101）→ 第6冒頭／fig08.jpg：104頁（画像102）→ 第7冒頭

## 15. 訳が不確かな箇所
第5：6・7・50・87・90・92・93・95・126・127・128・130節／第6：1節／第7：4節

## 16. 英訳の参照
avesta.org に載るダルメステテール英訳を、第5の第61〜114節と、第6・第7で、文意の確認に参照した。

## 17. 投稿単位（ヤシュトの部、途中経過）
- 第1回：第1〜7ヤシュト。1本で約23.5万字、上限の目安28万字以内
- 第2回以降：未作成。部全体の本数・平均は全篇の完成後に表にする

## 18. 翻刻の道具（dougu/）
底本頁の取得 pg.py、文字認識 ocr.sh・comp2.py・seg.py・read.py（見本 ex.npz は、保存用に字ごと最大70例へ減らしたもの）、突き合わせ vote.py・bt.py（al.c を共有ライブラリにして使う）、行の切り出し lc.py、TITUS 頁の読み込み titus.py。保存先のパスは作業環境のものなので、別の環境では書き換えて使う。

# 第8〜12ヤシュトの追加分（2026-12-31、第2回・第3回の記事）

## 19. 底本の頁対応（第2巻、画像番号＋2＝印刷頁）
- 第8：105〜118頁（画像103〜116）／第9：118〜125頁（画像116〜123）／第10：125〜157頁（画像123〜155）／第11：157〜162頁（画像155〜160）／第12：162〜167頁（画像161〜165、標題は163頁）
- 第10の第57〜59節は底本が一括した番号で、内部の区切りがない。記事では第57節に一括（欠けではない）。

## 20. 投稿単位
- 第2回＝第8・9と第10の第78節まで（底本の第19カルデの終わり）。第3回＝第10の第79節から・第11・第12。
- 理由：第8〜10を1本にすると約28.4万字となり、上限の28万字を超えるため。割り付けは kiji.py。
- 予定：第4回＝第13・14、第5回＝第15〜21。

## 21. 図版
- fig09：105頁→第8冒頭／fig10：119頁→第9冒頭／fig11：125頁→第10冒頭／fig12：142頁→第10後半の冒頭（第79節）／fig13：157頁→第11冒頭／fig14：163頁→第12冒頭／fig15：167頁→第13冒頭（第4回用）。底本のこの範囲に挿絵・図表はない。

## 22. 三者照合と付け合わせ
手順は第11章と同じ。底本の読み取り・TITUS・avesta.org を突き合わせ、要確認の語（第8＝26、第9＝12、第10＝47、第11＝8、第12＝9）を画像か字形で判定した。TITUS：avest081〜085.htm、avesta.org：yt8〜yt12.htm。
下は shogo.py の出力（自分の転写→電子テキスト。導入と結びの祈りを除く）。TITUS との相違は、すべて底本の読みを採った。8.12 strə̄uš、10.136 maēθanəm などは底本の印刷がそうなっている。12.9〜37 の parakauuistəma は、初出の12.7（底本に印刷）に補いを合わせたもの。第9の ahmāi の重なりと caxrąm／caθrąm は、補い部分を底本の初出（9.2ほか）に合わせたもの。
avesta.org の相違の多くは同サイトの綴りの揺れ・入力の誤りと、略記の範囲の違い。
訳に影響するもの：なし（10.113、10.136は語釈または〔訳不確か〕の印の範囲）。

### 第8
TITUS 相違 5
8.2 bərəza[ṇ→n]təmdū
8.12 uuestr[ə̄→å]ušyąh
8.41 maidey[i→ī]māpōp
8.56 stišnō[i→ī]t̰haēn
8.59 iriiōg[ə→ə̄]uruua
avesta.org 相違 5 節欠け [27, 28, 53]
8.9 yådaing[a→â]vôhuyâ | 8.26 rukašem[→tåyûidhyathôzarathuštraârapithvinemzrvân] | 8.38 aoitišh[e→ê]mithrô | 8.52 tištrîm[→huyâiryãmnãmaaojaite] | 8.58 yådaing[a→â]vôpasû

### 第9
TITUS 相違 15
9.7 anat̰ca[x→θ]rąmfṣ
9.12 anat̰ca[x→θ]rąmfṣ
9.15 daθat̰[→ahmāi]ahmāi
9.16 anat̰ca[x→θ]rąmfṣ
9.18 išcaēc[i→a]stahe
9.19 daθat̰[→ahmāi]ahmāi
9.20 anat̰ca[x→θ]rąmfṣ
9.21 išcaēc[i→a]stahe
9.22 išcaēc[i→a]stahe
9.23 daθat̰[→ahmāi]ahmāi
9.24 anat̰ca[x→θ]rąmfṣ
9.27 daθat̰[→ahmāi]ahmāi
9.28 anat̰ca[x→θ]rąmfṣ
9.31 tąθrii[ā→a]uuaṇt
9.31 ŋraγnā[i→ī]baēuu
avesta.org 相違 6 節欠け []
9.9 extîmav[a→i]barâni | 9.18 ôišcaêc[i→a]stahej | 9.21 ôišcaêc[i→a]stahej | 9.22 ôišcaêc[i→a]stahej | 9.31 mnijanâ[n→]ispinj | 9.32 tahmâit[at→ãm]avatây

### 第10
TITUS 相違 10
10.13 nāitia[δ→d]āt̰vīs
10.45 uǰəmhi[š→s]pōsəm
10.55 azaiia[ṇ→n]tayaθ
10.94 biṣiia[ṇ→n]tąmah
10.104 ṇtimiθ[r→]ōaoǰa
10.113 aiiōta[δ→γ]ahuna
10.118 tōzaoṣ[ą→å]ahera
10.133 iiaoit[→ō]ištar
10.136 maēθan[ə→ą]m
10.141 ərəθra[uu→ii]åzaēn
avesta.org 相違 16 節欠け []
10.5 myâtava[i→]ngeâca | 10.5 yâtrava[i→]ngeâca | 10.5 ithûrôy[e→a]snyôva | 10.5 ividrux[dh→t]ôvîspe | 10.7 fnemjag[a→â]urvång | 10.20 manyent[e→i]apašiv | 10.41 aêcayei[→n]tiyath | 10.45 rujemhi[š→s]pôsemn | 10.50 urufrao[→r]vaêsyã | 10.66 âtemugr[as→em]cadâmô | 10.74 zayanta[→y]athaan | 10.78 aoyaoit[ô→]ištûmt | 10.86 azimnab[â→a]dhaust | 10.86 mnabâdh[a→â]ustâna | 10.98 ugaoyao[→i]tôišgr | 10.134 rateres[en→ai]tivîsp

### 第11
TITUS 相違 2
11.11 [→†]yōana
11.14 åspəṇt[a→å]aoiha
avesta.org 相違 2 節欠け []
11.3 ištôahu[n→r]ôvairy | 11.8 acaaing[å→e]amaver

### 第12
TITUS 相違 30
12.7 uistəm[→c]araṣn
12.9 uistəm[→c]araṣn
12.10 uistəm[→c]araṣn
12.11 uistəm[→c]araṣn
12.12 uistəm[→c]araṣn
12.13 uistəm[→c]araṣn
12.14 uistəm[→c]araṣn
12.15 uistəm[→c]araṣn
12.16 uistəm[→c]araṣn
12.17 uistəm[→c]araṣn
12.18 uistəm[→c]araṣn
12.19 uistəm[→c]araṣn
12.20 uistəm[→c]araṣn
12.21 uistəm[→c]araṣn
12.22 uistəm[→c]araṣn
12.23 uistəm[→c]araṣn
12.24 uistəm[→c]araṣn
12.25 uistəm[→c]araṣn
12.26 uistəm[→c]araṣn
12.27 uistəm[→c]araṣn
12.28 uistəm[→c]araṣn
12.29 uistəm[→c]araṣn
12.30 uistəm[→c]araṣn
12.31 uistəm[→c]araṣn
12.32 uistəm[→c]araṣn
12.33 uistəm[→c]araṣn
12.34 uistəm[→c]araṣn
12.35 uistəm[→c]araṣn
12.36 uistəm[→c]araṣn
12.37 uistəm[→c]araṣn
avesta.org 相違 1 節欠け []
12.9 ayamahi[frînâmahi→]rašnûm

## 23. 訳が不確かな箇所
〔訳不確か〕〔語義不確か〕の印を付けた。多いのは第10（造り主の呪い、136〜140節など）と第12（3節の供物の名、8節末尾）。第12の8節末尾（kəṣa vašta 以下）は語義不明のため訳さず、そのむねを本文と語釈に示した。

## 24. 英訳の参照
avesta.org に載るダルメステテール英訳（SBE 23）を、第8〜12の文意の確認に参照した。底本にはしていない。日本語既訳は参照していない。

## 25. 第4回（第13・14）の頁対応と図版
- 第13：167〜205頁（画像165〜203）／第14：205〜220頁（画像203〜218）
- fig15＝167頁（第13冒頭）、fig16＝205頁（第14冒頭）。どちらも底本の頁画像で、底本に挿絵はない。
- 投稿単位：第4回＝第13・14（約19.6万字）。20万字をわずかに下回るが、第15〜21を加えると上限を超えるため、この区切りとする。

## 26. 第13・14の照合
要確認の語（第13＝72、第14＝18）を画像か字形で判定した。TITUS：avest086・087.htm、avesta.org：yt13・yt14.htm。TITUS との相違は、すべて底本の読みを採った。
- 画像207（209頁）は、段を分ける罫線がかすれて行の検出が途中で切れていたため、読み取りをやり直した（左段16行・右段16行）。
- 13.4〜8 は底本が初めと終わりだけを示すので、間を第5の1〜5節から補った。13.155 の daēnō.sācąm は、頭の字が d とも k とも見えるが d と判断した。同節の祈りは底本の「八度」の表示に従い、全文を一度掲げて回数を添えた。
- 訳に影響するもの：13.18（hō「その者は」／TITUS yō「〜する者は」）、14.38（tərəsəṇtu「恐れるがよい」／TITUS tərəsəṇti「恐れる」）、14.63（apąš「背後に」／TITUS apąm「水の」）。いずれも語釈に書いた。
下は shogo.py の出力（自分の転写→電子テキスト）。avesta.org の第14の節欠け31・33は、同サイトが30〜31、32〜33を一続きに載せているため。

### 第13
TITUS 相違 18
13.4 frāδan[ą→a]maṣao
13.5 garəβą[n→]yaožd
13.7 zraiiā[i→]vouru
13.8 garəβą[n→]hāxṣa
13.18 xṣaθrō[h→y]ōaŋhā
13.24 aptəmc[a→i]kuṣed
13.41 dāθr[ī→i]šahmā
13.48 ŋraγnā[i→ī]baēuu
13.87 frauua[ṣ→š́]īmyaz
13.87 cayahm[a→ā]t̰haca
13.87 frauua[ṣ→š́]īmcay
13.107 auuōaē[ṣ→š]ištōy
13.155 amaide[→hōrməzdiaβazūnīmardummardumsardagąhambāyaštivahąvaēmvahədīnimazdaiiasnąāgāhīāstuuąnīnə̄kīrasąnāt̰ə̄duṇbāt̰]yaθāa
13.155 stārəm[(→yaθāahūvairiiōaθāratušaṣāt̰cīt̰]haštb
13.155 rəm(ha[→cāvaŋhə̄u]štbār
13.155 əm(haš[→dazdāmanaŋhōš́iiaoθananąmaŋhə̄ušmazdāixṣaθrəmcāahurāiāyimdrigubiiōdadat̰vās]tbār)
13.155 m(hašt[b→]ār)
13.155 aštbār[)→əmyaθāahūvairiiōaθāratušaṣāt̰cīt̰hacāvaŋhə̄ušdazdāmanaŋhōš́iiaoθananąmaŋhə̄ušmazdāixṣaθrəmcāahurāiāyimdr…（祈りの反復。底本は「八度」と略記）
avesta.org 相違 222 節欠け []
うち 194 件は、底本が y°. と略した yazamaide（⟨ ⟩で補った）
13.5 [→yâvîspanãmaršnãmxšudråyaoždadhâitiyâvîsp] | 13.7 [→yaozentivîspekaranôzrayâvourukašayaâvîsp] | 13.54 zdadhât[ã→e]mpaiti | 13.64 dhememc[i→î]tmyezd | 13.75 espentå[→fravašayô]yazama | 13.97 ôfrânye[h→y]eašaon | 13.111 taheaša[heaša→]onôfra | 13.124 pouruba[n→]ngahez | 13.127 ušašaon[å→ô]fravaš | 13.127 ušašaon[å→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 yåašaon[yå→ô]fravaš | 13.139 zamaide[→uštavaityåašaonôfravašîmyazamaidetušnâma] | 13.141 yåašaon[yå→ô]fravaš | 13.141 yåašaon[yå→ô]fravaš | 13.141 yåašaon[yå→ô]fravaš | 13.143 ãmašaon[ãm→ô]fravaš | 13.143 mfravaš[ayô→îm]yazama | 13.143 ãmašaon[ãm→ô]fravaš | 13.143 mfravaš[ayô→îm]yazama | 13.148 îspanãm[ca→]ångãma | 13.155 gêhâtãm[→âatyesnepaitîvangômazdåahurôvaêthâašâtha]tåscây | 13.155 ûvairyô[haštbâr→]

### 第14
TITUS 相違 8
14.7 ōauuaθ[a→ō]āǰasa
14.15 hmāipu[xδ→θr]ōāǰas
14.38 rəsəṇt[u→i]auruu
14.38 rəsəṇt[u→i]dušma
14.56 iąnəmf[ṣ→r]ānaii
14.56 it̰ǰanə[n→m]haδah
14.57 uizait[i→e]niuua
14.63 nąmapą[š→m]gauuō
avesta.org 相違 4 節欠け [31, 33]
14.30 šôkarem[→aomcasûkemyimbaraitiaspôaršayôtãthryasci] | 14.32 šôkarem[→aomcasûkemyimbaraitikahrkâsôzarenumainiš] | 14.40 zafanem[→thrikameredhemxšvašašîmhazangrâyaoxštîma]mahrkâ | 14.57 erethrâ[j→c]anemba

## 27. 第13・14の訳で不確かな箇所
- 第13：11（胎児の節の動詞）、13、26、45〜46、64、71〜73、89、99〜100、105、111、125〜126（地名か人名か）、129、146、151 など。人名は属格形から戻したもので、語幹の確かでないものがある。
- 第14：11〜13（駱駝の形容）、19〜20（猛禽）、28〜29、33、36〜37、43〜48、55〜57、59〜61、63 など。
- 今日の価値観と衝突する箇所：13.48（敵国をまとめて討つ）、13.99〜100（武力による布教）、13.105（異説の者を打つ）、13.142（ジャヒー）、14.50〜53（祭儀からの排除と罰）。語調を和らげずに訳し、語釈か解説に位置づけを書いた。
- 英訳（ダルメステテール、SBE 23）を文意の確認に参照。日本語既訳は参照していない。

## 28. 第5回（第15〜21）の頁対応と図版
- 第15：220頁から／第16：228頁から／第17：231頁から／第18：239頁から／第19：242頁から／第20：258頁から／第21：259頁（画像番号＋2＝印刷頁）
- fig17＝220頁、fig18＝228頁、fig19＝231頁、fig20＝239頁、fig21＝242頁、fig22＝258頁、fig23＝259頁。各篇の冒頭の頁画像で、底本に挿絵はない。
- 節：第15＝導入〜58、第16＝〜20、第17＝〜62、第18＝〜9、第19＝〜97、第20＝〜3、第21＝〜2。計258単位、欠番・重複なし。

## 29. 第15〜21の照合
要確認の語（第15＝16、第16＝2、第17＝9、第18＝6、第19＝28、第20＝2）を画像か字形で判定した。TITUS：avest088〜094.htm、avesta.org：yt15〜yt21.htm。相違は底本の読みを採った。
- 225頁は行の検出が途中で切れていたため、読み取りをやり直した。15.55〜57は略記ではなく全文が印刷されている。
- 17.10 に紛れていた17.29〜30の補いを、本来の位置へ移した。17.30 は底本では番号のない略記部分にある。
- 19.24 は TITUS では19.20に重なっているため、同サイトに節がない。底本に従って立てた。
- 19.42 と19.96の「…」は、底本が点線で示す欠落。18.7の祈りの反復は、底本の回数表示（四度、三度）のまま。
- 訳に影響するもの：18.8（TITUS だけに aṣəm vohū がある）。語釈に書いた。
- 未確定：17.59 は本文を stāuuištəm としたが、機械読み取りは stauuištəm。意味は変わらない。
- 21の末尾の奥書「vīst u yak yašt tamąm šut」は、底本が一つの写本（E1）から載せたもの。本文に入れた。
下は shogo.py の出力（自分の転写→電子テキスト）。

### 第15
TITUS 相違 13 節なし []
15.6 acahii[→a]eheca
15.10 acahii[→a]eheca
15.14 acahii[→a]eheca
15.18 acahii[→a]eheca
15.22 acahii[→a]eheca
15.24 zāitə̄e[g→]aēθii
15.26 acahii[→a]eheca
15.30 acahii[→a]eheca
15.34 acahii[→a]eheca
15.38 acahii[→a]eheca
15.42 acahii[→a]eheca
15.43 maahmi[a→ā]ṣāumz
15.54 aiiamn[å→ō]hamōx
avesta.org 相違 2 節欠け []
15.24 eredhem[→hvarenangacatemyazâisurunvatayasnaugremv]mahrkâ | 15.28 ôurvâxš[→a]yayatj

### 第16
TITUS 相違 1 節なし []
16.11 razišt[ą→a]mcist
avesta.org 相違 0 節欠け []

### 第17
TITUS 相違 26 節なし []
17.4 amaide[x→]ṣōiθn
17.4 anat̰ca[x→θ]rąmam
17.17 ōzbaii[ə→e]ṇtąms
17.20 vairii[a→ō]auuau
17.23 amaide[x→]ṣōiθn
17.23 anat̰ca[x→θ]rąmam
17.27 amaide[x→]ṣōiθn
17.27 anat̰ca[x→θ]rąmam
17.32 amaide[x→]ṣōiθn
17.32 anat̰ca[x→θ]rąmam
17.36 amaide[x→]ṣōiθn
17.36 anat̰ca[x→θ]rąmam
17.38 išcaēc[i→a]stahe
17.40 amaide[x→]ṣōiθn
17.40 anat̰ca[x→θ]rąmam
17.42 išcaēc[i→a]stahe
17.44 amaide[x→]ṣōiθn
17.44 anat̰ca[x→θ]rąmam
17.47 zaitiv[i→ī]ṇdāt̰t
17.48 amaide[x→]ṣōiθn
17.48 anat̰ca[x→θ]rąmam
17.51 tąθrii[ā→a]uuaṇt
17.51 ŋraγnā[i→ī]baēuu
17.53 amaide[x→]ṣōiθn
17.53 anat̰ca[x→θ]rąmam
17.56 zdaiia[ṇ→n]taāsu
avesta.org 相違 7 節欠け []
17.18 råscaye[h→ng]ezãtha | 17.26 ezaitiv[i→î]ndâtte | 17.29 thaazem[→fšaonivãthvaavabarâniavimazdådâmabyôyath] | 17.35 ôputhrô[â→a]thvyân | 17.38 thaazem[→bandayenimairîmtûirîmfrangrasyânemutabas]narava | 17.42 haazemn[→ijanânimairîmtûirîmfrangrasyânempasnevar]aravah | 17.51 [→utaazemnijanânitãthryâvantemduždaênemuta]ahãxšt

### 第18
TITUS 相違 12 節なし []
18.7 stārəm[(c→yaθāahūva]ihārb
18.7 rəm(ci[h→riiōaθ]ārbār
18.7 (cihār[→atušaṣāt̰cīt̰hacāvaŋhə̄ušdazdāmanaŋhōš́iiaoθananąmaŋhə̄ušmazdāixṣaθrəmcāahurāiāyimdrigu]bār)a
18.7 cihārb[→iiōdadat̰vāst]ār)aṣ
18.7 hārbār[)→əmyaθāahūvairiiōaθāratušaṣāt̰cīt̰hacāvaŋhə̄ušdazdāmanaŋhōš́iiaoθananąmaŋhə̄ušmazdāixṣaθrəmcāahurāiāyimdrigubiiōdadat̰vāstārəmyaθāahūvairiiōaθāratušaṣāt̰cīt̰hacāvaŋhə̄ušdazdāmanaŋhōš́iiaoθananąmaŋhə̄ušmazdāixṣaθrəmcāahurāiāyimdrigubiiōdadat̰vāstārəm]aṣəmv
18.7 āiaṣəm[→aṣəmvohūvahištəmastīuštāastīuštāahmāihiiat̰aṣāivahištāiaṣəmaṣəmvohūvahištəmastīuštāastīuštāahmāihiiat̰aṣāivahištāiaṣəm]
18.8 amaide[→aṣəmvohū]aṣəmv
18.8 amaide[→aṣəmvohū]vacaa
18.8 amaide[→aṣəmvohū]baēṣa
18.8 amaide[→aṣəmvohū]mąθra
18.8 maidea[→ṣəmvohūa]iriia
18.8 amaide[→aṣəmvohū]yeŋ́hē
avesta.org 相違 1 節欠け []
18.7 ûvairyô[cihârbâr→]ašemvo

### 第19
TITUS 相違 6 節なし ['19.24']
19.1 ršhāha[m→c]apāir
19.42 zuštəm[…→]uštəm
19.54 əmyazā[i→ī]surun
19.64 əmyazā[i→ī]surun
19.92 [y→ā]at̰ast
19.96 θaoxtō[…→]ərəžu
avesta.org 相違 6 節欠け []
19.21 mkavaêm[→yavaêjimyavaêsumvasôxšathremyatiristapai]anyâiš | 19.37 mdahâke[→mthrizafanemthrikameredhemxšvašašîmhazan]mmahrk | 19.44 sâspôav[a→i]apanem | 19.48 aažišbi[v→ž]ivånga | 19.64 zâtanãm[→ca]yatcaa | 19.64 aheraya[→hvarenangacatemyazâisurunvatayasnaugremk]tåscây

### 第20
TITUS 相違 2 節なし []
20.1 uuaiie[n→m]i
20.2 uaṣīmc[ā→a]yazam
avesta.org 相違 1 節欠け []
20.2 avašîmc[â→a]yazama

### 第21
TITUS 相違 1 節なし []
21.1 afstra[vanaṇtəmstārəmmazdaδātəmaṣauuanəmaṣaheratūmyazamaideyazāivanaṇtəmamauuaṇtəmaoxtōnāmanəmbaēṣazəmpaitištātə̄eaǰastacazōiždištacaapaiiaṇtamahecaaŋrahemainiiə̄ušxrafstra(yakuduusibār)→]
avesta.org 相違 0 節欠け []

## 30. 補いの印（⟨ ⟩）の範囲の訂正（第5〜18、21）
結びの祈りで、底本が印刷している語と省いている語の境を見直した。第5・7・16・18・21は「ahmāi raēšca〜」に続けて hazaŋrəm の句も省いており、そのほかは hazaŋrəm の頭だけを印刷して ǰasa.mē の句を省いている。これに合わせて ⟨ ⟩ の範囲を直し、第1〜4回の原稿も作り直した。語そのものは変わっていない。第1〜4は底本の66・70・75頁を読み直し、直す必要がないことを確かめた。

## 31. 第15〜21の訳で不確かな箇所
- 第15：43〜48（名の列）、第16：2〜3、第17：54〜60の一部、第18：3〜7、第19：1〜8（山名）、12、42〜44、57〜63（罵りの叫び）、93 など。記事では〔訳不確か〕〔語義不確か〕を付けた。
- 今日の価値観と衝突する箇所：17.10〜11、17.54、17.57〜58、18.2、19.68。語調を和らげずに訳し、語釈か解説に位置づけを書いた。
- 英訳（ダルメステテール、SBE 23）を文意の確認に参照。日本語既訳は参照していない。

## 32. 投稿単位（ヤシュトの部、確定）
第1回＝1〜7／第2回＝8・9・10の0〜78節／第3回＝10の79〜146節・11・12／第4回＝13・14／第5回＝15〜21。5本。
