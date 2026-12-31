# text_kh_auto.txt に、0節（小活字のパーザンド）・結びの節・回数印・刻限の注記を足して text_kh.txt を作る
import re
def rd(f): return dict(re.findall(r'^\[([^\]]+)\]\n(.*?)\n(?=\n\[|\Z)',open(f,encoding='utf-8').read(),re.S|re.M))
T=rd('text_kh_auto.txt')
AV='aṣəm vohū ⟨vahištəm astī\nuštā astī uštā ahmāi\nhiiat̰ aṣāi vahištāi aṣəm⟩'
YAV='yaθā ahū vairiiō ⟨aθā ratuš aṣāt̰cīt̰ hacā\nvaŋhə̄uš dazdā manaŋhō š́iiaoθananąm aŋhə̄uš mazdāi\nxṣaθrəmcā ahurāi ā yim drigubiiō dadat̰ vāstārəm⟩'
PATa='əž haravistīn dušmat dužūxt dužvarəšt mən pa gə̄θī minīt̰\nvaem guft vaem kard vaem ǰast vaem bun būt̰ əstət̰\nəž ą gunāhihā manišnī gaβəšnī kunišnī\ntanī ruuąnī gə̄θī mainiiuąnī\nōxe aβāxš pašə̄mą pa sə gaβəšnī'
PATs='əž hamā gunāh ⟨patit pašə̄mąnōm\n'+PATa+'⟩ pa patit hōm'
NAM='pa nąm ⟨i yazdą\nhōrməzd i xᵛadāe i aβazūnī gurz xᵛarahe⟩ aβazāiiāt̰'
T['Kf.1']='aṣəm vohū vahištəm astī\nuštā astī uštā ahmāi\nhiiat̰ aṣāi vahištāi aṣəm'
T['Kf.2']='yaθā ahū vairiiō aθā ratuš aṣāt̰cīt̰ hacā\nvaŋhə̄uš dazdā manaŋhō š́iiaoθananąm aŋhə̄uš mazdāi\nxṣaθrəmcā ahurāi ā yim drigubiiō dadat̰ vāstārəm'
T['NkB.0']='hōrməzd i xᵛadāe (si bār)\nāharman aβādišāhą dūr aβāž dāštār zat̰ škasta bāt̰\nāharman də̄βą drūžą jāduuą daruuaṇdą kīką karafą\nsāstārą gunāhkārą āšmōgą daruuaṇdą dušmaną fariią zat̰ škasta bāt̰\ndušpādišāhą aβādišāhą bāt̰\ndušmaną stuh bāt̰\ndušmaną aβādišāhą bāt̰\nhōrməzd i xᵛadāe\nəž hamā gunāh patit pašə̄mąnōm\n'.replace('jāduuą','ǰāduuą')+PATa+' pa patit hōm'
T['SrB.0']='pa nąm i yazdą\nhōrməzd i xᵛadāe aβazūnī gurz xᵛarahe aβazāiiāt̰\nsrōš i tagī i tan farmąn i škaft zīn i zīn aβazān i sālār i dąmą i hōrməzd bə̄ rasāt̰\n'+PATs
T['Ny1.0']='pa nąm i yazdą\nstāem zbāem dādār hōrməzd i raiiōmaṇd i xᵛarahemaṇd i harvisp āgāh\ni kardagār i xᵛadāβāṇdą xᵛadāβaṇd i pādišāh bar hamā pādišāhą\ni nagāhdār i xᵛālīk i maxlūk arizk rōžī dahiṇda\ni kādir u kavī u kadīm i baxšāiṇda i baxšāišgār i mihirbą\ntuuąnā u dānā u pāk parβardagār ādil\npādišāhī i θō bə̄zavāl bāšat̰\nhōrməzd i xᵛadāe i aβazūnī gurz xᵛarahe aβazāiiāt̰\nxᵛaršə̄t̰ i amarg i raiiōmaṇd i auruuaṇd asp\n'+PATs
T['Ny2.0']='pa nąm i yazdą\nhōrməzd i xᵛadāe i aβazūnī gurz xᵛarahe aβazāiiāt̰\nmihir i frāgaiiōt̰ i dāβar i rāst\n'+PATs
for k,x in (('Ny3.0','māh i buxtār'),('Ny4.0','arduī sūr bānō bə̄ rasāt̰'),('Ny5.0','ātaš i bahirām ādar i frā')): T[k]=NAM+'\n'+x+'\n'+PATs
HU='humatanąm ⟨hūxtanąm huuarštanąm\niiadacā aniiadacā\nvərəziiamnanąmcā vāuuərəzananąmcā\nmahī aibī.ǰarətārō\nnaē-naēstārō yaθənā vohunąm mahī⟩ (du bār)'
YY='yasnəmca vahməmca aoǰasca zauuarəca āfrīnāmi\n'
def tail(mid,end=True): return YAV+' (du bār)\n'+YY+mid+'\n'+AV+'\naθa ǰamiiāt̰ yaθa āfrīnāmi\n'+HU+('\n'+YAV+' (bīst yak bār)\n'+AV+' (duāzdah bār)' if end else '')
T['A1.13']=tail('dahmaiiå vaŋhuiiå āfritōiš\nuγrāi dāmōiš upamanāi',False)
F2='aṣāunąm frauuaṣinąm uγranąm aiβiθūranąm\npaoiriiō.t̰kaēṣanąm frauuaṣinąm\nnabānazdištanąm frauuaṣinąm'
T['A2.6']=tail('ahurahe mazdå raēuuatō xᵛarənaŋuhatō\naməṣanąm spəṇtanąm\ngāθābiiō spəṇtābiiō ratuxṣaθrābiiō aṣaonibiiō\nahunauuaitiiå gāθaiiå\nuštauuaitiiå gāθaiiå\nspəṇtā.mainiiə̄uš gāθaiiå\nvohu.xṣaθraiiå gāθaiiå\nvahištōištōiš gāθaiiå\n'+F2)
T['A3.19']=tail('raθβąm aiiaranąmca asniianąmca māhiianąmca yāiriianąmca sarəδanąmca\nyasnāica vahmāica xṣnaoθrāica frasastaiiaēca\nraθβō bərəzatō yō aṣahe\nraθβąm aiiaranąmca asniianąmca māhiianąmca yāiriianąmca sarəδanąmca\nraθβąm vīspe mazištanąm\nyōi həṇti aṣahe ratauuō\nhāuuanīm paiti ratūm\nmaiδiiōi.zarəmaiiehe raθβō\nmaiδiiōiṣəmahe raθβō\npaitišhahiiehe raθβō\naiiāθrimahe raθβō\nmaiδiiāiriiehe raθβō\nhamaspaθmaēdaiiehe raθβō')
T['A4.10']=tail('ahurahe mazdå raēuuatō xᵛarənaŋuhatō\naməṣanąm spəṇtanąm aṣahe vahištahe\nāθrasca ahurahe mazdå puθra\nvīspaēṣąm yazatanąm aṣaonąm mainiiauuanąm gaēθiianąm\n'+F2)
T['NkB.1']='xṣnaoθra ahurahe mazdå\ntarōidīti aŋrahe mainiiə̄uš\nhaiθiiāuuarštąm hiiat̰ vasnā fəraṣōtəməm\nstaomi aṣəm\n'+AV+'\n'+YAV+' (du bār)\n'+AV
T['NkB.2']='ǰasa mē auuaŋhe mazda (si bār)\nmazdaiiasnō ahmi mazdaiiasnō zaraθuštriš\nfrauuarānē āstūtascā frauuarətascā\nāstuiiē humatəm manō\nāstuiiē hūxtəm vacō\nāstuiiē huuarštəm š́iiaoθanəm\nāstuiiē daēnąm māzdaiiasnīm …\naēṣā astī daēnaiiå māzdaiiasnōiš āstūitiš\n'+AV
for k,v in list(T.items()):
    v=v.replace('dušārm rā','dušārəm rā').replace('haxrāniuuāitīm','haθrāniuuāitīm').replace('aidī.ǰarətārō','aibī.ǰarətārō').replace('ǰasa mē auuaŋhe ⟨mazda⟩ (si bār)','ǰasa mē ⟨auuaŋhe mazda⟩ (si bār)').replace('rasąnāt̰.)','rasąnāt̰').replace('vahištahe.','vahištahe')
    T[k]=v
OR='Kf NkB SrB Hb Ny1 Ny2 Ny3 Ny4 Ny5 G1 G2 G3 G4 G5 S1 S2 A1 A2 A3 A4'.split()
K=sorted(T,key=lambda k:(OR.index(k.split('.')[0]),int(re.match(r'\d+',k.split('.')[1])[0]),k))
if __name__=='__main__':
    open('text_kh.txt','w',encoding='utf-8',newline='\n').write('\n'.join(f'[{k}]\n{T[k]}\n' for k in K))
    for b in OR:
        a=sorted({int(re.match(r'\d+',k.split('.')[1])[0]) for k in K if k.split('.')[0]==b}); print(b,a[0],a[-1],'欠け',[i for i in range(a[0],a[-1]) if i not in a],end=' | ')
    s=''.join(T.values()); print('\n括弧',s.count('⟨'),s.count('⟩'),'節',len(T))
