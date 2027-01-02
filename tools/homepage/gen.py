#!/usr/bin/env python3
"""Generate genre index + work body pages for GitHub Pages (docs/).
Mechanical conversion only: manuscripts are transformed, not interpreted.
"""
import csv, hashlib, html, json, os, re, shutil, struct, sys
from collections import Counter, defaultdict

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
REPO = _args[0] if _args else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ONLY = None
for _a in sys.argv[1:]:
    if _a.startswith("--only="):
        ONLY = set(_a.split("=", 1)[1].split(","))
NO_INDEX = "--no-index" in sys.argv
OUT = os.path.join(REPO, "docs")
RIGVEDA_LOCAL = os.path.expanduser("~/workspace/rigveda/publish")
GOATCOUNTER = '<script data-goatcounter="https://hacchake.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'

GENRE_RULES = [
    # 戯曲も形式ジャンルなので伝統ジャンルより優先（2026-12-20追加の戯曲候補46作等）。「伝奇」は中国説話のジャンル名でもあるので単独では入れない。
    ('戯曲', '戯曲|喜劇|悲劇|道徳劇|奇跡劇|典礼劇|影絵劇|雑劇|笑劇|史劇|歴史劇|寓話劇|風刺劇|舞踊劇|能楽|狂言記|演劇|劇作'),
    # 笑い話は形式ジャンルなので伝統ジャンルより優先（ホジャ・アルロット等）
    ('笑い話', '笑話|笑い話|冗談|滑稽|とんち|愚者譚|ほら話|機知|愉快な話|愉快な物語|jests|facetiae|facezie|merry tales|mery talys|gotham|ホジャ|ナスレッディン|アルロット|arlotto|スコッギン|scoggin|ジョー・ミラー|joe miller|ラーレの書|lalebuch|シルト市民|ティモネダ|timoneda|宴会荒らし|けちんぼ|ジュハ|アブー・ナワース|シ・カバヤン|アルダル|テナーリ|ビールバル|ゴーパール|ハーシェレ|インジリ|ベクタシ|ミュンヒハウゼン|munchausen|広笑府|笑林|雪濤諧史|諧鐸|禦眠楯|村談解頤|フィグリキ|figliki|諧謔|いたずら|民衆の笑い|トールテール|サッケッティ|trecentonovelle|デ・ペリエ|デュ・ファイユ|庭の集い|gartengesellschaft|floresta española|ボンデソン|リーマスおじさん|uncle remus|マカーマート|悪漢譚'),
    # 単独の「仏」は「仏語」に一致し、「瞑想」はデカルト／ヴォルネー等の題名にも現れるため入れない（2026-12-23、ヴォルネー『廃墟』が仏教に誤判定された）。
    ('仏教', '仏教|仏典|仏伝|仏陀|仏性|仏法|仏像|仏寺|仏塔|仏画|仏国|仏種|仏般|仏説|仏名|仏頂|仏心|経論|大蔵|菩薩|禅|密教|空海|瑜伽|唯識|中論|般若|法華|華厳|浄土|天台|真言|曼荼羅|金剛|理趣|起信|(?<!尼)僧|寺|釈迦|釈尊|阿弥陀|観音|観世音|地蔵|弥勒|龍樹|世親|無著|玄奘|鳩摩羅什|ダルマ|サンガ|涅槃|悟り|ヨーガ|yoga|buddh|sutra|tantra.*buddh|zen|和尚|国師|上人|法語|行状記|開基|往生伝|薬師如来|瑞応伝'),
    # 2026-12-26細分化: 旧「東アジア」から神道・修験を分離
    ('神道・修験', '神道|修験|山伏|神社|神宮|大祓|祓詞|祝詞|神祇|神代|天照|スサノオ|素戔嗚|大国主|伊勢|吉田兼倶|吉田兼見|平田篤胤|本居宣長|賀茂真淵|垂加|卜部|両部神道|唯一神道|神名|神号|牛頭天王|役行者|蔵王|熊野|英彦山|大峰|葛城|白山|shinto|shugen|出雲大社|神式'),
    # 2026-12-28新設: 神仏習合・密教儀礼・神道儀礼（単独「仏」「神」「寺」は使わない）
    ('神仏習合・日本宗教', '大師|弘法|吒枳尼|切紙|秘鈔|法流伝授|大嘗会|新嘗祭|託宣|中臣祓|三社|神国|須弥山|七福神|彦山|身延山|五嶽真形|宝鏡鈔|渓嵐拾葉|玄旨壇|素盞嗚|談義まいり|迷悟問答|塵滴問答|神儒|斥邪|切支丹|三業惑乱|釈氏|神明秘伝|みたまのたね|醮儀|祭典之事|口伝秘|封境弁|蟇目'),
    # 2027-01-01新設: 縁起・霊験・招福（寺社縁起・霊験譚・招福/吉祥譚。「縁起」は歴史・地誌・旅行から移した）
    ('縁起・霊験・招福', '縁起|霊験|勧進|本地垂迹|招福|長者譚|吉祥'),
    ('ヒンドゥー・インド', 'ヴェーダ|ウパニシャッド|プラーナ|ギーター|マハーバーラタ|ラーマーヤナ|ヒンドゥー|シヴァ|ヴィシュヌ|クリシュナ|ソーマ|インドラ|アグニ|サンスクリット|ブラーフマナ|アーラニヤカ|シャンカラ|ラーマーヌジャ|タントラ|カーリー|デーヴィー|リグ|アタルヴァ|サーンキヤ|ヴェーダーンタ|vedic|veda|upanishad|purana|gita|hindu|shiva|vishnu|krishna|sanskrit|スパンダ|ヴァスグプタ'),
    ('イスラム・スーフィー', 'イスラム|クルアーン|コーラン|スーフィー|ルーミー|イブン|アラビー|ガザーリー|マホメット|ムハンマド|アッラー|ペルシア|ニザーミー|アッタール|ハーフェズ|サアディー|ジャーミー|シャブスタリー|ファーラービー|スィーナー|ビールーニー|フワーリズミー|サドラー|islam|sufi|rumi|quran|persian|arabic'),
    ('ユダヤ・カバラ', 'ユダヤ|カバラ|セフェル|ゾーハル|タルムード|ミシュナー|トーラー|ヘブライ|イェツィラー|バーヒール|マイモニデス|jewish|kabbalah|hebrew|zohar|talmud|torah|ヘーハーロート|メルカヴァ|メルカバー'),
    ('キリスト教', 'キリスト|聖書|福音|教会|修道|神学|アウグスティヌス|トマス|ディオニュシオス|エックハルト|神秘主義|christian|bible|gospel|church|theology|マギの啓示'),
    ('ギリシア・ローマ', 'ギリシア|ギリシャ|プラトン|アリストテレス|プロクロス|ポルピュリオス|イアンブリコス|ヘルメス|ローマ|ラテン文学|ラテン詩|ピタゴラス|ソクラテス|ホメーロス|イリアス|オデュッセイア|greek|roman|plato|aristotle|hermes|latin|ホメロス|ヘーシオドス|ピュタゴラス|キケロ|イーリアス|神統記|ヒエロクレス|サッルスティオス|黄金の詩句|ユリアヌス'),
    # 2026-12-26細分化: 旧「東アジア」から分離
    ('道教・儒教', '道教|老子|荘子|儒教|孔子|孟子|荀子|易経|黄庭|内丹|張伯端|朱子|陽明|四書|五経|論語|tao|confuci|化書'),
    # 2026-12-26細分化: 旧「東アジア」から分離
    ('日本古典・民俗', '古事記|日本書紀|万葉|源氏|平家|風姿花伝|世阿弥|南方熊楠|柳田|折口|民俗|和歌|俳諧|連歌|歌学|国学|japan'),
    # 2026-12-26細分化: 旧「オカルト・秘教」から分離
    ('錬金術', '錬金|賢者の石|パラケルスス|paracelsus|philaleth|sendivogius|金属の|金属と|化学的真理|化学の新しい光|alchem|エメラルド・タブレット|emerald tablet|水石|金の子牛|黄金時代の復活|クレーマー|アルゼの書|楽園の板|唯一の真の道|スコットランドからの知らせ'),
    ('オカルト・秘教', '魔術|錬金|薔薇十字|フリーメイソン|神智学|オカルト|秘教|占星|タロット|アグリッパ|パラケルスス|フラッド|ジョン・ディー|ディー『|ウェイト|クロウリー|ブラヴァツキー|magic|occult|alchem|rosicrucian|theosoph|astrolog|tarot|hermetic|悪魔学|魔女|demonolog|witch|ジオマンシー|geomancy|エリファス|dion fortune|秘儀|黄金の夜明け|golden dawn|ハトホル|黄金の鷹|至高の学|Q\.B\.L|アデプト|イシス表|アウラ・ルキス|エウフラテス|エノク|アーリア人の知恵|イサゴーゲー|プシュケーの務め|メスカル|アルカイック・リヴァイヴァル|イミディアティズム|九百の命題|Florence Farr|Éliphas Lévi|Franz Bardon|Thomas Vaughan|Jane Lead|悪魔の|魔女裁判|cautio criminalis|フィチーノ|de vita libri tres'),
    # 2026-12-28新設: 占術・陰陽・暦（単独「暦」は複合語中心）
    ('占術・陰陽・暦', '暦林|辨卜|陰陽|夢寐|占術|占い|卜占|暦法|選日|ジオマンシー|占星術|夢占い|人相|家相|手相|風水|相法|太乙|六壬|コーデックス・ボルボニクス|codex borbonicus|トナルポワリ|年の束|新しい火'),
    ('エジプト・古代近東', 'エジプト|ピラミッド|死者の書|メソポタミア|シュメール|バビロン|ゾロアスター|アヴェスター|パフラヴィー|イラン|egypt|pyramid|zoroastr|avesta'),
    # 2026-12-26細分化: 旧「昔話・神話・伝説」を分割
    ('絵本・児童文学', '絵本・児童文学'),
    ('昔話', '民話|昔話|folk-?tales|fairy tales|妖精物語|おとぎ話|童話'),
    # 2026-12-26細分化: 旧「昔話・神話・伝説」を分割
    ('神話・伝説', '神話|伝説|サガ|saga|説話集|物語集|枠物語|寓話|fables|志怪|野談|逸話集|アナンシ|コヨーテ譚|英雄譚|武勲詩|騎士道|folk ?lore|妖精|因話|シャーマニズム|ヌエバ・エスパーニャ諸事物概史'),
    # 2026-12-28新設: 奇談・怪異
    ('奇談・怪異', '奇談|怪談|怪異|天狗|妖怪|幽霊|化物|異境|九相|奇譚'),
    # 2026-12-26細分化: 旧「その他」から分離
    ('哲学', '哲学|形而上|存在の本性|宇宙意識|不死|マクタガート|ウィリアム・ジェイムズ|デカルト|カント|スピノザ|ライプニッツ|ヒューム|バークリー|ショーペンハウアー|ニーチェ|キルケゴール|ベルクソン|ホワイトヘッド|ウィトゲンシュタイン|現象学|実存|倫理学|論理学|認識論|philosoph|metaphysic|ヴォルネー'),
    # 2026-12-26細分化: 旧「その他」から分離。「化学」単独は錬金術と紛れるため入れない
    ('科学・博物', '天文|暦学|暦法|博物|動物誌|植物誌|鉱物|医学|解剖|生理学|物理学|数学|幾何|算術|自然誌|ダーウィン|進化論|astronom|botan|zoolog|anatom|mathemat|geometr|natural history'),
    # 2026-12-26細分化: 旧「その他」から分離
    ('歴史・地誌・旅行', '歴史|年代記|地誌|風土記|旅行記|紀行|探検|航海記|名所|旧跡|略史|府志|県志|郡誌|来歴|chronicle|history of|travels|voyage|日記|雑記|愚童訓|治河記|敵討|伝記|家覚書|由来聞書|利兵衛伝|萱野三平伝|探査予備報告|アムール諸民族|北アジア先住民|suicide: its history'),
    # 2026-12-26細分化: 旧「その他」から分離
    # 2026-12-28新設: クリスマス物語（「降誕」単独は入れない）
    ('クリスマス物語', 'クリスマス|サンタクロース|christmas'),
    # 2026-12-28新設: 時候・時節の大分類（下のGENRE_GROUPS参照）
    # 2027-01-01: 題名に「正月」を含まない正月物（『初日影七福即生』『年始御礼帳』『十廻松』）が
    # その他／歴史に落ちたため、年始・歳旦・初日影・十廻松を追加（「七福」は広すぎるので入れない）
    ('正月・新年', '正月|元旦|元日|新年|年始|歳旦|歳暮|除夜|大晦日|初詣|門松|初日影|十廻松|new year|カレンダエ|kalendae|a semana – 188|de mensibus iv'),
    ('歳時・年中行事', '歳時|年中行事|夏小正|祭暦|歳華紀麗|月令歌|カレンダエ|kalendae|de mensibus'),
    ('時候・時節', '冬至|夏至|春分|秋分|立春|節分|七夕|彼岸|ハロウィン|イースター(?!島)|復活祭|ユール|ノウルーズ|花見|時候|時節'),
    ('文学・詩・物語', '詩集|叙事詩|抒情詩|歌集|小説|物語|ロマンス|sonnet|poems|poetry|novel|romance|鄭秀貞伝|マシャード・デ・アシス|a semana|マカリア王国|パインズ島|isle of pines|酔いどれの夜なべ仕事|lucubratio ebria'),
]
GENRES = [g for g, _ in GENRE_RULES] + ["その他"]

# ジャンルの大分類（2026-12-28新設）。ジャンルが増えたため、索引では
# 大分類の見出しの下にジャンルボタンを並べる。新しいジャンルを足したら
# 必ずどれか1つの大分類に入れること（「その他」は見出しなしで末尾）。
GENRE_GROUPS = [
    ("宗教・思想", ["仏教", "神道・修験", "神仏習合・日本宗教", "縁起・霊験・招福", "ヒンドゥー・インド",
                    "イスラム・スーフィー", "ユダヤ・カバラ", "キリスト教", "道教・儒教", "哲学"]),
    ("秘教・占術・錬金", ["錬金術", "オカルト・秘教", "占術・陰陽・暦"]),
    ("物語・文学", ["戯曲", "笑い話", "絵本・児童文学", "昔話", "神話・伝説",
                    "奇談・怪異", "文学・詩・物語"]),
    ("地域・文明", ["ギリシア・ローマ", "エジプト・古代近東", "日本古典・民俗"]),
    ("知識・記録", ["科学・博物", "歴史・地誌・旅行"]),
    ("時候・時節", ["クリスマス物語", "正月・新年", "歳時・年中行事", "時候・時節"]),
]

def genres_of(text):
    """一致した全ジャンルを返す（2026-12-28複数所属化）。無ければ「その他」単独。"""
    t = text.lower()
    # 台帳の登録バッチ名は作品自体の分類ではないので除く
    # （「伝説・昔話・笑話」一括登録の叙事詩・神話まで笑い話にしないため）
    for batch in ("伝説・昔話・笑話", "各国笑話集", "昔話・笑話系", "magic_pothos3723"):
        t = t.replace(batch, "")
    # 「クリスマス・新年候補」は登録バッチ名。クリスマスは残し、新年だけ外す
    # （クリスマス作品まで正月・新年ジャンルに入れないため、2026-12-28）。
    t = t.replace("クリスマス・新年", "クリスマス")
    t = re.sub(r"https?://\S+", "", t)
    gs = [g for g, pat in GENRE_RULES if re.search(pat, t, re.I)]
    return gs or ["その他"]

def genre_of(text):
    return genres_of(text)[0]

def work_genres(w):
    """作品の所属ジャンル（複数所属）。build_index.py と共通の判定材料。"""
    # aliases も判定材料に入れる（絵本・児童文学は aliases 欄に分類が入っている。
    # aliases_author / region は入れない: ペルシア経由でアヴェスターが
    # イスラム・スーフィーに入る等の副作用が出るため、2027-01-02監査）。
    return genres_of(" ".join([w.get("title_ja", ""), w.get("title_orig", ""),
                               w.get("aliases", ""), w.get("author", ""),
                               (w.get("note") or "")[:200]]))

# ---------------------------------------------------------------------------
# 関連作品カード（2026-12-28追加、ハーミー承認）
#
# 本文ページ末尾（</article> の直前、フッターの前）に
#   1. 同一作品の他の回（多回作品のみ。第1回〜最終回＋ダイジェスト、
#      現在の回はリンクにせず「（現在）」と明示）
#   2. 関連する作品 上位5作のカード
# を自動生成する。原稿から本文を再生成した直後に、生成済みHTMLへ
# マーカー付きセクションとして注入する方式なので、再実行しても
# セクションは置き換わるだけで重複しない（冪等）。
# `--related-only` を付けると原稿の再生成をせず、既存の本文ページへ
# 関連セクションだけを注入／更新する。
#
# 関連作品の選定ロジック（status=published の作品だけが候補。
# 未公開作品は決して出さない。リンク先はホームページ本文ページを
# 優先し、本文ページが無い作品だけ note URL へリンクする）:
#   同じ本の収録作（parent_id が同じ兄弟作、または親子） … +1000
#   同じ著者（author＋aliases_author の正規化キー一致。
#             未詳・不詳・匿名などの汎用名は著者として扱わない） … +500
#   ジャンル一致（work_genres の共通ジャンル1つにつき） … +40
#             （「その他」同士だけは弱い一致として +5）
#   地域一致（region 完全一致 +30、イギリス→ヨーロッパ等の
#             上位地域グループ一致 +20）
#   年代一致（era 完全一致、または江戸系同士） … +10
#   同点の場合は note 公開日が新しい順、次に題名順で決定的に並べる。
# ---------------------------------------------------------------------------

_RELATED_START = "<!-- related-works:start -->"
_RELATED_END = "<!-- related-works:end -->"

_RELATED_CSS = """
.related-works{margin-top:48px;border-top:2px solid #d9c8ee;padding-top:8px}
.related-works h2{font-size:22px;margin:12px 0 4px}
.related-works h3{font-size:17px;margin:20px 0 8px;color:#5b2a86}
.rel-parts{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px}
.rel-parts li{margin:0}
.rel-parts a,.rel-parts .rel-current{display:inline-block;padding:4px 14px;border:1px solid #5b2a86;border-radius:20px;font-size:15px}
.rel-parts .rel-current{background:#5b2a86;color:#fff;font-weight:bold}
.rel-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.rel-card{display:block;border:1px solid #ddd;border-radius:10px;padding:10px;color:#222;background:#fff}
.rel-card:hover{border-color:#5b2a86;text-decoration:none;box-shadow:0 2px 8px rgba(91,42,134,.15)}
.rel-card img{width:100%;height:110px;object-fit:cover;border-radius:6px;display:block;background:#eee}
.rel-thumb-none{display:block;width:100%;height:110px;border-radius:6px;background:linear-gradient(135deg,#efe7f7,#d9c8ee)}
.rel-title{display:block;font-weight:bold;margin-top:8px;line-height:1.5}
.rel-meta{display:block;color:#666;font-size:13px;margin-top:2px;line-height:1.5}
.rel-reason{display:inline-block;color:#5b2a86;background:#f3ecfb;border-radius:3px;padding:0 6px;font-size:12px;margin-top:6px}
"""

_GENERIC_AUTHORS = {"未詳", "不詳", "匿名", "失訳", "作者不詳", "撰者未詳",
                    "編者不明", "不明", "anonymous", "unknown", "佚名"}

def author_keys(w):
    """著者照合用キー集合。author と aliases_author を正規化する。

    括弧内の注記（（伝空海筆）等）を落とし、「/」「&」で共著を分け、
    「伝」接頭辞と「訳／編／撰／著」等の役割接尾辞を外すので、
    「鳩摩羅什訳」と別名「鳩摩羅什」、「伝空海」と「空海」が一致する。
    「・」はカタカナ名の一部（フロレンス・ファー等）なので分けない。
    未詳・不詳・匿名などの汎用名はキーにしない（別人同士を
    「同じ著者」にしないため）。1文字のキーも誤一致を避けて除く。
    """
    raw = [w.get("author") or ""]
    raw += re.split(r"[;；|]", w.get("aliases_author") or "")
    keys = set()
    for item in raw:
        item = re.sub(r"[（(][^）)]*[）)]", "", item)
        for part in re.split(r"[/／&]", item):
            part = part.strip().strip("　")
            part = re.sub(r"^伝[・\s]*", "", part)
            part = re.sub(r"(訳|編|撰|著|採録|記録|画|ほか)$", "", part).strip()
            if len(part) < 2:
                continue
            if part in _GENERIC_AUTHORS or re.search(r"未詳|不詳|匿名|失訳|不明", part):
                continue
            keys.add(re.sub(r"\s+", " ", part).lower())
    return keys

# region の表記ゆれを上位グループへ寄せる（完全一致より弱い加点用）
_REGION_GROUP = {
    "イギリス": "ヨーロッパ", "ドイツ": "ヨーロッパ", "フランス": "ヨーロッパ",
    "デンマーク": "ヨーロッパ", "ハンガリー": "ヨーロッパ",
    "オランダ": "ヨーロッパ", "スペイン": "ヨーロッパ",
    "ポーランド": "ロシア・東欧", "ウクライナ": "ロシア・東欧",
    "インド": "インド・南アジア", "中東": "中東・アラブ",
    "ブラジル": "アメリカ", "カナダ": "アメリカ",
}

def _natural_key(name):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", name)]

def ordered_body_pages(out_dir, work_id):
    """docs/works/<work_id>/*.html を読む順に並べたファイル名リスト。

    index → partN → その他（自然順）→ digest の順。
    リグ・ヴェーダだけは RIGVEDA_FILES の既知の回順を使う
    （part1〜3 が book2 より前に来るため、ファイル名順では並ばない）。
    """
    wdir = os.path.join(out_dir, "works", work_id)
    if not os.path.isdir(wdir):
        return []
    names = [f for f in os.listdir(wdir) if f.endswith(".html")]
    if work_id == "rigveda":
        order = {slug + ".html": i for i, (slug, _fn, _part) in enumerate(RIGVEDA_FILES)}
        return sorted(names, key=lambda f: (order.get(f, len(order)), _natural_key(f)))
    def _cat(fn):
        stem = fn[:-5]
        if stem == "index":
            return 0
        if re.fullmatch(r"part\d+", stem):
            return 1
        if stem == "digest":
            return 3
        return 2
    return sorted(names, key=lambda f: (_cat(f), _natural_key(f)))

def _part_label(work_id, filename, position):
    """他の回リストの表示名。position は1始まりの並び順。"""
    stem = filename[:-5]
    if work_id == "rigveda":
        for slug, _fn, part in RIGVEDA_FILES:
            if slug == stem:
                return part
    if stem == "digest":
        return "ダイジェスト"
    return f"第{position}回"

def select_related(work, published, genres_map, author_map, work_date, limit=5):
    """関連作品上位 limit 作を [(score, work, reasons)] で返す。

    候補は published（status=published）のみ。選定ロジックは
    この節冒頭のコメント参照。
    """
    wid = work["work_id"]
    my_genres = set(genres_map.get(wid, []))
    my_authors = author_map.get(wid, set())
    my_region = (work.get("region") or "").strip()
    my_era = (work.get("era") or "").strip()
    scored = []
    for other in published:
        oid = other["work_id"]
        if oid == wid:
            continue
        score = 0
        reasons = []
        parent = (work.get("parent_id") or "").strip()
        o_parent = (other.get("parent_id") or "").strip()
        if (parent and parent == o_parent) or parent == oid or o_parent == wid:
            score += 1000
            reasons.append("同じ本の収録作")
        if my_authors and (my_authors & author_map.get(oid, set())):
            score += 500
            reasons.append("同じ著者")
        shared = my_genres & set(genres_map.get(oid, []))
        for g in sorted(shared):
            score += 5 if g == "その他" else 40
        strong = [g for g in sorted(shared) if g != "その他"]
        if strong:
            reasons.append("同じジャンル（" + "・".join(strong) + "）")
        o_region = (other.get("region") or "").strip()
        if my_region and o_region:
            if my_region == o_region:
                score += 30
                reasons.append(f"同じ地域（{my_region}）")
            elif _REGION_GROUP.get(my_region, my_region) == _REGION_GROUP.get(o_region, o_region):
                score += 20
                reasons.append(f"近い地域（{o_region}）")
        o_era = (other.get("era") or "").strip()
        if my_era and o_era and (my_era == o_era
                                 or (my_era.startswith("江戸") and o_era.startswith("江戸"))):
            score += 10
        if score > 0:
            scored.append((score, other, reasons))
    # 同点は新しい公開順 → 題名順 → work_id 順（決定的に）
    scored.sort(key=lambda x: (x[1].get("title_ja", ""), x[1]["work_id"]))
    scored.sort(key=lambda x: work_date.get(x[1]["work_id"], ""), reverse=True)
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:limit]

def related_section_html(work, current_file, pages, related, first_page,
                         note_url_map, header_images):
    """1ページ分の関連作品セクションHTML（マーカー付き）。"""
    wid = work["work_id"]
    parts = []
    if len(pages) > 1:
        items = []
        position = 0
        for fn in pages:
            if fn[:-5] != "digest":
                position += 1
            label = _part_label(wid, fn, position)
            if fn == current_file:
                items.append(f'<li><span class="rel-current" aria-current="page">'
                             f'{esc(label)}（現在）</span></li>')
            else:
                items.append(f'<li><a href="{esc(fn)}">{esc(label)}</a></li>')
        parts.append(f'<h3>この作品の他の回（全{len(pages)}ページ）</h3>'
                     f'<ol class="rel-parts">{"".join(items)}</ol>')
    cards = []
    for _score, other, reasons in related:
        oid = other["work_id"]
        if first_page.get(oid):
            href = f"../{oid}/{first_page[oid]}"
            note_mark = ""
        elif note_url_map.get(oid):
            href = note_url_map[oid]
            note_mark = "（note）"
        else:
            continue
        hdr = header_images.get(oid) or {}
        if hdr.get("file"):
            thumb = (f'<img src="../../assets/headers/{esc(hdr["file"])}" '
                     f'alt="" loading="lazy">')
        else:
            thumb = '<span class="rel-thumb-none" aria-hidden="true"></span>'
        meta_bits = [b for b in [(other.get("author") or "").strip(),
                                 "・".join(work_genres(other)),
                                 (other.get("region") or "").strip(),
                                 (other.get("era") or "").strip()] if b]
        reason = "／".join(reasons[:3])
        cards.append(
            f'<a class="rel-card" href="{esc(href)}">{thumb}'
            f'<span class="rel-title">{esc(other.get("title_ja", ""))}{note_mark}</span>'
            f'<span class="rel-meta">{esc("｜".join(meta_bits))}</span>'
            + (f'<span class="rel-reason">{esc(reason)}</span>' if reason else "")
            + "</a>")
    if cards:
        parts.append(f'<h3>関連する作品</h3><div class="rel-grid">{"".join(cards)}</div>')
    if not parts:
        return ""
    return (f"{_RELATED_START}\n"
            f'<section class="related-works" aria-label="関連作品">'
            f"<style>{_RELATED_CSS}</style><h2>関連作品</h2>"
            + "".join(parts)
            + f"</section>\n{_RELATED_END}")

def inject_related_sections(works, arts, header_images, out_dir=None, only=None):
    """公開作品の全本文ページ末尾へ関連作品セクションを注入する。

    既存セクションがあれば置き換える（冪等）。未公開作品のページには
    触れない。only 指定時はその作品のページだけ更新する
    （関連の選定自体は全公開作品を候補にする）。
    戻り値: {"related_pages": 注入したページ数, "related_changed": 変更数}
    """
    out_dir = out_dir or OUT
    published = [w for w in works if w["status"] == "published"]
    genres_map = {w["work_id"]: work_genres(w) for w in published}
    author_map = {w["work_id"]: author_keys(w) for w in published}
    work_date = {}
    note_url_map = {}
    for a in sorted(arts, key=lambda a: a.get("published_at") or ""):
        if a.get("url") and a["work_id"] not in note_url_map:
            note_url_map[a["work_id"]] = a["url"]
        if (a.get("published_at") or "") > work_date.get(a["work_id"], ""):
            work_date[a["work_id"]] = a["published_at"]
    pages_map = {w["work_id"]: ordered_body_pages(out_dir, w["work_id"])
                 for w in published}
    first_page = {wid: (pages[0] if pages else None)
                  for wid, pages in pages_map.items()}
    stats = {"related_pages": 0, "related_changed": 0}
    for w in published:
        wid = w["work_id"]
        if only and wid not in only:
            continue
        pages = pages_map[wid]
        if not pages:
            continue
        related = select_related(w, published, genres_map, author_map, work_date)
        for fn in pages:
            section = related_section_html(w, fn, pages, related, first_page,
                                           note_url_map, header_images)
            if not section:
                continue
            path = os.path.join(out_dir, "works", wid, fn)
            text = open(path, encoding="utf-8").read()
            if _RELATED_START in text and _RELATED_END in text:
                new = re.sub(re.escape(_RELATED_START) + r".*?" + re.escape(_RELATED_END),
                             lambda _m: section, text, count=1, flags=re.S)
            elif "</article>" in text:
                new = text.replace("</article>", section + "\n</article>", 1)
            elif "<footer" in text:
                new = text.replace("<footer", section + "\n<footer", 1)
            elif "</body>" in text:
                new = text.replace("</body>", section + "\n</body>", 1)
            else:
                new = text + "\n" + section
            stats["related_pages"] += 1
            if new != text:
                open(path, "w", encoding="utf-8").write(new)
                stats["related_changed"] += 1
    return stats

def esc(s):
    return html.escape(s, quote=False)

def inline(s):
    s = esc(s)
    # Figure embeds: render as an image with its caption (alt) below it.
    # The image file must sit beside the generated page (docs/works/<id>/).
    # Local figure files are copied to docs/works/<id>/images/ by main(),
    # so a bare manuscript-relative src must gain the images/ prefix
    # (2027-01-01: paracelsus-astronomia-magna md images would 404).
    def _img_repl(m):
        src = m.group(2)
        if not re.match(r"(https?://|/|\.\./|images/)", src):
            src = "images/" + src
        return (f'<img src="{src}" alt="{m.group(1)}" loading="lazy" '
                f'style="max-width:100%"><br><span class="meta">{m.group(1)}</span>')
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", _img_repl, s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

# Block classes: orig (原典) / ja (日本語訳) / en (英語訳・英語原文) / kana / comment / other
LABEL_CLASS = [
    (r"^【(英訳|英語訳|英語原文|原文\s*[（(]英[語訳][）)])】\s*(.*)$", "en"),
    (r"^【(原文|原典)(?:\s*[（(][^）)]*[）)])?】\s*(.*)$", "orig"),
    (r"^【(音韻|読み|カナ)[^】]*】\s*(.*)$", "kana"),
    (r"^【(翻刻原文|翻刻|書き下し文|書き下し)】\s*(.*)$", "orig"),
    (r"^【(日本語訳|逐語訳|現代語訳|訳文)】\s*(.*)$", "ja"),
    (r"^【(語釈・解説|語釈|解説|補足|現代的解説)】\s*(.*)$", "comment"),
    (r"^(?:[-*]\s*)?\*\*(語釈・解説|語釈|解説|補足|現代的解説)[:：]?\*\*\s*[:：]?\s*(.*)$", "comment"),
    (r"^(?:[-*]\s*)?(語釈・解説|語釈|解説|補足|現代的解説)\s*[:：]\s*(.+)$", "comment"),
    (r"^(?:[-*]\s*)?(語釈・解説|語釈|解説|補足|現代的解説)\s*[:：]?\s*$", "comment"),
    (r"^(?:[-*]\s*)?\*\*(英訳|英語訳|英語原文|原文\s*[（(]英[語訳][）)])[:：]?\*\*\s*[:：]?\s*(.*)$", "en"),
    (r"^(?:[-*]\s*)?\*\*(原文|原典)(?:\s*[（(][^）)]*[）)])?[:：]?\*\*\s*[:：]?\s*(.*)$", "orig"),
    (r"^(?:[-*]\s*)?\*\*(音韻|読み|カナ)[^:*：]*[:：]?\*\*\s*[:：]?\s*(.*)$", "kana"),
    (r"^(?:[-*]\s*)?\*\*(翻刻原文|翻刻|書き下し文|書き下し)[:：]?\*\*\s*[:：]?\s*(.*)$", "orig"),
    (r"^(?:[-*]\s*)?\*\*(日本語訳|逐語訳|現代語訳|訳文|訳)[:：]?\*\*\s*[:：]?\s*(.*)$", "ja"),
    (r"^(?:[-*]\s*)?(英訳|英語訳|英語原文|原文\s*[（(]英[語訳][）)])\s*[:：]\s*(.+)$", "en"),
    (r"^(?:[-*]\s*)?(原文|原典)(?:\s*[（(][^）)]*[）)])?\s*[:：]\s*(.+)$", "orig"),
    (r"^(?:[-*]\s*)?(音韻|読み|カナ)(?:\s*\(カナ\))?\s*[:：]\s*(.+)$", "kana"),
    (r"^(?:[-*]\s*)?(翻刻原文|翻刻|書き下し文|書き下し)(?:\s*[（(][^）)]*[）)])?\s*[:：]\s*(.+)$", "orig"),
    (r"^(?:[-*]\s*)?(日本語訳|逐語訳|現代語訳|訳文)(?:\s*[（(][^）)]*[）)])?\s*[:：]\s*(.+)$", "ja"),
    (r"^(?:[-*]\s*)?(英訳|英語訳|英語原文|原文\s*[（(]英[語訳][）)])\s*[:：]?\s*[:：]?\s*$", "en"),
    (r"^(?:[-*]\s*)?(原文|原典)(?:\s*[（(][^）)]*[）)])?\s*[:：]?\s*$", "orig"),
    (r"^(?:[-*]\s*)?(音韻|読み|カナ)(?:\s*\(カナ\))?\s*[:：]?\s*$", "kana"),
    (r"^(?:[-*]\s*)?(翻刻原文|翻刻|書き下し文|書き下し)(?:\s*[（(][^）)]*[）)])?\s*[:：]?\s*[:：]?\s*$", "orig"),
    (r"^(?:[-*]\s*)?(日本語訳|逐語訳|現代語訳|訳文)(?:\s*[（(][^）)]*[）)])?\s*[:：]?\s*[:：]?\s*$", "ja"),
]

def _is_english_dominant(text):
    """True when a block is mostly Latin letters with little Japanese.
    Used for unqualified 原文 headings whose base text is an English
    translation (e.g. Nasreddin Khoja from Barnham 1923)."""
    latin = len(re.findall(r"[A-Za-z]", text))
    japanese = len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff]", text))
    if not (latin >= 40 and latin > japanese * 4):
        return False
    # Require English function words so IAST / other romanised originals
    # (Sanskrit, Pali, Twi in Latin script) stay classified as orig.
    words = re.findall(r"[a-z']+", text.lower())
    stop = {"the", "and", "of", "to", "was", "he", "she", "it", "in", "a",
            "an", "that", "had", "with", "for", "you", "his", "her", "they",
            "said", "when", "then", "but", "not", "on", "at", "by", "from"}
    strong = {"the", "and", "of", "to", "was", "that", "with", "for",
              "said", "when", "then", "but", "from", "had", "his", "her",
              "they", "you", "not", "were", "are", "have", "this"}
    return (sum(1 for w in words if w in stop) >= 3
            and len(set(words) & strong) >= 2)

def md_to_blocks(text, figure_files=None):
    """Return list of (cls, html) blocks. cls: orig/ja/en/kana/comment/other/heading"""
    # Strip HTML comments: manuscripts carry work memos in them
    # (作業メモ（note本文には含めない） etc.) that must not reach the page.
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = text.splitlines()
    blocks = []
    i = 0
    in_comment = False
    pending = None  # class for following plain paragraphs (label-only lines)
    unit_stage = 0  # 段落/発話 unit: 1=next plain para is transcription/original, 2=next is modern translation
    _fig_queue = list(figure_files or [])  # captions without file: get figures in order
    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if not s:
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            title = m.group(2).strip()
            in_comment = title.startswith("解説")
            if re.match(r"^(?:[-*]\s*)?(英訳|英語訳|英語原文|原文\s*[（(]英[語訳][）)])", title):
                pending = "en"
            elif re.match(r"^(?:[-*]\s*)?(原文|原典)", title):
                # Qualified headings (原文（トウィ語）etc.) are the original;
                # unqualified 原文 is English when the following text is.
                if re.search(r"[（(][^）)]+[）)]", title):
                    pending = "orig"
                else:
                    lookahead = []
                    j = i + 1
                    while j < len(lines) and len("".join(lookahead)) < 2000:
                        if re.match(r"^#{1,4}\s", lines[j].strip()):
                            break
                        lookahead.append(lines[j])
                        j += 1
                    pending = "en" if _is_english_dominant("".join(lookahead)) else "orig"
            elif re.match(r"^(?:[-*]\s*)?(音韻|読み|カナ)", title):
                pending = "kana"
            elif re.match(r"^(?:[-*]\s*)?(翻刻原文|翻刻|書き下し文|書き下し)", title):
                pending = "orig"
            elif re.match(r"^(?:[-*]\s*)?(日本語訳|逐語訳|現代語訳|訳文)", title):
                pending = "ja"
            else:
                pending = None
            if re.match(r"^(段落|発話)\s*\d+", title):
                unit_stage = 1
            elif not in_comment:
                unit_stage = 0
            else:
                unit_stage = 0
            sec = pending or ("comment" if in_comment else "other")
            blocks.append(("heading", f'<h{min(lvl+1,4)} class="blk heading sec-{sec}">{inline(title)}</h{min(lvl+1,4)}>'))
            i += 1
            continue
        if re.match(r"^-{3,}$", s):
            blocks.append(("other", "<hr>"))
            i += 1
            continue
        # label lines
        matched = False
        for pat, cls in LABEL_CLASS:
            m = re.match(pat, s)
            if m:
                rest = m.group(2).strip() if m.lastindex and m.lastindex >= 2 else ""
                label = m.group(1)
                if cls == "orig" and rest and _is_english_dominant(rest):
                    cls = "en"
                if cls == "orig" and not rest and not re.search(r"[（(][^）)]+[）)]", label):
                    look = []
                    j = i + 1
                    while j < len(lines) and len("".join(look)) < 2000:
                        if re.match(r"^#{1,4}\s", lines[j].strip()):
                            break
                        if look and not lines[j].strip():
                            break
                        look.append(lines[j]); j += 1
                    if _is_english_dominant("".join(look)):
                        cls = "en"
                if rest:
                    blocks.append((cls, f'<p class="blk {cls}"><span class="lab">{esc(label)}</span>{inline(rest)}</p>'))
                    pending = None
                    if cls in ("orig", "en"):
                        unit_stage = 2 if unit_stage else unit_stage
                    elif cls == "ja":
                        unit_stage = 0
                else:
                    pending = cls
                matched = True
                break
        if matched:
            i += 1
            continue
        # list item
        if re.match(r"^[-*]\s+", s):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i].strip()))
                i += 1
            cls = pending or ("comment" if in_comment else "other")
            lis = "".join(f"<li>{inline(x)}</li>" for x in items)
            blocks.append((cls, f'<ul class="blk {cls}">{lis}</ul>'))
            continue
        # plain paragraph (gather until blank)
        para = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^#{1,4}\s", lines[i].strip()) \
                and not re.match(r"^-{3,}$", lines[i].strip()) \
                and not any(re.match(p, lines[i].strip()) for p, _ in LABEL_CLASS):
            para.append(lines[i].strip())
            i += 1
        # Figure caption line: （図版：キャプション｜file: xxx.jpg）
        # Render the image (copied to docs/works/<id>/images/ by main)
        # above its caption. Without this the figures silently vanish
        # and only the caption text remains (2026-12-26 鎮宅霊符32点欠落).
        # Gemini原稿はキャプション直後に「（図版出典候補：…）」行が
        # 空行なしで続くことがある（2026-12-29）。候補行は作業メモなので
        # ホームページでは出さず、キャプション単独段落として画像化する。
        if len(para) > 1 and all(re.match(r"^[（(]図版出典候補[:：]", x) for x in para[1:]):
            para = para[:1]
        # キャプション行が空行なしで連続する場合も各行を画像化する（2026-12-29）
        if len(para) > 1 and all(re.match(r"^[（(]図版[:：].*[）)]$", x) for x in para):
            for _capline in para:
                _fm = re.match(r"^[（(]図版[:：](.*?)[）)]$", _capline)
                _cap = _fm.group(1).strip()
                _filem = re.search(r"[｜|]\s*file:\s*([^\s｜|）)]+)", _cap)
                if _filem:
                    _fname = os.path.basename(_filem.group(1))
                    if _fname in _fig_queue:
                        _fig_queue.remove(_fname)
                    _disp = re.sub(r"\s*[｜|]\s*file:\s*[^\s｜|）)]+", "", _cap).strip()
                    blocks.append(("other",
                        f'<figure class="body-figure"><img src="images/{esc(_fname)}" '
                        f'alt="{esc(_disp)}" loading="lazy" style="max-width:100%">'
                        f'<figcaption class="meta">（図版：{esc(_disp)}）</figcaption></figure>'))
            continue
        if len(para) == 1 and re.match(r"^[（(]図版出典候補[:：]", para[0]):
            continue
        if len(para) == 1:
            fm = re.match(r"^[（(]図版[:：](.*?)[）)]$", para[0])
            if fm:
                cap = fm.group(1).strip()
                filem = re.search(r"[｜|]\s*file:\s*([^\s｜|）)]+)", cap) or \
                    re.search(r"画像ファイル\s*[:：]?\s*([^\s）)]+)", cap)
                if not filem and _fig_queue:
                    # Antigravity captions often omit the filename; assign
                    # the work's figure files in order (2026-12-27).
                    fname = _fig_queue.pop(0)
                    blocks.append(("other",
                        f'<figure class="body-figure"><img src="images/{esc(fname)}" '
                        f'alt="{esc(cap)}" loading="lazy" style="max-width:100%">'
                        f'<figcaption class="meta">（図版：{esc(cap)}）</figcaption></figure>'))
                    continue
                if filem:
                    fname = os.path.basename(filem.group(1))
                    if fname in _fig_queue:
                        _fig_queue.remove(fname)
                    cap_disp = re.sub(r"\s*[｜|]\s*file:\s*[^\s｜|）)]+", "", cap)
                    cap_disp = re.sub(r"\s*画像ファイル\s*[:：]?\s*[^\s）)]+", "", cap_disp).strip()
                    blocks.append(("other",
                        f'<figure class="body-figure"><img src="images/{esc(fname)}" '
                        f'alt="{esc(cap_disp)}" loading="lazy" style="max-width:100%">'
                        f'<figcaption class="meta">（図版：{esc(cap_disp)}）</figcaption></figure>'))
                    continue
        if pending:
            cls = pending
        elif unit_stage == 1 and not re.match(r"^[（(]図版", para[0]):
            cls = "en" if _is_english_dominant(" ".join(para)) else "orig"
            unit_stage = 2
        elif unit_stage == 2 and not re.match(r"^[（(]図版", para[0]):
            cls = "ja"
            unit_stage = 0
        else:
            cls = "comment" if in_comment else "other"
        blocks.append((cls, f'<p class="blk {cls}">{"<br>".join(inline(x) for x in para)}</p>'))
    return blocks

CSS = """
body{font-family:sans-serif;max-width:900px;margin:auto;padding:20px;line-height:1.8;color:#222}
a{color:#5b2a86;text-decoration:none}a:hover{text-decoration:underline}
.meta{color:#666;font-size:14px}.lab{display:inline-block;font-size:12px;color:#fff;background:#5b2a86;
border-radius:3px;padding:0 6px;margin-right:8px;vertical-align:2px}
.blk.orig{color:#333}.blk.en{color:#333}.blk.kana{color:#777;font-size:15px}.blk.ja{font-size:17px}
.blk.comment{background:#f7f3fc;border-left:3px solid #b79ce0;padding:8px 14px}
.controls{position:sticky;top:0;background:#fff;padding:10px 0;border-bottom:1px solid #ddd;z-index:5}
.controls button{font-size:15px;padding:6px 14px;margin-right:8px;border:1px solid #5b2a86;
background:#fff;color:#5b2a86;border-radius:20px;cursor:pointer}
.controls button.on{background:#5b2a86;color:#fff}
body[data-mode=ja] .blk.orig,body[data-mode=ja] .blk.en,body[data-mode=ja] .blk.kana,
body[data-mode=ja] .blk.heading.sec-orig,body[data-mode=ja] .blk.heading.sec-en,
body[data-mode=ja] .blk.heading.sec-kana{display:none}
body[data-mode=jaonly] .blk.orig,body[data-mode=jaonly] .blk.en,body[data-mode=jaonly] .blk.kana,
body[data-mode=jaonly] .blk.comment,body[data-mode=jaonly] .blk.heading.sec-orig,
body[data-mode=jaonly] .blk.heading.sec-en,body[data-mode=jaonly] .blk.heading.sec-kana,
body[data-mode=jaonly] .blk.heading.sec-comment{display:none}
body[data-mode=en] .blk.orig,body[data-mode=en] .blk.ja,body[data-mode=en] .blk.kana,
body[data-mode=en] .blk.comment,body[data-mode=en] .blk.heading.sec-orig,
body[data-mode=en] .blk.heading.sec-ja,body[data-mode=en] .blk.heading.sec-kana,
body[data-mode=en] .blk.heading.sec-comment{display:none}
body[data-mode=orig] .blk.ja,body[data-mode=orig] .blk.en,body[data-mode=orig] .blk.comment,
body[data-mode=orig] .blk.heading.sec-ja,body[data-mode=orig] .blk.heading.sec-en,
body[data-mode=orig] .blk.heading.sec-comment{display:none}
footer{margin-top:40px;color:#666;font-size:14px;border-top:1px solid #ddd;padding-top:16px}
"""

JS = """
function setMode(m){if(m==='trans')m='ja';
if(!document.querySelector('.controls button[data-mode="'+m+'"]'))m='parallel';
document.body.dataset.mode=m;
document.querySelectorAll('.controls button').forEach(function(b){
b.classList.toggle('on',b.dataset.mode===m);});
try{localStorage.setItem('viewMode',m);}catch(e){}}
document.addEventListener('DOMContentLoaded',function(){
var m='parallel';try{m=localStorage.getItem('viewMode')||'parallel';}catch(e){}
setMode(m);});

document.addEventListener('DOMContentLoaded',function(){try{
var h=document.querySelector('h1');var title=h?h.textContent.trim():document.title;
var url=location.pathname;var i=url.indexOf('/works/');if(i>=0)url=url.slice(i+1);
var list=[];try{list=JSON.parse(localStorage.getItem('recentWorks')||'[]');}catch(e){}
list=list.filter(function(x){return x&&x.url!==url;});
list.unshift({title:title,url:url,at:Date.now()});
localStorage.setItem('recentWorks',JSON.stringify(list.slice(0,20)));
}catch(e){}});
"""


TTS_JS = """
let ttsSpeakers={},ttsPlaying=false,ttsStop=false,ttsCtx=null,ttsSource=null;
async function ttsLoad(voice){
 const key=(voice==='torano')?'torano':'chibi-tts';
 if(ttsSpeakers[key])return ttsSpeakers[key];
 const m=await import('https://cdn.jsdelivr.net/npm/chibi-runtime@0.2.0/js/tts.mjs');
 if(key==='torano'){
  // torano: tlano/chibi-tts-torano (Apache-2.0) を int4 GGUF に変換したもの。詳細は models/README.md
  const buf=await (await fetch(new URL('../../models/chibi-tts-torano-int4.gguf',location.href))).arrayBuffer();
  const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',buf))).map(function(b){return b.toString(16).padStart(2,'0');}).join('');
  if(hash!=='5f86f2dc53b9ebe163b2ae590744608e18d3f6c9314e8fb6df25cd95285cc81b')throw new Error('torano model hash mismatch');
  ttsSpeakers[key]=await m.load(new Uint8Array(buf));
 }else{
  ttsSpeakers[key]=await m.load('chibi-tts');
 }
 return ttsSpeakers[key];
}
function ttsTexts(fromEl){
 let els=Array.from(document.querySelectorAll('.blk.ja, .blk.comment, .blk.other')).filter(function(el){return getComputedStyle(el).display!=='none';});
 if(fromEl)els=els.filter(function(el){return !!(fromEl.compareDocumentPosition(el)&Node.DOCUMENT_POSITION_FOLLOWING);});
 const out=[];
 if(fromEl&&fromEl.dataset.ttsTitle)out.push(fromEl.dataset.ttsTitle);
 els.forEach(function(el){
   const t=el.innerText.replace(/^\s*(逐語訳|現代語訳|日本語訳|解説|語釈・解説)\s*/,'').trim();
   if(t && /[\u3040-\u30ff\u4e00-\u9fff]/.test(t)) out.push(t);
 });
 return out;
}
async function ttsPlay(fromEl){
 const btn=document.getElementById('tts-play'),st=document.getElementById('tts-status');
 if(ttsPlaying)return;
 ttsPlaying=true;ttsStop=false;btn.disabled=true;
 try{
  st.textContent='音声モデルを読み込み中（初回のみ約10MB）…';
  if(!ttsCtx)ttsCtx=new (window.AudioContext||window.webkitAudioContext)();
  await ttsCtx.resume();
  const texts=ttsTexts(fromEl);
  for(let i=0;i<texts.length && !ttsStop;i++){
   st.textContent='音読中 '+(i+1)+' / '+texts.length;
   const parts=texts[i].split(/(?<=[。！？])/).filter(function(x){return x.trim();});
   for(const part of parts){
    if(ttsStop)break;
    const v=(document.getElementById('tts-voice')||{}).value||'yamato';
    const spd=parseFloat((document.getElementById('tts-speed')||{}).value||'1')||1;
    const sp=await ttsLoad(v);
    if(ttsStop)break;
    const r=sp.speak(part,{voice:v,speed:spd});
    const buf=ttsCtx.createBuffer(1,r.audio.length,r.sampleRate);
    buf.copyToChannel(r.audio,0);
    await new Promise(function(res){
      ttsSource=ttsCtx.createBufferSource();ttsSource.buffer=buf;
      ttsSource.connect(ttsCtx.destination);ttsSource.onended=res;ttsSource.start();
    });
   }
  }
  st.textContent=ttsStop?'停止しました':'音読完了';
 }catch(e){st.textContent='音読エラー: '+e.message;}
 ttsPlaying=false;btn.disabled=false;
}
function ttsHalt(){ttsStop=true;if(ttsSource){try{ttsSource.stop();}catch(e){}}}
function ttsPlayFrom(h){if(ttsPlaying){ttsHalt();var n=0;var iv=setInterval(function(){if(!ttsPlaying||++n>50){clearInterval(iv);if(!ttsPlaying)ttsPlay(h);}},100);}else ttsPlay(h);}
document.addEventListener('DOMContentLoaded',function(){
 var sel=document.getElementById('tts-voice');if(!sel)return;
 try{var v=localStorage.getItem('ttsVoice');if(v==='mio'||v==='yamato'||v==='torano')sel.value=v;}catch(e){}
 sel.addEventListener('change',function(){try{localStorage.setItem('ttsVoice',sel.value);}catch(e){}});
 var spd=document.getElementById('tts-speed');if(!spd)return;
 try{var sv=localStorage.getItem('ttsSpeed');if(['0.8','1','1.25','1.5','2'].indexOf(sv)>=0)spd.value=sv;}catch(e){}
 spd.addEventListener('change',function(){try{localStorage.setItem('ttsSpeed',spd.value);}catch(e){}});
 document.querySelectorAll('h2.blk.heading.sec-other, h3.blk.heading.sec-other').forEach(function(h){
  h.dataset.ttsTitle=h.innerText.trim();
  var b=document.createElement('button');
  b.textContent='ここから音読';b.className='tts-from';
  b.style.cssText='font-size:13px;padding:2px 10px;margin-left:10px;border:1px solid #5b2a86;background:#fff;color:#5b2a86;border-radius:20px;cursor:pointer;vertical-align:middle';
  b.addEventListener('click',function(){ttsPlayFrom(h);});
  h.appendChild(b);
 });
});
"""

def load_header_images():
    """Header image manifest: docs/assets/header-images.json
    {work_id: {file, caption, credit, license, source_url}}.
    Images live in docs/assets/headers/. Only published works are
    rendered, so unpublished entries never reach a page."""
    path = os.path.join(OUT, "assets", "header-images.json")
    if os.path.exists(path):
        try:
            return json.load(open(path, encoding="utf-8"))
        except Exception:
            return {}
    return {}

def _file_md5(path):
    try:
        with open(path, "rb") as fh:
            return hashlib.md5(fh.read()).hexdigest()
    except OSError:
        return None

def _image_size(path):
    """(width, height) for JPEG/PNG/GIF/WebP from the file header, else None."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(65536)
    except OSError:
        return None
    if head[:8] == b"\x89PNG\r\n\x1a\n" and len(head) >= 24:
        return struct.unpack(">II", head[16:24])
    if head[:6] in (b"GIF87a", b"GIF89a") and len(head) >= 10:
        return struct.unpack("<HH", head[6:10])
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP" and len(head) >= 30:
        if head[12:16] == b"VP8X":
            return (1 + int.from_bytes(head[24:27], "little"),
                    1 + int.from_bytes(head[27:30], "little"))
        return None
    if head[:2] == b"\xff\xd8":  # JPEG: scan segments for a start-of-frame
        i = 2
        while i + 9 < len(head):
            if head[i] != 0xFF:
                i += 1
                continue
            marker = head[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", head[i + 5:i + 9])
                return (width, height)
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            seg_len = struct.unpack(">H", head[i + 2:i + 4])[0]
            if seg_len < 2:
                return None
            i += 2 + seg_len
    return None

def _norm_caption(text):
    text = html.unescape(text or "")
    text = re.sub(r"^（図版[:：]", "", text)
    text = re.sub(r"[）)]$", "", text)
    return re.sub(r"[\s「」『』（）()・、。，．:：|｜/／\-—–_]+", "", text)

def _caption_dice(a, b):
    grams_a = {a[i:i + 2] for i in range(len(a) - 1)}
    grams_b = {b[i:i + 2] for i in range(len(b) - 1)}
    if not grams_a or not grams_b:
        return 0.0
    return 2 * len(grams_a & grams_b) / (len(grams_a) + len(grams_b))

def header_is_opening_duplicate(entry, body_html, body_dir):
    """True when the header picture is already the page's first body figure.

    Headers are often taken from a work's first figure (cover, title page,
    opening illustration), and page_html would then show the same picture
    twice at the top: once as header-image, once as the body figure
    (2026-12-27, 『マギの啓示』: header was a differently cropped copy of
    note's opening figure, so the two also looked different). Suppress the
    header figure in that case; the body figure stays in context and the
    header file still serves as the index thumbnail.

    Duplicate means either byte-identical files, or near-identical
    captions (bigram Dice >= 0.85) AND matching aspect ratio (within 2%).
    Caption alone is not enough: ポッジョ's header and opening figure share
    the caption 「ポッジョ・ブラッチョリーニの肖像」 but are different
    portraits, and their aspect ratios differ. Only the FIRST body figure
    counts; the same picture reappearing later in the body is the
    manuscript's own placement, not an opening duplication.
    """
    if not entry or not body_dir:
        return False
    m = re.search(r'<figure class="body-figure"><img src="([^"]+)" alt="([^"]*)"',
                  body_html)
    if not m:
        return False
    header_path = os.path.join(OUT, "assets", "headers", entry["file"])
    body_path = os.path.normpath(os.path.join(body_dir, m.group(1)))
    header_md5 = _file_md5(header_path)
    if header_md5 and header_md5 == _file_md5(body_path):
        return True
    cap_header = _norm_caption(entry.get("caption", ""))
    cap_body = _norm_caption(m.group(2))
    if len(cap_header) < 8 or len(cap_body) < 8:
        return False
    if _caption_dice(cap_header, cap_body) < 0.85:
        return False
    size_header = _image_size(header_path)
    size_body = _image_size(body_path)
    if not size_header or not size_body or not size_header[1] or not size_body[1]:
        return False
    ratio_header = size_header[0] / size_header[1]
    ratio_body = size_body[0] / size_body[1]
    return abs(ratio_header - ratio_body) / ratio_body <= 0.02

def header_html(entry):
    if not entry:
        return ""
    src = "../../assets/headers/" + entry["file"]
    cap = esc(entry.get("caption", ""))
    credit = esc(entry.get("credit", ""))
    lic = esc(entry.get("license", ""))
    url = entry.get("source_url", "")
    credit_html = f' <a href="{esc(url)}">{credit}</a>' if url and credit else credit
    return (f'<figure class="header-image"><img src="{esc(src)}" alt="{cap}" '
            f'loading="lazy" style="max-width:100%">'
            f'<figcaption class="meta">{cap}（{credit_html}／{lic}）</figcaption></figure>\n')

def page_html(title, body_html, note_url=None, back="../../", header_entry=None,
              body_dir=None):
    if header_is_opening_duplicate(header_entry, body_html, body_dir):
        header_entry = None
    note = f'<p class="meta">note版: <a href="{note_url}">{note_url}</a></p>' if note_url else ""
    buttons = []
    if 'class="blk ja"' in body_html or "blk ja" in body_html:
        buttons.append('<button data-mode="ja" onclick="setMode(\'ja\')">日本語のみ</button>')
        if "blk comment" in body_html:
            buttons.append('<button data-mode="jaonly" onclick="setMode(\'jaonly\')">現代語訳のみ</button>')
    if "blk en" in body_html:
        buttons.append('<button data-mode="en" onclick="setMode(\'en\')">英語のみ</button>')
    if "blk orig" in body_html:
        buttons.append('<button data-mode="orig" onclick="setMode(\'orig\')">原典のみ</button>')
    buttons.append('<button data-mode="parallel" onclick="setMode(\'parallel\')">並列</button>')
    controls = "\n".join(buttons) + '\n<select id="tts-voice" aria-label="音読の声"><option value="mio">声: mio</option><option value="yamato" selected>声: yamato</option><option value="torano">声: torano</option></select><select id="tts-speed" aria-label="音読の速度"><option value="0.8">0.8倍</option><option value="1" selected>1倍</option><option value="1.25">1.25倍</option><option value="1.5">1.5倍</option><option value="2">2倍</option></select><button id="tts-play" onclick="ttsPlay()">音読</button><button id="tts-stop" onclick="ttsHalt()">停止</button><span id="tts-status" class="meta"></span>'
    return f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} — hacchake 翻訳アーカイブ</title>
<meta name="description" content="{esc(title)}。日本語訳・英語訳・原典・解説を切り替えて読めます。">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(title)}の現代語訳・解説。">
<meta property="og:locale" content="ja_JP">
<style>{CSS}</style>{GOATCOUNTER}</head><body data-mode="parallel">
<header><p class="meta"><a href="{back}">← トップへ</a></p></header>
<main><article lang="ja">
<h1>{esc(title)}</h1>{note}
{header_html(header_entry)}<nav class="controls" aria-label="表示と音読">
{controls}
</nav>
{body_html}
</article></main>
<footer>翻訳・解説は人工知能によるもので、誤りを含む可能性があります。各記事に底本とライセンスを明記しています。</footer>
<script>{JS}{TTS_JS}</script></body></html>"""

RIGVEDA_FILES = [
    ("part1", "part1-publish.md", "第一回"), ("part2", "part2-publish.md", "第二回"),
    ("part3", "part3-publish.md", "第三回"), ("book2", "book2-publish.md", "第四回"),
    ("book3", "book3-publish.md", "第五回"), ("book4", "book4-publish.md", "第六回"),
    ("book5", "book5-publish.md", "第七回"), ("book6", "book6-publish.md", "第八回"),
    ("book7a", "book7a-publish.md", "第九回"), ("book7b", "book7b-publish.md", "第十回"),
    ("book8-part1", "rigveda-book8-part1.md", "第十一回"),
    ("book8-part2", "rigveda-book8-part2.md", "第十二回"),
    ("book9-part1", "rigveda-book9-part1.md", "第十三回"),
    ("book9-part2", "rigveda-book9-part2.md", "第十四回"),
    ("book10-part1", "rigveda-book10-part1.md", "第十五回"),
    ("book10-part2", "rigveda-book10-part2.md", "第十六回"),
    ("book10-part3", "rigveda-book10-part3.md", "第十七回"),
    ("digest", "rigveda-digest.md", "ダイジェスト"),
]

# NOTE: "<work_id>-note.md" (Antigravity naming) IS a manuscript and must
# not be skipped. An earlier "-note.md" exclusion silently dropped 10
# published works from body-page generation (2026-12-27). Only memo-like
# names are skipped; "notes.md" stays skipped, "-note.md" does not match it.
# "todo"/"memo" must not match work slugs like todoke-oboegaki /
# nukemairi-yumemonogatari (yu-memo-nogatari) (2026-12-28/29:
# bare "todo" excluded 藤堂家覚書 manuscripts and generated fragment pages).
SKIP_NAME = re.compile(r"(readme|license|changelog|todo(?![a-z])|(?<![a-z])memo(?![a-z])|notes\.md$|index\.md$|ledger|format|sources|Muse|gemini|prompt|check|plan|draft-note)", re.I)

def pick_manuscripts(folder_path):
    """Publish-like md/txt files in a work folder (mechanical heuristics)."""
    out = []
    for root, dirs, files in os.walk(folder_path):
        dirs[:] = [d for d in dirs if d not in (".git", "chunks", "chunks2", "ledger", "node_modules")]
        for fn in sorted(files):
            if not fn.lower().endswith((".md", ".txt")):
                continue
            if SKIP_NAME.search(fn):
                continue
            p = os.path.join(root, fn)
            if os.path.getsize(p) < 2000:
                continue
            out.append(p)
    # prefer publish/note/final named files if present
    pref = [p for p in out if re.search(r"(publish|note|final|complete|honbun|本文)", os.path.basename(p), re.I)]
    chosen = pref if pref else out
    # Claude-side childlike manuscripts: when an "-otona" (adult-register)
    # rewrite exists beside the original, only the -otona version is the
    # published text; the original must not become a duplicate body page
    # (2026-12-28: pick returned both for 44 published works, whose pages
    # had been kept single by hand).
    otona_bases = {os.path.splitext(p)[0][:-len("-otona")]
                   for p in chosen if os.path.splitext(p)[0].endswith("-otona")}
    return [p for p in chosen if os.path.splitext(p)[0] not in otona_bases]

def main():
    works = list(csv.DictReader(open(os.path.join(REPO, "ledger/works.csv"), encoding="utf-8")))
    arts = list(csv.DictReader(open(os.path.join(REPO, "ledger/articles.csv"), encoding="utf-8")))
    art_by_work = defaultdict(list)
    for a in arts:
        art_by_work[a["work_id"]].append(a)

    os.makedirs(os.path.join(OUT, "works"), exist_ok=True)
    stats = Counter()
    header_images = load_header_images()
    work_pages = {}  # work_id -> list of (label, relpath)

    # --- Rigveda (local manuscripts, known mapping) ---
    rv_dir = os.path.join(OUT, "works", "rigveda")
    os.makedirs(rv_dir, exist_ok=True)
    rv_note = {a["part"]: a["url"] for a in art_by_work.get("rigveda", [])}
    rv_title = {a["part"]: a["title"] for a in art_by_work.get("rigveda", [])}
    rv_links = []
    for slug, fn, part in (RIGVEDA_FILES if not ONLY or "rigveda" in ONLY else []):
        src = os.path.join(RIGVEDA_LOCAL, fn)
        if not os.path.exists(src):
            src = os.path.join(REPO, "rigveda", fn)
        if not os.path.exists(src):
            stats["rigveda_missing"] += 1
            continue
        text = open(src, encoding="utf-8", errors="ignore").read()
        blocks = md_to_blocks(text)
        body = "\n".join(h for _, h in blocks)
        title = rv_title.get(part) or f"『リグ・ヴェーダ』{part}"
        outp = os.path.join(rv_dir, slug + ".html")
        open(outp, "w", encoding="utf-8").write(page_html(title, body, rv_note.get(part), header_entry=header_images.get("rigveda"), body_dir=rv_dir))
        rv_links.append((part, f"works/rigveda/{slug}.html", rv_note.get(part, "")))
        stats["rigveda_pages"] += 1
        stats["blocks_orig"] += sum(1 for c, _ in blocks if c == "orig")
        stats["blocks_ja"] += sum(1 for c, _ in blocks if c == "ja")
        stats["blocks_en"] += sum(1 for c, _ in blocks if c == "en")
    work_pages["rigveda"] = rv_links

    # --- All other works from repo folders ---
    for w in works:
        wid = w["work_id"]
        if wid == "rigveda" or w["status"] != "published" or (ONLY and wid not in ONLY):  # unpublished works get no body page
            continue
        folder = w.get("folder") or wid
        fpath = os.path.join(REPO, folder)
        if not os.path.isdir(fpath):
            stats["no_folder"] += 1
            continue
        mss = pick_manuscripts(fpath)
        if not mss:
            stats["no_manuscript"] += 1
            continue
        wdir = os.path.join(OUT, "works", wid)
        os.makedirs(wdir, exist_ok=True)
        # Copy manuscript figures beside the pages (images/ subdir) so
        # （図版：…｜file: xxx） embeds resolve (2026-12-26).
        figure_files = []
        for _root in (fpath, os.path.join(fpath, "images")):
            if os.path.isdir(_root):
                for fn in sorted(os.listdir(_root)):
                    if fn.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg")) \
                            and "header" not in fn.lower() and "cover" not in fn.lower():
                        figure_files.append(fn)
        src_images = os.path.join(fpath, "images")
        if os.path.isdir(src_images) or figure_files:
            dst_images = os.path.join(wdir, "images")
            os.makedirs(dst_images, exist_ok=True)
            for fn in figure_files:
                sp = os.path.join(src_images, fn)
                if not os.path.isfile(sp):
                    sp = os.path.join(fpath, fn)
                if os.path.isfile(sp):
                    shutil.copyfile(sp, os.path.join(dst_images, fn))
                    stats["figure_images_copied"] += 1
        links = []
        used_slugs = set()
        # Reuse existing page filenames when counts line up, so regeneration
        # overwrites in place instead of creating duplicate pages under a
        # new slug (e.g. index.html vs <work_id>-note.html, 2026-12-27).
        _existing = sorted(f[:-5] for f in os.listdir(wdir) if f.endswith(".html")) if os.path.isdir(wdir) else []
        _reuse = _existing if len(_existing) == len(mss) else []
        note_urls = [a["url"] for a in art_by_work.get(wid, [])]
        for idx, ms in enumerate(mss, 1):
            text = open(ms, encoding="utf-8", errors="ignore").read()
            if len(text) < 500:
                continue
            blocks = md_to_blocks(text, figure_files=figure_files)
            body = "\n".join(h for _, h in blocks)
            base = os.path.splitext(os.path.basename(ms))[0]
            slug = _reuse[idx - 1] if _reuse else (re.sub(r"[^A-Za-z0-9_-]+", "-", base).strip("-") or f"part{idx}")
            # Page title: never expose the manuscript filename. For
            # multi-part works use the manuscript's own title line
            # (first non-empty line), which carries the part number;
            # fall back to title_ja + part count (2026-12-29).
            if len(mss) > 1:
                _first = next((ln.strip().lstrip("#").strip()
                               for ln in text.splitlines() if ln.strip()), "")
                if (_first and len(_first) <= 250
                        and not _first.startswith(("はじめに", "主な登場人物"))
                        and base not in _first):
                    title = _first
                else:
                    title = f"{w['title_ja']}（{idx}/{len(mss)}）"
            else:
                title = w["title_ja"]
            if slug in used_slugs:  # same-run collision only; stale files are overwritten
                slug = f"{slug}-{idx}"
            used_slugs.add(slug)
            outp = os.path.join(wdir, slug + ".html")
            open(outp, "w", encoding="utf-8").write(
                page_html(title, body, note_urls[0] if note_urls else None, header_entry=header_images.get(wid), body_dir=wdir))
            links.append((base, f"works/{wid}/{slug}.html", note_urls[0] if note_urls else ""))
            stats["work_pages"] += 1
        if links:
            work_pages[wid] = links
            stats["works_with_pages"] += 1

    # --- Related-works cards at the foot of every body page ---
    stats.update(inject_related_sections(works, arts, header_images, only=ONLY))

    # --- Self-check: every published work must have a body page ---
    published = [w for w in works if w["status"] == "published"]
    missing = []
    for w in published:
        wdir = os.path.join(OUT, "works", w["work_id"])
        pages = [f for f in os.listdir(wdir) if f.endswith(".html")] if os.path.isdir(wdir) else []
        if not pages:
            missing.append(w["work_id"])
    if missing:
        print(f"WARNING: {len(missing)} published works have no body page: {missing}", file=sys.stderr)
    else:
        print(f"self-check OK: all {len(published)} published works have a body page", file=sys.stderr)
    stats["published_without_body_page"] = len(missing)
    stats["works_total"] = len(published)
    stats["candidates"] = sum(1 for w in works if w["status"] == "candidate")
    stats["articles"] = len(arts)
    json.dump(dict(stats), open("/tmp/homepage-stats.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(dict(stats), ensure_ascii=False))
    # Index generation lives in build_index.py (region/era filters etc.).
    # gen.py used to write its own older index template, which would
    # regress the live index; delegate instead.
    if not NO_INDEX:
        import subprocess
        bi = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_index.py")
        if os.path.exists(bi):
            subprocess.run([sys.executable, bi, REPO], check=True)
        else:
            print("WARNING: build_index.py not found beside gen.py; index not regenerated", file=sys.stderr)

if __name__ == "__main__":
    if "--related-only" in sys.argv:
        # Inject/update only the related-works sections of existing body
        # pages (no manuscript regeneration, no index regeneration).
        _works = list(csv.DictReader(open(os.path.join(REPO, "ledger/works.csv"), encoding="utf-8")))
        _arts = list(csv.DictReader(open(os.path.join(REPO, "ledger/articles.csv"), encoding="utf-8")))
        print(json.dumps(inject_related_sections(_works, _arts, load_header_images(),
                                                 only=ONLY), ensure_ascii=False))
    else:
        main()
