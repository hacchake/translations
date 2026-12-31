# kumitate.py <篇> : 突き合わせ済みの本文案（作業用保存先の yt<篇>_t.json）に導入と結びの祈りを付け、text_yt<篇>.txt を作る
import json,sys,re
from teikei import *
S='/tmp/claude-0/s/791622158720/scratchpad/'
PN={8:'tištar i raiiōmaṇd i xᵛarahemaṇd',9:'gə̄uš uruue daruuāsp xᵛarahe',10:'mihir i frāgaiiōt̰ i dāβar i rāst',11:'srōš i ašō i tagī i tan farmąn i škaft zīn i zīn aβazān i sālār i dąmą i hōrməzd',12:'rašn i rāst i yazat̰',13:'adrā frauuaš',14:'bahirām yazat̰ i pə̄rōžgāh i dušman zadār amahe hutāštahe',15:'bahirām yazat̰ i pə̄rōžgāh i dušman zadār amahe hutāštahe',16:'dīn i vahə̄ i mazdaiiasną',17:'maniiō aršasaṇg',18:'āštāt̰ yazat̰',19:'zamiiāt̰ yazat̰',20:'hōm yazat̰',21:'vanaṇd star yazat̰'}
DN={8:'tištriiehe stārō raēuuatō xᵛarənaŋuhatō\nsatauuaēsahe frāpahe sūrahe mazdaδātahe',9:'druuāspaiiå sūraiiå mazdaδātaiiå aṣaoniiå',10:'miθrahe vouru.gaoiiaoitōiš\nrāmanasca xᵛāstrahe',11:'sraoṣahe aṣiiehe taxmahe\ntanumąθrahe darṣi.draoš āhūiriiehe',12:'raṣnaoš razištahe\narštātasca frādat̰.gaēθaiiå varədat̰.gaēθaiiå\naršuxδahe vacaŋhō yat̰ frādat̰.gaēθahe',13:'aṣaonąm frauuaṣinąm uγranąm aiβiθūranąm\npaoiriiō.t̰kaēṣanąm frauuaṣinąm\nnabānazdištanąm frauuaṣinąm',14:'amahe hutāštahe huraoδahe\nvərəθraγnahe ahuraδātahe\nvanaiṇtiiåsca uparatātō'}
EN=dict(DN)
def build(n,noend=('',),fix=(),end=None,pe=True,first=None):
    o=json.load(open(S+f'yt{n}_t.json'))['out']; T={}
    T[f'{n}.0']='\n'.join([t['PZ'](PN[n]),XT,'staomi aṣəm',AV+' (si bār)',t['T']['2.0'].split('\n')[-1],DN[n],'xṣnaoθra '+t['ZV']]) if first is None else first
    for k in o: T[f'{n}.{k}']=o[k]
    k=max(int(k) for k in o)+1; g=(end or EN[n]).replace('\n',' ')
    T[f'{n}.{k}']='\n'.join(([PE] if pe else [])+[YAV+' (du bār)','yasnəmca ⟨vahməmca aoǰasca zauuarəca⟩ āfrīnāmi '+g,AV,AR,HZ,JM,KM,AV])
    op=False
    for q in T:
        v=T[q]; c=v.count('⟨')-v.count('⟩')
        if op: v='⟨'+v
        op=(op and c==0) or (not op and c==1); T[q]=v+('⟩' if op else '')
    s='\n'.join(T.values()); assert '^' not in s,[k for k,v in T.items() if '^' in v]
    assert [k for k,v in T.items() if v.count('⟨')!=v.count('⟩')]==[]
    ks=[int(k.split('.')[1]) for k in T]; print('節',ks[0],ks[-1],'欠け',sorted(set(range(ks[-1]+1))-set(ks)),'字',len(s))
    save(f'text_yt{n:02d}.txt',T); return T
if __name__=='__main__':
    T=build(int(sys.argv[1]),pe=sys.argv[1]!='8'); print(list(T.values())[0],'\n',list(T.values())[-1])
