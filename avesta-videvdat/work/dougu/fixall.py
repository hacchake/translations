import json,re
FIX='''1 19|xṣuuaš.kasəm|xṣuuašdasəm
2 12|āat |āat̰ ;16|āat |āat̰ ;29|vīmītō.daṇtārō|vīmītō.daṇtānō;34|aiiastaiiat̰|auuastaiiat̰;39|āat |āat̰ ;43|yō zaraθuštra|yō zaraθuštrō
3 20|zaururo|zaururō
4 3|pasu.mazō|pasu.zamō;17|frāṣusaiti|fraṣusaiti;31|aṣtraiia|aštraiia;48|marō|manō;50|aētaēṣam|aētaēṣąm;54|vīθušauuaitīm|vīθuṣauuaitīm
5 9|astaō|astō;30|āat |āat̰ ;34|duṣaiti|kuṣaiti
6 9|āat |āat̰ ;17|āat |āat̰ ;25|āat |āat̰ ;27|āat |āat̰ ;31|āat |āat̰ ;34|āat |āat̰ 
7 24|sruiiē|sruuē;35|akarštanam|akarštanąm;35|batanam|batanąm;35|abatanam|abatanąm;37|yat̰ mraot̰|āat̰ mraot̰
8 2|auua.zanąm|auua.zanąn;3|auua.zanąm|auua.zanąn;10|auuazanąm|auuazanąn;10|āat |āat̰ ;14|nāiriṇąm|nāirinąm;16|zairi.gaōṣəm|zairi.gaoṣəm;16|vīuuāδauuaṇtu|vīuuāδaiiaṇtu;23|izaēnəm|īzaēnəm;31|daēuuō|daēuua;39|ṇōit̰|nōit̰;44|āat |āat̰ ;47|yezicā|yezica;99|āat |āat̰ 
9 35|āat |āat̰ 
12 13|tanu.pərəθanam|tanu.pərəθanąm;17|tanu.pərəθanam|tanu.pərəθanąm;19|tanu.pərəθanam|tanu.pərəθanąm
13 20|nmānō.paitīš|nmānō.paitīm;30|āat |āat̰ 
14 5|kutakunąm|kutakanąm;7|vīkasrəm|vīkusrəm;17|haxəδrąm paiti|haxəδrąm pairi
16 7|yat yat̰|yat̰ yat̰
17 5|mazδå|mazdå;5|uruuanå|uruuarå
18 43|ahurəm vairīm|ahunəm vairīm;76|təmaŋhaēnąm|təmaŋhaēnəm
19 4|fraṣusat̰|fraṣūsat̰;4|xruždiia|xrūždiia;4|drazimnō|dražimnō;6|vindat̰|viṇdat̰;13|srūra|srīra;16|srūra|srīra;16|mazdaiiasnīm|māzdaiiasnīm;21|yaoždāt̰a|yaoždāta;22|biθuuat̰|bižuuat̰;29|zruuō.dātanam|zruuō.dātanąm;29|astuuainti|astuuaiṇti;32|aməṣanam|aməṣanąm;45|uruθəṣta|uruθəṇta;45|duždåṇhō|duždåŋhō;45|kamərəθəm|kamərəδəm;47|daoždaŋuhahe|daožaŋuhahe
20 4|pouru.baēuuarō|pouru.baēuuanō;11|iṣiiąm|iš́iiąm
22 6|iṣiiō|iš́iiō;9|iṣiiō|iš́iiō;19|iṣiiō|iš́iiō;20|arṣnam|arṣnąm;20|iṣiiō|iš́iiō'''
for l in FIX.split('\n'):
    n,r=l.split(' ',1); p=f'vd{n}_t.json'; D=json.load(open(p)); o=D['out']
    for f in r.split(';'):
        k,a,b=f.split('|'); c=o[k].count(a) if a in o.get(k,'') else 0
        if not c: 
            hit=[q for q in o if a in o[q]]; print('なし',n,k,a,hit[:6],o.get(k,'')[:0]); continue
        o[k]=o[k].replace(a,b)
    json.dump(D,open(p,'w'),ensure_ascii=False,indent=0)
