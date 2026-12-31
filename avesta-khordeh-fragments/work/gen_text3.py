# 小活字の結び（Ny1.19, 2.17, 3.12, 4.11, 5.20）を底本の画像どおりに直す: gen_text2.py の後に実行
import re
s=open('text_kh.txt',encoding='utf-8').read()
AV='aṣəm vohū ⟨vahištəm astī\nuštā astī uštā ahmāi\nhiiat̰ aṣāi vahištāi aṣəm⟩'
E1='amāβaṇdī pərōžgarī dāt̰ dīn i vahə i mazdaiiasną\nāgāhī raβāī vāfrīṇgānī dāt̰\nhaft kə̄šβar zamī ə̄duṇ bāt̰\nmən ānō āβāiiat̰ šudan'
def cut(k): 
    m=re.search(r'\['+re.escape(k)+r'\]\n(.*?)\n\n(?=\[|$)',s+'\n\n',re.S); return m[1]
def put(k,v):
    global s; s=s.replace(f'[{k}]\n'+cut(k)+'\n',f'[{k}]\n'+v+'\n')
a=cut('Ny1.19'); i=a.index('gurz i raii'); j=a.index('dādār i gə̄hą dīn')
a='rōž māh gāh\nnamāž i dādār i gə̄hą dąmą\n'+a[a.index('xṣnaoθra'):i]+'gurz xᵛarahe aβazāiiāt̰\nxᵛaršə̄t̰ i amarg i raiiōmaṇd i auruuaṇd asp amāβaṇd pərōžgar\n'+E1+' (si bār)\n'+AV+'\n'+a[j:]
a=a.replace('gurz ⟨i raiiōmaṇd i⟩','gurz ⟨xᵛarahe aβazāiiāt̰\nxᵛaršə̄t̰ i amarg i raiiōmaṇd i⟩'); put('Ny1.19',a)
b=cut('Ny2.17'); b=b[:b.index('rōž ⟨māh')]+'rōž māh ⟨gurz xᵛarahe⟩ aβazāiiāt̰\nmihir i frāgaiiōt̰ i dāβar i rāst amāβaṇd ⟨pərōžgar\n'+E1+' (si bār)⟩\n'+AV+'\nmiθrəm vouru.gaoiiaoitīm yazamaide\n'+AV+'\nmihir ⟨i frāgaiiōt̰ i dāβar i⟩ rāst ⟨amāβaṇd pərōžgar\n'+E1+' (si bār)⟩\n'+AV
put('Ny2.17',b)
c=cut('Ny3.12'); m=re.search(r'⟩?\n?rōž māh',c); c=c[:m.start()]+'⟩\nrōž māh ⟨gāh\nnamāž i dādār i gə̄hą dąmą\nxṣnaoθra ahurahe⟩ mazdå\nnəmō ⟨ahurāi mazdāi\nnəmō aməṣaēibiiō spəṇtaēibiiō\nnəmō måŋhāi gaociθrāi\nnəmō paiti.dītāi nəmō⟩ paiti.dīti\n'+AV+'\ngurz xᵛarahe aβazāiiāt̰\nmāh i buxtār amāβaṇd ⟨pərōžgar\n'+E1+' (si bār)⟩\n'+AV+'\nmåŋhəm ⟨gaociθrəm aṣauuanəm aṣahe ratūm⟩ yazamaide\n'+AV+'\ngurz ⟨xᵛarahe aβazāiiāt̰⟩\nmāh i buxtār bə̄ rasāt̰\n'+AV
put('Ny3.12',c)
d=cut('Ny4.11'); d='rōž māh ⟨gurz xᵛarahe⟩ aβazāiiāt̰\narduī sūr bānō bə̄ rasāt̰ amāβaṇd ⟨pərōžgar\n'+E1+' (si bār)⟩\n'+d[d.index(AV):]
put('Ny4.11',d)
e=cut('Ny5.20'); i=e.index('gurz'); e='rōž māh ⟨gāh\nnamāž i dādār i gə̄hą dąmą\nxṣnaoθra ahurahe mazdå⟩\nnəmasə.tē ⟨ātarš mazdå ahurahe\nhuδå⟩ mazišta yazata\n'+AV+'\ngurz xᵛarahe aβazāiiāt̰\nātaš i bahirām ādar i frā ādarą šāh i pərōžgar\nādar i gušasp ādar i xᵛardāt̰ ādar i buržīn mihir\naβarə̄ ādarą u ātašą\nkə̄ pa dāt̰gāh nišāst əstəṇd\ngurz xᵛarahe aβazāiiāt̰\nmainiiō kardō amāβaṇd ⟨pərōžgar\n'+E1+'⟩\n'+e[e.index(AV,i):]
put('Ny5.20',e)
s=re.sub(r'\n?kərba mažd gunāh guzārašni rā kunōm ašahī ruuą\ndušārəm rā ham⟩ kərbaī ⟨i hamā','⟩\nkərba ⟨mažd gunāh guzārašni rā kunōm ašahī ruuą\ndušārəm rā ham kərbaī i hamā',s)
h=cut('Hb.1'); put('Hb.1',h.replace('daēuui druxš','daēuuī druxš').replace('astuuaitiš','astuuaitīš'))
s=s.replace('⟨⟩','').replace('⟩⟩','⟩')
open('text_kh.txt','w',encoding='utf-8',newline='\n').write(s); print(s.count('⟨'),s.count('⟩'))
d=0
for i,ch in enumerate(s):
    d+=(ch=='⟨')-(ch=='⟩')
    if d not in(0,1): print('!',s[i-60:i+10]); break
