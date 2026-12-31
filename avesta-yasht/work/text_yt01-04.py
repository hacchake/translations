# 翻刻データ（底本: Geldner, Avesta II, 1889–96, 60–82頁）。⟨ ⟩ は底本が略記した定型句を、同校訂本の他の箇所から補った部分。
AV='aṣəm vohū ⟨vahištəm astī uštā astī uštā ahmāi hiiat̰ aṣāi vahištāi aṣəm⟩'
YAV='yaθā ahū vairiiō ⟨aθā ratuš aṣāt̰cīt̰ hacā vaŋhə̄uš dazdā manaŋhō š́iiaoθananąm aŋhə̄uš mazdāi xṣaθrəmcā ahurāi ā yim drigubiiō dadat̰ vāstārəm⟩'
YH='yeŋ́hē hātąm ⟨āat̰ yesnē paitī vaŋhō mazdå ahurō vaēθā aṣāt̰ hacā yåŋhąmcā tąscā⟩ tåscā yazamaide'
HG='haomaiiō gauua ⟨barəsmana hizuuō daŋhaŋha mąθraca vacaca š́iiaoθnaca zaoθrābiiasca aršuxδaēibiiasca vāγžibiiō yeŋ́hē hātąm āat̰ yesnē paitī vaŋhō mazdå ahurō vaēθā aṣāt̰ hacā yåŋhąmcā tąscā⟩ tåscā yazamaide'
FR='frauuarāne mazdaiiasnō zaraθuštriš vīdaēuuō ahura.t̰kaēṣō (gāh ci bə̄t̰) hāuuanə̄e ⟨aṣaone aṣahe raθβe yasnāica vahmāica xṣnaoθrāica⟩ frasastaiiaēca'
FR2='frauuarāne ⟨mazdaiiasnō zaraθuštriš vīdaēuuō ahura.t̰kaēṣō hāuuanə̄e aṣaone aṣahe raθβe yasnāica vahmāica xṣnaoθrāica⟩ frasastaiiaēca'
XT='xṣnaoθra ahurahe mazdå ⟨tarōidīti aŋrahe mainiiə̄uš haiθiiāuuarštąm hiiat̰ vasnā fəraṣōtəməm⟩'
ZV='⟨yasnāica vahmāica xṣnaoθrāica frasastaiiaēca yaθā ahū vairiiō zaotā frā.mē mrūtē aθā ratuš aṣāt̰cīt̰ haca frā aṣauua⟩ vīδuuå mraotū'
AR='ahmāi raēšca ⟨xᵛarənasca ahmāi tanuuō druuatātəm ahmāi tanuuō vazduuarə ahmāi tanuuō vərəθrəm ahmāi īštīm pouruš.xᵛāθrąm ahmāi āsnąmcit̰ frazaṇtīm ahmāi darəγąm darəγō.ǰītīm ahmāi vahištəm ahūm aṣaonąm raocaŋhəm vīspō.xᵛāθrəm⟩'
HZ='hazaŋrəm ⟨baēṣazanąm baēuuarə baēṣazanąm⟩'
JM='ǰasa.mē auuaŋhe ⟨mazda (si bār)⟩'
KM='kərba mažd ⟨gunāh guzārašni rā kunōm ašahī ruuą dušārəm rā ham kərbaī i hamā vahą i haft kəšβar zamī zamī pahanā rōt̰ drānā xᵛaršə̄t̰ bālā buṇdahihā bə̄ rasāt̰ aṣō bə̄t̰ də̄r zī⟩'
def PZ(n,full=False):
    if full: return 'pa nąm i yazdą hōrməzd i xᵛadāe i aβazūnī gurz xᵛarahe aβazāiiāt̰ dādār hōrməzd i raemaṇd i xᵛarahemaṇd mainiiuuą mainiiō i bə̄tum bə̄ rasāt̰ əž hamā gunāh ⟨patit pašə̄mąnōm əž haravistīn dušmat dužūxt dužvarəšt mən pa gə̄θī minīt̰ vaem guft vaem kard vaem ǰast vaem bun būt̰ əstət̰ əž ą gunāhihā manišnī gaβəšnī kunišnī tanī ruuąnī gə̄θī mainiiuąnī ōxe aβāxš pašə̄mą pa sə gaβəšnī⟩ pa patit hōm'
    return f'pa nąm ⟨i yazdą hōrməzd i xᵛadāe i aβazūnī gurz xᵛarahe⟩ aβazāiiāt̰ {n} bə̄ rasāt̰ əž hamā gunāh ⟨patit pašə̄mąnōm əž haravistīn dušmat dužūxt dužvarəšt mən pa gə̄θī minīt̰ vaem guft vaem kard vaem ǰast vaem bun būt̰ əstət̰ əž ą gunāhihā manišnī gaβəšnī kunišnī tanī ruuąnī gə̄θī mainiiuąnī ōxe aβāxš pašə̄mą pa sə gaβəšnī⟩ pa patit hōm'
PE='(vāž) hōrməzd ⟨i xᵛadāe i aβazūnī mardum mardum sardagą hamā sardagą ham bā yašt i vahą vaem vahə dīn i māzdaiiasną āgāhī āstuuąnī nə̄kī rasąnāt̰⟩ ə̄duṇ bāt̰'
S3='(si bār)'; S2='(du bār)'; S10='(dah bār)'
T={}
def u(k,*a): T[k]='\n'.join(a)
# ---- 第1ヤシュト
u('1.0',PZ('',True),'xṣnaoθra ahurahe mazdå tarōidīti aŋrahe mainiiə̄uš haiθiiāuuarštąm hiiat̰ vasnā fəraṣōtəməm',
 'fərastuiiē humatōibiiascā ⟨hūxtōibiiascā huuarštōibiiascā mąθβōibiiascā vaxəδβōibiiascā varštuuōibiiascā aibigairiiā daiθē vīspā humatācā hūxtācā huuarštācā paitiriciiā daiθē vīspā dušmatācā dužūxtācā dužuuarštācā fərā və̄ rāhī aməṣā spəṇtā yasnəmcā vahməmcā fərā manaŋhā fərā vacaŋhā fərā š́iiaoθanā fərā aŋhuiiā fərā⟩ tanuuascīt̰ xᵛax́iiå uštanəm',
 'staomī aṣəm',AV+' '+S3,FR,
 'ahurahe mazdå raēuuatō xᵛarənaŋuhatō xṣnaoθra yasnāica vahmāica xṣnaoθrāica frasastaiiaēca',
 'yaθā ahū vairiiō ⟨zaotā frā.mē mrūtē aθā ratuš aṣāt̰cīt̰ haca frā aṣauua⟩ vīδuuå mraotū')
u('1.1','pərəsat̰ zaraθuštrō ahurəm mazdąm','ahura mazda mainiiō','spə̄ništa dātarə gaēθanąm','astuuaitinąm aṣāum','kat̰ asti mąθrahe spəṇtahe amauuastəməm kat̰ vərəθrauuastəməm kat̰ xᵛarənaŋuhastəməm kat̰ yāskərəstəməm')
def eff(p): return [f'{p} vārəθraγniiōtəməm {p} baēṣaziiōtəməm',f'{p} t̰baēṣō.tauruuaiiąstəməm daēuuanąm maš́iiānąmca',f'{p} vīspahe aŋhə̄uš astuuatō mana asti vīǰaγmištəm',f'{p} vīspahe aŋhə̄uš astuuatō aŋhuuąm asti vīmarəzištəm']
u('1.2',*eff('kat̰'))
u('1.3','āat̰ mraot̰ ahurō mazdå ahmākəm nąma spitama zaraθuštra yat̰ aməṣanąm spəṇtanąm','tat̰ asti mąθrahe spəṇtahe amauuastəməm tat̰ vərəθrauuastəməm tat̰ xᵛarənaŋuhastəməm tat̰ yāskərəstəməm')
u('1.4',*eff('tat̰'))
u('1.5','āat̰ aoxta zaraθuštrō','frōit̰ mē tat̰ nąma framrūiδi','aṣāum ahura mazda','yat̰ tē asti mazištəmca vahištəmca sraēštəmca yāskərəstəməmca vārəθraγniiōtəməmca baēṣaziiōtəməmca t̰baēṣō.tauruuaiiąstəməmca daēuuanąm maš́iiānąmca')
u('1.6','yaθa azəm tauruuaiieni','vīspe daēuua maš́iiąsca','yaθa azəm tauruuaiieni','vīspe yātauuō pairikåsca','yat̰ mąm naēciš tauruuaiiāt̰','nōit̰ daēuuō naēδa maš́iiō','nōit̰ yātauuō naēδa pairikå')
u('1.7','āat̰ mraot̰ ahurō mazdå fraxštiia nąma ahmi aṣāum zaraθuštra','bitiiō vąθβiiō θritiiō auua.tanuiiō tūiriia aṣa vahišta puxδa vīspa vohu mazdaδāta aṣaciθra','xštuuō yat̰ ahmi xratuš haptaθō xratumå aštəmō yat̰ ahmi cistiš nāumō cistiuuå')
u('1.8','dasəmō yat̰ ahmi spānō aēuuaṇdasō spanaŋuhå duuadasō ahurō θridasō səuuištō caθrudasō imat̰ vīduuaēštuuō','paṇcadasa auuanəmna xṣuuašdasa hāta.marəniš haptadasa vīspahiṣas aštadasa baēṣaziia nauuadasa yat̰ ahmi dātō vīsąstəmō ahmi yat̰ ahmi mazdå nąma')
u('1.9','yazaēṣa mąm zaraθuštra','paiti asni paiti xṣafne','yasō.bərətābiiō zaoθrābiiō','ǰasāni.tē auuaŋhaēca rafnaŋhaēca','azəm yō ahurō mazdå','ǰasāiti.tē auuaŋhaēca rafnaŋhaēca','yō vaŋhuš sraoṣō aṣiiō','ǰasåṇti.tē auuaŋhaēca rafnaŋhaēca','yå āpō yåsca uruuarå','yåsca aṣāunąm frauuaṣaiiō')
u('1.10','yezi vaṣi zaraθuštra','auuå t̰baēṣå tauruuaiiō','daēuuanąm maš́iiānąmca','yāθβąm pairikanąmca','sāθrąm kaoiiąm karafnąmca','mairiianąmca bizaṇgranąm','aṣəmaoγanąmca bizaṇgranąm','vəhrkanąmca caθβarə.zaṇgranąm')
u('1.11','haēnaiiåsca pərəθuuainikaiiå','pərəθu.drafṣaiiå ərəδβō.drafṣaiiå uzəgərəptō.drafṣaiiå','xrūrəm drafṣəm barəṇtaiiå','aθa imå nāmə̄nīš drəṇǰaiiō framrauua vīspāiš aiiąnca xṣafnasca')
def h(*w): return ' '.join(f'{x} nąma ahmi' for x in w)
u('1.12','pāiiušca ahmi dātāca θrātāca ahmi žnātāca mainiiušca ahmi spəṇtōtəmō',h('baēṣaziia')+' baēṣaziiōtəma nąma',h('')[0:0]+'ahmi '+h('āθrauua','āθrauuatəma'),h('ahura','mazdå'),h('aṣauua','aṣauuastəma'),h('xᵛarənaŋha','xᵛarənaŋuhastəma'),h('pouru.daršta','pouru.darštəma'),h('dūraēdaršta','dūraēdarštəma'))
u('1.13',h('spašta','vīta'),h('dāta','pāta','θrāta'),h('žnāta','žnōišta'),h('fṣūmå','fṣūṣe.mąθra'),h('isə.xṣaθra','isə.xṣaθriiōtəmō'),h('nąmō.xṣaθrō','nąmō.xṣaθriiōtəmō'))
u('1.14',h('aδauuiš','vīδauuiš'),h('paiti.pāiiuš','t̰baēṣō.tauruuå'),h('haθrauuane','vīspauuane'),h('vīspatašə'),h('vīspa.xᵛāθra','pouru.xᵛāθra','xᵛāθrauuå'))
u('1.15',h('vərəzi.saoka','vərəzi.sauuå'),h('səuuī','sūrå','səuuišta'),h('aṣa','bərəza'),h('xṣaθriia','xṣaθriiōtəma'),h('hudānuš','hudānuštəmō'),h('dūraē.sūka'),'tåsca imå nāmə̄nīš')
u('1.16','yasca.mē aētahmi aŋhuuō yat̰ astuuaiṇti spitama zaraθuštra imå nāmə̄nīš drəṇǰaiiō framrauua paiti vā asni paiti vā xṣafne')
u('1.17','framrauua us.vā hištō nī.vā paiδiiamnō nī.vā paiδiiamnō us.vā hištō','aiβiiåŋhanəm vā aiβiiåŋhaiiamnō aiβiiåŋhanəm vā būǰaiiamnō','frā.vā ṣūsa haca gātaot̰ frā.vā ṣūsa haca zaṇtaot̰ frā.vā ṣūsa haca daiŋ́haot̰ auua.ǰasa dax́iiūm.ā')
u('1.18','nōit̰ dim nara aiŋ́he aiiąn nōit̰ aiŋ́hå xṣapō aēṣmō.drūtahe druxš.manaŋhō auuasiiāt̰','nōit̰ akauuō nōit̰ cakauuō nōit̰ iṣauuō nōit̰ karəta nōit̰ vazra nōit̰ vīsəṇte asānō auuasiiāt̰')
u('1.19','vīsąstaca imå nāmə̄nīš','parštasca pairiuuārasca','vīsəṇte pairi mainiiaoiiāt̰','druǰat̰ varəniiaiiāat̰ca druuąiθiiāt̰','zīzi.yūṣat̰ca kaiiaδāt̰','vīspō.mahrkāat̰ca pairi','druuatat̰ yat̰ aŋrāt̰ mainiiaot̰','mąnaiiən ahe yaθa hazaŋrəm narąm','ōiium narəm aiβiiāxṣaiiōit̰')
u('1.20','kə̄ vərəθrəm ǰā θβā pōi sə̄ṇghā yōi həṇtī ciθrā mōi dąm ahūm.biš ratūm cīždī','at̰ hōi vohū səraoṣō ǰaṇtū manaŋhā mazdā ahmāi yahmāi vaṣī kahmāicīt̰')
u('1.21','nəməm kauuaēm xᵛarənō nəmō airiiene vaēǰahi nəmō saoke mazdaδāite','nəmō ape dāitiiaiiå nəmō arəduiiå āpō anāhitaiiå nəməm vīspaiiå aṣaonō stōiš',YAV+' '+S10,AV+' '+S10)
u('1.22','ahunəm vairīm yazamaide aṣəm vahištəm sraēštəm aməṣəm spəṇtəm yazamaide','aməmca θrəməmca aoǰasca vərəθrəmca xᵛarənasca zauuarəca yazamaide','ahurəm mazdąm raēuuaṇtəm xᵛarənaŋuhaṇtəm yazamaide',YH,PE)
def end(g,*r): return [YAV+' '+S2,f'yasnəmca vahməmca aoǰasca zauuarəca āfrīnāmi {g}',AV,*r]
u('1.23',*end('ahurahe mazdå raēuuatō xᵛarənaŋuhatō'))
u('1.24','nipāiiōiš maṣīm uruuaθəm','yauuaētāite zaraθuštra','auruuaθāt̰ parō dušmainiiaot̰','mā.təm uruuaθəm frāiiauuaiiōiš snaθāi','mā dužbərətə̄e ziiānąm','apaiiatə̄e mā yasōiš','aom narəm dāitīm yō.nā','mazištəm yasnəm yazāite','kasištəm yasniiāt̰ frāiiatāt̰','vahmiią aməṣə̄ spəṇtə̄')
D='mana dąmi zaraθuštra'
u('1.25','iδa asti vohu manō',D,'iδa aṣəm yat̰ vahištəm',D,'iδa xṣaθrəm vairīm',D,'iδa spəṇta ārmaitiš',D,'iδa hauruuata amərətāta','yōi stō miždəm aṣaonąm','parō.asti ǰasəṇtąm',D)
u('1.26','vaēθāca tat̰ca kaēθica','āi aṣāum zaraθuštra','mana xraθβāca cistica','yāiš ā aŋhuš pouruiiō bauuat̰ yaθāca aŋhat̰ apə̄məm aŋhuš')
u('1.27','hazaŋrəm baēṣazanąm baēuuarə baēṣazanąm '+S3,'spəṇtaheca ārmatōiš','ārmaitica spəṇtaiia','aēṣąm t̰baēṣō sciṇdaiiaδβəm','pairi uṣi vāraiiaδβəm','hąm gauua nidarəzaiiaδβəm','hąm zanuua zəmbaiiaδβəm','aipi dərəzuuanəm dərəzaiiaδβəm')
US=['uṣi ahurahe mazdå yazamaide darəθrāi mąθrahe spəṇtahe','xratūm ahurahe mazdå yazamaide marəθrāi mąθrahe spəṇtahe','hizuuąm ahurahe mazdå yazamaide frauuākāi mąθrahe spəṇtahe','aom gairīm yazamaide yim uṣi.dąm uṣi.darənəm paiti asni paiti xṣafne yasō.bərətābiiō zaoθrābiiō']
u('1.28','kat̰ aṣauua mazda vanat̰ druuaṇtəm aṣauua vanat̰ druǰim aṣauua vanat̰ druuaṇtəm',*US)
u('1.29','āat̰ aoxta zaraθuštrō upa θβā azəm maire anu.daδaiiat̰ spəṇtaiiå ārmatōiš dōiθrābiia auuāstriiata mairiiō')
G30=['ahe narš aṣaonō frauuaṣīm yazamaide yō asmō.xᵛanuuå nąma','aδāt̰ aniiaēṣąm aṣaonąm fraxšti yazāi frauuarəta','gaokərənahe sūrahe mazdaδātahe gaokərənəm sūrəm mazdaδātəm yazamaide']
u('1.30','hazaŋrəm baēṣazanąm baēuuarə baēṣazanąm',*G30)
u('1.31',*US,AV,'(az) '+G30[0].replace('ahe narš ','ahe narš ⟨'),*G30[1:],*US[:3],US[3].replace(' yasō.bərətābiiō','⟩ yasō.bərətābiiō')+' '+S3,AV)
u('1.32','dāmīm yazamaide yąm ārmaitīm spəṇtąm yehe dāθre aṣaheca aṣaonąmca aṣa.paoiriianąm dāmanąm','aētat̰ dim vīspanąm mazištəm ⟨dazdiiāi ahūmca ratūmca yim ahurəm mazdąm snaθāi aŋrahe mainiiə̄uš druuatō snaθāi aēṣmahe xruuīm.draoš snaθāi māzainiianąm daēuuanąm snaθāi vīspanąm daēuuanąm varəniianąmca druuatąm fradaθāi ahurahe mazdå raēuuatō xᵛarənaŋuhatō fradaθāi aməṣanąm spəṇtanąm fradaθāi tištriiehe stārō raēuuatō xᵛarənaŋuhatō fradaθāi narš aṣaonō fradaθāi vīspanąm spəṇtahe mainiiə̄uš⟩ dāmanąm aṣaonąm')
u('1.33',AV,AR,HZ,JM,KM,AV)
# ---- 第2
A1='vaŋhauue manaŋhe āxštōiš hąm.vaiṇtiiå tarəδātō aniiāiš dāmąn'
u('2.0',PZ('haft aməšāspəṇd'),XT,'staomi aṣəm',AV+' '+S3,FR2)
SK='airiiamanō iš́iiehe sūrahe mazdaδātahe saokaiiå vaŋhuiiå vouru.dōiθraiiå mazdaδātaiiå aṣaoniiå'
u('2.1','ahurahe mazdå raēuuatō xᵛarənaŋuhatō aməṣanąm spəṇtanąm',A1,'āsnahe xraθβō mazdaδātahe gaoṣō.srūtahe xraθβō mazdaδātahe')
u('2.2','aṣahe vahištahe sraēštahe '+SK,'xṣaθrahe vairiiehe aiiō.xṣustahe marəždikāi θrāiiō.driγaouue')
u('2.3','spəṇtaiiå vaŋhuiiå ārmatōiš rātaiiå vaŋhuiiå vouru.dōiθraiiå mazdaδātaiiå aṣaoniiå','hauruuatātō raθβō yāiriiaiiå huṣitōiš sarəδaēibiiō aṣahe ratubiiō','amərətatātō raθβō fṣaonibiia vąθβābiia aspanibiia yaonibiia gaokərənahe sūrahe mazdaδātahe')
u('2.4','(gāh i hāβan) miθrahe vouru.gaoiiaotōiš rāmanasca xᵛāstrahe','(gāh i rapiθβin) aṣahe vahištahe āθrasca ahurahe mazdå','(gāh i uzīrin) bərəzatō ahurahe nafəδrō apąm apasca mazdaδātaiiå')
u('2.5','(gāh i aiβisrūθrəm) aṣāunąm frauuaṣinąm γənąnąmca vīrō.vąθβanąm yāiriiaiiåsca huṣitōiš amaheca hutāštahe huraoδahe vərəθraγnaheca ahuraδātahe vanaiṇtiiåsca uparatātō','(gāh i ušahin) sraoṣahe aṣiiehe aṣiuuatō vərəθrāǰanō frādat̰.gaēθahe raṣnaoš razištahe arštātasca frādat̰.gaēθaiiå varədat̰.gaēθaiiå','xṣnaoθra '+ZV)
u('2.6','ahurəm mazdąm raēuuaṇtəm xᵛarənaŋuhaṇtəm yazamaide aməṣā spəṇtā huxṣaθrā huδåŋhō yazamaide','vohu manō aməṣəm spəṇtəm yazamaide āxštīm hąm.vaiṇtīm yazamaide tarəδātəm aniiāiš dāmąn','āsnəm xratūm mazdaδātəm yazamaide gaoṣō.srūtəm xratūm mazdaδātəm yazamaide')
u('2.7','aṣəm vahištəm sraēštəm aməṣəm spəṇtəm yazamaide airiiamanəm iṣīm yazamaide sūrəm mazdaδātəm yazamaide saokąm vaŋuhīm vouru.dōiθrąm mazdaδātąm aṣaonīm yazamaide','xṣaθrəm vairīm aməṣəm spəṇtəm yazamaide aiiō.xṣustəm yazamaide marəždikəm θrāiiō.driγūm yazamaide')
u('2.8','spəṇtąm vaŋuhīm ārmaitīm yazamaide rātąm vaŋuhīm vouru.dōiθrąm mazdaδātąm aṣaonīm yazamaide','hauruuatātəm aməṣəm spəṇtəm yazamaide yāiriiąm huṣitīm yazamaide sarəδa aṣauuana aṣahe ratauuō yazamaide','amərətatātəm aməṣəm spəṇtəm yazamaide fṣaonīm vąθβąm yazamaide aspanāca yeuuīnō yazamaide gaokərənəm sūrəm mazdaδātəm yazamaide')
u('2.9','(gāh i hāβan) miθrəm vouru.gaoiiaoitīm yazamaide rāma xᵛāstrəm yazamaide','(gāh i rapiθβin) aṣəm vahištəm ātrəmca ahurahe mazdå puθrəm yazamaide','(gāh i uzīrin) bərəzaṇtəm ahurəm xṣaθrīm xṣaētəm apąm napātəm auruuat̰.aspəm yazamaide apəmca mazdaδātąm aṣaonīm yazamaide')
u('2.10','(gāh i aiβisrūθrəm) aṣāunąm vaŋuhīš sūrå spəṇtå frauuaṣaiiō yazamaide γənåsca vīrō.vąθβå yazamaide yāiriiąmca huṣitīm yazamaide aməmca hutaštəm huraoδəm yazamaide vərəθraγnəmca ahuraδātəm yazamaide vanaiṇtīmca uparatātəm yazamaide','(gāh i ušahin) sraoṣəm aṣīm huraoδəm vərəθrāǰanəm frādat̰.gaēθəm aṣauuanəm aṣahe ratūm yazamaide raṣnūm razištəm yazamaide arštātəmca frādat̰.gaēθąm varədat̰.gaēθąm yazamaide')
Y11=['yātu.zī zaraθuštra vanat̰ daēuuō maš́iiō kō nmānahe bāδa spitama zaraθuštra','vīspa druxš ǰanāiti vīspa druxš nāṣāiti yaθa hō nō aētaēṣąm vacąm']
Y12=['aoi.tē aoi tanuuō daδāiti aoi.tē aoi aθaurunəm ǰanāiti aθaurunəm yaθa raθaēštārəm','vīspanō asruštə̄e nāṣātanąm aoǰaŋha yō hīm daste dārənəm','yōi hapta aməṣå spəṇta huxṣaθra huδåŋhō hamarəθanąmcit̰','daēnąm māzdaiiasnīm aspō.kəhrpąm āpəm mazdaδātąm aṣaonīm yazamaide']
Y13=['ātarə.vitarə.maibiiā vitarə.maibiiā vīmraot̰ zaraθuštra','ātarə.vitarə.maibiiascit̰ vitarə.maibiiascit̰ vīmraot̰ zaraθuštra','yat̰ vaŋhə̄uš manaŋhō yat̰ aiθiieǰaŋhəm vacąm fraspāuuarəš frāca framərəθβaca fraǰąθβaca']
Y14=['satauuata satə̄.vita utauuata utə̄.vita uta uta apa.barənuta yaθa bastəm frauuaṣnąm','daēnąm māzdaiiasnīm nāṣātanąm aoǰaŋha']
u('2.11',*Y11);u('2.12',*Y12);u('2.13',*Y13)
R=[*Y11,*Y12,*Y13,*Y14]; R[0]='(az) '+R[0].replace('yātu.zī ','yātu.zī ⟨'); R[-1]=R[-1].replace(' nāṣātanąm','⟩ nāṣātanąm')
u('2.14',*Y14,AV,*R,AV+' (haft bār)')
SP2=['⟨aməṣanąm spəṇtanąm',A1,'āsnahe xraθβō mazdaδātahe gaoṣō.srūtahe xraθβō mazdaδātahe',T['2.2'],T['2.3'],T['2.4'],T['2.5'].split('\nxṣnaoθra')[0].replace(' varədat̰','⟩ varədat̰')]
u('2.15',PE,YAV+' '+S2,'yasnəmca ⟨vahməmca aoǰasca zauuarəca⟩ āfrīnāmi ahurahe mazdå raēuuatō xᵛarənaŋuhatō',*SP2,AV,AR,HZ,KM,AV)
# ---- 第3
u('3.0',PZ('ardabahišt aməšāspəṇd'),XT,'staomi aṣəm',AV+' '+S3,FR2,'aṣahe vahištahe sraēštahe '+SK,'xṣnaoθra '+ZV)
ST='staotarəca zaotarəca zbātarəca mąθranaca yaštarəca āfrītarəca aibiǰarətarəca'
u('3.1','mraot̰ ahurō mazdå spitamāi zaraθuštrāi','āat̰ yat̰ aṣa vahišta fradaiθīṣa spitama zaraθuštra',ST,'vaŋhāna xṣaēta raocå xᵛanuuaitīšca vərəzō ahmākəm yasnāica vahmāica yat̰ aməṣanąm spəṇtanąm')
u('3.2','āat̰ aoxta zaraθuštrō mrūiδi bā vacō aršvacō ahura mazda','yaθa.tē aŋhən yat̰ aṣa vahišta frādāhīš spitama zaraθuštra',ST,'vaŋhāna xṣaēta raocå xᵛanuuaitīšca vərəzō yūṣmākəm yasnāica vahmāica yat̰ aməṣanąm spəṇtanąm')
u('3.3','ādim framraomi aṣəm vahištəm yezi framraomi aṣəm vahištəm āat̰ aniiaēṣąm yat̰ aməṣanąm spəṇtanąm huuāiiaonəm','yim pāiti mazdå humatāiš','yim pāiti mazdå hūxtāiš','yim pāiti mazdå huuarštāiš','garō.nmāne ahurahe huuāiiaonəm')
u('3.4','garō nmānəm nərəiiō asti aṣāuuaoiiō naēciš druuatąm aiiene paitiš','garō nmānəm rauuōhu aṣāiiaonəm ciθrəm ahurəm mazdąm')
M='mąθranąm'
u('3.5','ǰanaiti vīspaēṣąm aŋrō mainiiuš ahmāi yāθβąm pairikanąmca airiiamanəm',*[f'{M} {x}' for x in('mazištəm','vahištəm','sraēštəm','sraēštōtəməm','uγrəm','uγrōtəməm','dərəzrəm','dərəzrōtəməm','vārəθraγni','vārəθraγniiōtəməm','baēṣazəm','baēṣaziiōtəməm')])
u('3.6',M+' aṣō.baēṣazō dātō.baēṣazō karətō.baēṣazō uruuarō.baēṣazō mąθrō.baēṣazō','baēṣazanąm baēṣaziiōtəmō yat̰ mąθrəm spəṇtəm baēṣaziiō','yō narš aṣaonō haca uruθβąn baēṣaziiāt̰ aēṣō zī asti baēṣazanąm baēṣaziiōtəmō')
W1=['yaska','mahrka','daēuua','paitiiāra','aṣəmaoγō anaṣauua','maš́iiō sāsta']
W2=['aži.ciθra','vəhrkō.ciθra','bizəṇgrō.ciθra','tarō.mata','pairi.mata','tafnu','spazga','anāxšta','duždōiθra']
W3=['draoγō vāxš draoǰišta','ǰahi yātumaiti','ǰahi kaxᵛarəδaine','vātō paouruuō.apāxtara']
f=lambda W,v:[f'{w} {v}' for w in W]
u('3.7',*f(W1,'apa.duuarata'));u('3.8',*f(W2,'apa.duuarata'));u('3.9',*f(W3,'apa.duuarata'),'vātō paouruuō.apāxtara apa.nasiiata yasca.mē aētaēṣąm yat̰ aži.ciθranąm')
u('3.10','yō ǰanat̰ aēṣąm daēuuanąm','hazaŋrāi hazaŋrō.pairi baēuuarāi baēuuanō.paiti',*f(W1,'ǰaiṇti'));u('3.11',*f(W2,'ǰaiṇti'));u('3.12',*f(W3,'ǰaiṇti'),'vātō paouruuō.apāxtara apa.nasiiata yasca.mē aētaēṣąm yat̰ bizəṇgrō.ciθranąm')
u('3.13','yō ǰanat̰ aēṣąm daēuuanąm','hazaŋrāi hazaŋrō.pairi baēuuarāi baēuuanō.pairi','paouruua.naēmāt̰ patat̰ diiaoš daēuuanąm draoǰištō aŋrō mainiiuš pouru.mahrkō')
j=lambda x:f'{x} ǰanāt̰ {x} t̰baēṣaiiāt̰'
u('3.14','adauuata aŋrō mainiiuš pouru.mahrkō','āuuōiia.mē bāuuōiia aṣa vahišta',*map(j,['yaskanąm yaskōtəməm','mahrkanąm mahrkōtəməm','daēuuanąm daēuuōtəməm','paitiiāranąm paitiiārōtəməm','aṣəmaoγō anaṣauua','maš́iiō.sāsta.sāstōtəməm']))
u('3.15',*map(j,['aži.ciθra.aži.ciθrōtəməm','vəhrkō.ciθra.vəhrkō.ciθrōtəməm','bizəṇgrō.ciθra.bizəṇgrō.ciθrōtəməm','tarō.mata','pairi.mata','tafnu.tafnōtəməm','spazga.spazgōtəməm','anāxšta.anāxštōtəməm','duždōiθra.duždōiθrōtəməm']))
u('3.16',*map(j,['draoγō.vāxš.draoǰištō','ǰahi yātumaiti','ǰahi kaxᵛarəδaine','vātō paouruuō.apāxtara']))
u('3.17','apa.nasiiāt̰ druxš nasiiāt̰ druxš duuārāt̰ druxš vīnasiiāt̰','apāxəδre apa.nasiiehe mā mərəṇcainīš gaēθå astuuaitīš aṣahe')
u('3.18','ahe raiia xᵛarənaŋhaca təm yazāi surunuuata yasna','aṣəm vahištəm sraēštəm aməṣəm spəṇtəm zaoθrābiiō','aṣəm vahištəm sraēštəm aməṣəm spəṇtəm yazamaide',HG,PE)
u('3.19',YAV+' '+S2,'yasnəmca ⟨vahməmca aoǰasca zauuarəca⟩ āfrīnāmi aṣahe vahištahe sraēštahe ⟨airiiamanō iš́iiehe sūrahe mazdaδātahe saokaiiå vaŋhuiiå vouru.dōiθraiiå mazdaδātaiiå⟩ aṣaoniiå',AV,AR,HZ,JM,KM,AV)
# ---- 第4
HV='hauruuatātō raθβō yāiriiaiiå huṣitōiš sarəδaēibiiō aṣahe ratubiiō'
u('4.0',PZ('aβərdāt̰ aməšāspəṇd'),XT,'staomi aṣəm',AV+' '+S3,FR2,HV,'xṣnaoθra '+ZV)
u('4.1','mraot̰ ahurō mazdå spitamāi zaraθuštrāi','azəm daδąm hauruuatātō narąm aṣaonąm auuåsca rafnåsca baoṣnåsca xᵛītåsca','auuōi fraca yaoxmaide yō.tē ǰasāiti aməṣanąm spəṇtanąm yaθa ǰasāiti aməṣanąm spəṇtanąm','vohū manō aṣəm vahištəm xṣaθrəm vairīm spəṇtąm ārmaitīm hauruuatåsca amərətatåsca')
u('4.2','yō aēṣąm daēuuanąm hazaŋrāi hazaŋrō.paitiš baēuuarāi baēuuanō ahąxštāi ahąxštaiiō.paitiš','nāmə̄ni aməṣanąm spəṇtanąm hauruuatātō zbaiiōit̰','nasūm ǰanat̰ haṣi ǰanat̰ γaṣi ǰanat̰ saēne ǰanat̰ būǰi ǰanat̰')
u('4.3','āat̰ paoirīm framraomi narəm aṣauuanəm imat̰ raṣnuuō razišta imat̰ aməṣaēibiiō spəṇtaēibiiō','yō asti mainiiauuanąm yazatanąm raiiō.nāmanå tå būǰat̰ narəm aṣauuanəm','haca nasūm haca haṣi haca γaṣi haca saēne haca būǰi','haca haēnaiiå pərəθu.ainikaiiå haca drafṣaiiå pərəθu.uzgərəptaiiå','haca maš́iiāi druuaitiiāi sāstaiiāi haca ustrāi vairiiāi haca narō sāstaiiāi haca yātāi haca pairikāi haca urusta')
u('4.4','kuθa para aṣaonąm paθa uruuaṣaiti kuθa druuatąm','āat̰ mraot̰ ahurō mazdå','yezi.mē mąθrəm framrauua marå.vā drəṇǰaiiå.vā frā.vā mrauua','karṣāim kāraiieiti haom tanūm guzaēta')
u('4.5','kąmcit̰ θβąmca druǰəmca haiθiiō.aiianąm həṇtīm','kąmcit̰ vā aipiiaēnąm həṇtīm kąmcit̰ vā raēθβanąm','kąmcit̰ θβąmca druǰəmca airiiābiiō pāδaēibiiō ǰanāni','θβąmca druǰəmca baṇdāmi','θβąmca druǰəmca niγne','θβąmca druǰəmca nižbarəm aδairi.naēməmca')
u('4.6','θrikarṣəm frakāraiieiti frāmraomi narəm aṣauuanəm','xṣuuaš.karṣəm frakāraiieiti xṣuuaš frāmraomi narəm aṣauuanəm','nauua.karṣəm frakāraiieiti nauua frā.mraomi narəm aṣauuanəm')
u('4.7','nāmə̄ni aēṣąm druǰinąm','nasūm.kərəta paiti ǰanaiti','ǰata karapanō ciθrīm','ǰāmāca mərətō saoca','yə̄ zaota zaraθuštrō','ərəγatat̰ haca daožauuāt̰','huuąm anu uštīm zaoṣəmca','yaθa kaθaca.hē zaoṣō')
u('4.8','pasca hū frāṣmōdāitīm','apāxəδra.naēməm ǰanaiti','pasca huuō nōit̰ uzuxṣiiamnō','nasūm stərəθβata snaiθiṣa','vīxrūmaṇtəm maire nāṣaite','mainiiauuanąm yazatanąm','xṣnaoθrāica frasastaiiaēca')
u('4.9','zaraθuštra aētəm mąθrəm','mā fradaxṣaiiō aniiāt̰','piθre vā puθrāi brāθre vā haδō.zātāi','āθrauuanāi vā θrāiiaone','haosraogaonō hudaēnō','yō hudaēnō aṣauua auruuō','vīspa karəṣō rāδaiieiti')
u('4.10','ahe raiia xᵛarənaŋhaca təm yazāi surunuuata yasna','hauruuatātəm aməṣəm spəṇtəm zaoθrābiiō','hauruuatātəm aməṣəm spəṇtəm yazamaide',HG,PE)
u('4.11',YAV+' '+S2,'yasnəmca ⟨vahməmca aoǰasca zauuarəca⟩ āfrīnāmi '+HV,AV,AR,HZ,JM,KM,AV)
