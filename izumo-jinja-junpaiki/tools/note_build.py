# build/ の各巻の原稿から note 投稿用の原稿（note用/NN_note.md）を作る
# 各回の URL は note_urls.json（{"1": "https://note.com/...", ...}）に書いておくとリンクになる
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build
R = build.root
urls_p = R/'note_urls.json'
URLS = json.loads(urls_p.read_text(encoding='utf-8')) if urls_p.exists() else {}
KAN = '一二三四五六七八九十'
def num(i): return KAN[i-1] if i <= 10 else '十' + KAN[i-11]
BASE = '【翻刻・現代語訳】渡部彝『出雲神社巡拝記』'
PARTS = [
 ('00_jo', '序・凡例・総説・目録', '序文と凡例、杵築大社の大神についての総説、全十巻の目録です。'),
 ('01_shimane', '巻之一　島根郡（美保・加賀の潜戸・勝間山）', '松江の城下から始めて、島根半島の東半分をめぐります。'),
 ('02_aika', '巻之二　秋鹿郡（佐太神社・神名火山）', '宍道湖の北岸、佐太神社を中心とする秋鹿郡の巻です。'),
 ('03_tatenui', '巻之三　楯縫郡（一畑山・十六島の海苔・旅伏山）', '島根半島の西寄り、楯縫郡の巻です。'),
 ('04_izumo', '巻之四　出雲郡（まむしよけ・韓国伊太氐神社）', '斐伊川の流域、出雲郡の巻です。'),
 ('05_kando', '巻之五　神門郡（杵築大社・日御碕・国引き）', '杵築大社（出雲大社）と日御碕神社、国引きの図をおさめる神門郡の巻です。全巻でいちばん長い巻です。'),
 ('06_iishi', '巻之六　飯石郡（須佐神社・琴引山）', '中国山地へ入っていく飯石郡の巻です。'),
 ('07_nita', '巻之七　仁多郡（天が洞・鳥上山・大蛇の神跡）', '斐伊川の源、鳥上山と、八岐大蛇の伝承地をめぐる仁多郡の巻です。'),
 ('08_ohara', '巻之八　大原郡（八本杉・須我神社）', '大蛇退治と八雲立つの歌にゆかりの深い大原郡の巻です。'),
 ('09_nogi', '巻之九　能義郡（勝日山・比婆山・毘売埼の鰐）', '安来・広瀬のあたり、能義郡の巻です。'),
 ('10_ou', '巻之十　意宇郡・叙・奥付（熊野大社・八重垣・白潟）', '意宇郡をめぐって松江の白潟神社で巡拝を終えます。巻末の叙と奥付もおさめます。'),
]
N = len(PARTS)
IMAGES = {  # 見出し名 → (画像, キャプション)
 '見返し': ('images/004_mikaeshi.jpg', '見返し（右）と序の冒頭（左）。国文学研究資料館蔵、国書データベースより'),
 '長浜（妙見）神社と国引き': ('images/079_kunibiki.jpg', '国引きの図。右が西（杵築・日御碕）、左が東（美保・夜見島）。国文学研究資料館蔵、国書データベースより'),
 '奥付・裏表紙': ('images/150_okuzuke.jpg', '奥付（右）と後見返し（左）。国文学研究資料館蔵、国書データベースより'),
}
RELATED = [
 ('熊沢蕃山『三輪物語』巻一　十五夜の三輪山、泰伯と三種の神器', 'https://note.com/magic_pothos3723/n/n84edfcbb1dcc'),
 ('平田篤胤『牛頭天王暦神辯』その二　祇園社の歴史', 'https://note.com/magic_pothos3723/n/nde68f504ef9b'),
 ('牛頭天王と蘇民将来――『簠簋内伝』巻一の縁起と『備後国風土記』逸文', 'https://note.com/magic_pothos3723/n/nceac01e3b048'),
 ('南方熊楠「神社合祀に関する意見」', 'https://note.com/magic_pothos3723/n/nb3202e8fd7cf'),
]
def title(i): return f'{BASE}その{num(i)}　{PARTS[i-1][1]}'
def series(i):
    out = [f'## この連載（全{num(N)}回）', '']
    for j in range(1, N+1):
        t = title(j)
        if j == i: out.append(f'- {t}（この記事）')
        elif str(j) in URLS: out.append(f'- [{t}]({URLS[str(j)]})')
        else: out.append(f'- {t}')
    out += ['', '## 関連する投稿', '']
    out += [f'- [{t}]({u})' for t, u in RELATED]
    return out
INTRO = ('『出雲神社巡拝記』は、松江の渡部彝（わたなべ・つね）が、『出雲国風土記』に載る出雲国の神社三百九十九社をめぐる人のために書いた案内書です。'
 '天保四年（一八三三年）に松江で刊行されました。郡ごとに一巻をあて、社のある村と今の社名、風土記・延喜式での社名、祭神、社名や地名のいわれ、'
 '次の社までの道のりを順に記しています。')
HOW = ('各段は、原文（翻刻）・現代語訳・補足の順に並べました。原文の〔19左〕などは国書データベースの画像のコマ番号と左右のページ、'
 '〔?〕は読みに自信のない字句、【　】は原本で枠に囲まれた郷の名、〔次十丁〕は次の社までの道のりです。'
 '現代語訳の〔読み不確か〕は、原文の読みが定まらず、前後の文脈や『出雲国風土記』の記事から補って訳したところです。')
BIB = [
 '## 書誌・出典', '',
 '- 原書：渡部彝編『出雲神社巡拝記』十巻一冊（天保四年〈一八三三年〉冬刻成。松江楓之舎蔵板。売弘所は松江石橋町の小笹屋良兵衛、京店京橋詰の岡田屋重蔵）。叙は鈴廼舎石麿〔読み不確か〕、序は杵築大社上官の佐草美清。',
 '- 底本：国文学研究資料館蔵本（本居文庫）。国書データベース（書誌ID 200017840） https://kokusho.nijl.ac.jp/biblio/200017840/ の画像による。',
 '- 翻刻のしかた：底本の画像から新たに翻刻しました。字体はなるべく原本に近いものを用い、句読点と一部の濁点を補いました。読みに自信のない字句には〔?〕を付けています。崩しの強いところが多く、誤読が残っている可能性があります。',
 '- 著作権：原書は江戸時代の刊本で、著作権の保護期間は満了しています。底本画像はパブリックドメイン（PDM）として公開されています。',
 '- 訳者：人工知能（Claude Opus 5.5）',
 '- 訳の性格：です・ます調の現代語訳です。神名は原文の仮名書きを生かしつつ現代仮名づかいに改め、社名・地名にはふりがなを補いました。原文の読みが定まらないところは〔読み不確か〕と示しています。訳と翻刻は人工知能によるもので、誤りを含む可能性があります。社名や祭神は江戸時代後期の記述で、現在の社名・祭神とは異なることがあります。',
]
TAGS = '#出雲 #出雲国風土記 #神社 #出雲大社 #島根県 #江戸時代 #翻刻 #現代語訳 #パブリックドメイン'

def body(stem):
    md = build.build(R/'yaku'/f'{stem}.md')
    out = []
    for blk in re.split(r'(?m)^(?=## )', md):
        if not blk.strip(): continue
        head = blk.splitlines()[0][3:].strip()
        if head in IMAGES:
            img, cap = IMAGES[head]
            blk = blk.rstrip() + f'\n\n![{cap}]({img})\n'
        out.append(blk.rstrip())
    return '\n\n---\n\n'.join(out)

(R/'note用').mkdir(exist_ok=True)
for i, (stem, sub, lead) in enumerate(PARTS, 1):
    lines = ['<!-- note投稿用（yaku/ と draft/honkoku.txt から tools/note_build.py で生成） -->', '', f'# {title(i)}', '',
             INTRO, '', f'全{num(N)}回のうち第{num(i)}回です。{lead}', '', HOW, '']
    lines += series(i) + ['', '---', '', body(stem), '', '---', ''] + series(i) + ['', '---', ''] + BIB + ['', TAGS, '']
    f = R/'note用'/f'{stem}_note.md'
    f.write_text('\n'.join(lines), encoding='utf-8')
    print(f.name, len(f.read_text(encoding='utf-8')))
