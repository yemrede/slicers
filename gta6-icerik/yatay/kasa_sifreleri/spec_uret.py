"""Kasa şifreleri yatay video: spec + 5 sn tablo boşluğu eklenmiş ses/altyazı üretir."""
import json,subprocess,os
D=os.path.dirname(os.path.abspath(__file__)); K='/tmp/claude-0/s/794347308147/scratchpad/kasa/'; O=K+'out/'; os.makedirs(O,exist_ok=True)
w=json.load(open(D+'/words.json')); CUT,GAP=206.75,5.2
subprocess.run(['ffmpeg','-y','-v','error','-i',D+'/Kasa_Sifreleri_Nil.mp3','-filter_complex',f'[0]atrim=0:{CUT},apad=pad_dur={GAP}[a];[0]atrim={CUT},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1','-ar','44100','-c:a','pcm_s16le',O+'ses.wav'],check=True)
for x in w:
    if x['start']>CUT: x['start']+=GAP; x['end']+=GAP
at=lambda i:round(w[i]['start'],3); END=w[-1]['end']
LT=lambda m,k=1.15:f'eq=contrast={1/m:.2f}:brightness={(1/m-1)/2:.3f}:gamma={k}:saturation=1.2'
G=lambda x:f'eq=gamma={x}:contrast=1.06:saturation=1.12'
CR=dict(L=[0,90,1740],N=[180,115,1490],T=[180,115,1490],W=[0,0,1740],X=[0,0,1740],C=[0,0,1740],V=[0,0,1160],Q=[0,0,1640],E=[0,100,1690],G=[0,100,1740],B=[0,0,1300])
d1,d2,g=LT(.62),LT(.52,1.05),G(1.1)
S=[(0,'L',18.2,d1),(7,'N',19.5,d1),(11,'L',285.5,d1),(18,'C',194.5,d2),(22,'L',44.5,d1),(24,'L',.5,None),(28,'Q',30.3,d1),(34,'G',217,d1),
(42,'W',27,g),(46,'V',89,g),(53,'W',142,g),(55,'P',107.5,g),(58,'P',143,g),(62,'P',150,g),
(65,'V',8,None),(70,'V',45,g),(74,'W',21,g),(76,'W',55,g),(78,'W',224,d1),(82,'N',14.5,G(1.3)),(84,'N',18.5,G(1.3)),(89,'N',26.5,G(1.3)),
(92,'V',27,g),(94,'L',101,None),(96,'V',134,d1),(98,'N',47.3,d1),(101,'N',52.5,d2),(106,'V',67,G(1.7)),(113,'L',117,d1),
(117,'L',151.5,None),(119,'L',156.5,g),(122,'L',161.5,g),(127,'N',77.2,G(1.4)),(132,'N',82.6,d2),
(137,'L',2.5,None),(139,'L',5.5,None),(143,'L',9.2,G(1.4)),(148,'L',11.6,d1),(151,'L',17,d1),
(157,'X',5,None),(159,'X',47,g),(165,'X',34,g),(167,'L',57,d1),(170,'N',471.3,d1),(174,'L',62.5,d2),
(179,'L',77,None),(181,'L',80,None),(185,'L',83.5,d2),(189,'L',88.7,d2),
(194,'L',26.5,None),(196,'L',29.3,None),(199,'L',32.5,G(1.3)),(202,'L',35.2,d1),(207,'L',41.5,G(1.4)),(214,'N',403,None),
(221,'T',3,None),(223,'T',12.3,g),(225,'T',33,G(1.4)),(228,'T',78.5,d2),(233,'T',71.5,G(1.4)),(238,'T',88,G(1.4)),
(242,'L',343.5,None),(244,'L',346,None),(249,'N',177.4,d1),(253,'N',181.7,d2),
(258,'L',292.3,None),(262,'L',294.3,None),(266,'L',268,None),(268,'L',270,None),(272,'L',283,d1),(276,'L',286.8,d1),
(282,'L',236.8,None),(286,'L',239.5,None),(292,'L',242.7,g),(296,'L',245.7,g),(300,'L',247.6,g),(304,'L',259.2,g),(309,'L',261.8,g),
(314,'L',212.5,None),(317,'N',225,None),(319,'L',218.3,d1),(321,'L',222.5,d2),
(326,'L',316,None),(329,'L',318.5,None),(331,'L',324,d1),(336,'L',329.6,d1),(340,'Y',223,g),
(346,'L',294.2,None),(349,'L',296.2,None),(353,'N',291.3,d1),(357,'L',301.8,d1),(360,'L',303.8,d2),
(365,'L',185,None),(368,'N',256,None),(370,'L',188,None),(373,'N',267.2,d1),(379,'L',195.5,d2),
(384,'C',6.8,None),(387,'C',75.5,g),(391,'C',194.8,d2),
(396,'P',.5,g),(400,'M',95,g),(404,'M',149.5,d1),(408,'B',3,G(1.2)),(414,'M',94,g),(418,'P',46.5,G(1.4)),(422,'N',95,None),(427,'N',106.8,d1)]
S2=[(431,'Q',.3,None),(435,'Q',2.5,None),(438,'Q',10.6,g),(442,'Q',17,g),(446,'Q',23.5,G(1.2)),(452,'Q',44.5,d1),(457,'Q',40.5,G(1.3)),(460,'Q',58.5,G(1.3)),
(462,'R',24.5,None),(465,'R',42,g),(470,'R',50.5,g),(474,'R',151.5,g),(478,'R',154.2,d1),(481,'R',13,g),(485,'R',177,g),
(490,'G',4,None),(492,'G',8.5,None),(495,'G',159.5,G(1.3)),(500,'G',179.5,G(1.4)),(506,'E',38.8,g),(510,'E',113,None,[300,180,1340]),(516,'G',103.3,g),(520,'G',109,g),(523,'G',53,g),(526,'G',71.8,G(1.3)),(528,'G',83,None),(531,'E',114.4,None,[300,180,1340]),(533,'G',174.8,G(1.5)),(538,'G',183,d1),(544,'G',199.3,G(1.5)),(548,'G',205,G(1.5)),(552,'H',131,LT(.45,1.4))]
src={k:K+f'src/{k}.mp4' for k in 'LNTWXCVQEGBMPRHY'}
shots=[]
def add(LST,end):
    for j,(i,k,t,q,*cr) in enumerate(LST):
        e=at(LST[j+1][0]) if j+1<len(LST) else end
        x=dict(s=k,t=t,end=round(e,3))
        if CR.get(k): x['crop']=CR[k]
        if cr: x['crop']=cr[0]
        if q: x['eq']=q
        shots.append(x)
add(S,CUT); shots.append(dict(s='L',t=18,end=at(431),crop=CR['L'],eq=d1)); add(S2,END+.6)
A=[(74,84,'KINGPIN BOWLING','ARKA OFİSTE','PORT GELLHORN','0300'),(92,101,'BROOKS BOATWORKS','BİLARDOLU ODADA','PORT GELLHORN','6823'),(117,132,'LA CASCARA MOTEL','ÜST KAT: "KEEP OUT"','PORT GELLHORN','6969'),
(137,148,'NOVA AUTO','OFİSTE','HAMLET','7777'),(157,174,'SUNRISE RV PARK','İSKELEDEKİ DEPODA','COTTONMOUTH GÖLÜ','6769'),(179,189,'WATSON BAY EVİ','MUTFAKTA','WATSON BAY','1819'),(194,202,'PALMER BALIK DEPOSU','ÜST KATTA','WATSON BAY YAKINI','1886'),
(221,228,'THIRSTY WOLF','MOTORCU BARI','BELVILLE','1982'),(242,253,'FARM FIX','ÜST KATTAKİ OFİS','BELVILLE KUZEYİ','2121'),(266,272,"JANJAK'IN GARAJI",'GARAJIN İÇİNDE','LA PERLE','4444'),(282,309,'KAÇAK AYAKKABI','SARI BİNA, DAİRE 12','LA PERLE','4124'),
(314,321,'CASA GUARDIA','ESKİ BİNADA','LITTLE CUBA','1965'),(326,336,'SABER SHIPPING YARD','NEHİR KENARINDA','LITTLE CUBA','8046'),(346,360,'SABER SHIPPING FACILITY','BAŞKA BİR YER!','BALSERO','1122'),(365,379,'LEONIDA CARRIER','ARKA OFİSTE','BALSERO','9256'),(384,391,'CHATFIELD DEPOSU','OFİSTE','WAXMAN ADASI','5800')]
H=[dict(l1='GTA 6',l2='16 KASA ŞİFRESİ',pill='+ 3 GİZLİ KAPI',**{'from':0}),dict(l1='GTA 6',l2='60.000$ MÜCEVHER',pill='SONDA',**{'from':at(28)}),dict(l1='BAŞLAMADAN',l2='SESSİZ GİR',pill='KURAL 1',**{'from':at(42)}),dict(l1='BAŞLAMADAN',l2='KASAYI PATLATMA!',pill='KURAL 2',red=True,**{'from':at(55)}),dict(l1='PORT GELLHORN',l2='3 KASA',pill='KOLT ÇETESİ',**{'from':at(65)})]
for n,(i,r,a,b,c,k) in enumerate(A,1): H.append(dict(l1=a,l2=b,pill=c,badge=f'{n}/16',code=k,reveal=at(r)+.35,**{'from':at(i)}))
H+=[dict(l1='EN KALABALIK BÖLGE',l2='VICE CITY',pill='7 KASA',**{'from':at(258)}),dict(l1='DÜKKAN VE BANKALAR',l2='ŞİFRE DEĞİŞİYOR',pill='EZBER İŞE YARAMAZ',red=True,**{'from':at(396)}),dict(l1='CARTER MINING',l2='YEŞİL NOTA BAK',pill='KAYIKHANE',**{'from':at(422)}),dict(l1='GTA 6',l2='3 GİZLİ KAPI',pill='SONUNCUSU EN BÜYÜĞÜ',**{'from':at(431)}),
dict(l1='DOLPHIN DRIVE',l2='ÖRÜMCEK COQUETTE',pill='KEY LENTO',badge='KAPI 1/3',code='092319',reveal=at(446),**{'from':at(435)}),dict(l1='RED APPLE BAHÇESİ',l2='KLASİK KAMYONET',pill='PORT GELLHORN KUZEYİ',badge='KAPI 2/3',code='360782',reveal=at(474),**{'from':at(462)}),
dict(l1='EVERGREEN KULÜBESİ',l2='EN BÜYÜK ÖDÜL',pill='TALLALOKO GÖLÜ',badge='KAPI 3/3',code='7304',reveal=at(539),**{'from':at(490)}),dict(l1='EVERGREEN KULÜBESİ',l2='2 FOTOĞRAF ŞART',pill='ÖNCE 2. BÖLÜMÜ BİTİR',badge='KAPI 3/3',code='7304',reveal=at(539),red=True,**{'from':at(506)}),dict(l1='EVERGREEN KULÜBESİ',l2='60.000$+ MÜCEVHER',pill='DEĞER HİKÂYEYE GÖRE DEĞİŞİR',badge='KAPI 3/3',code='7304',reveal=at(539),**{'from':at(544)})]
out=[]; UP={'Kingpin':'KINGPIN','Bowling.':'BOWLING.','Bowling':'BOWLING','Sunrise':'SUNRISE','Thirsty':'THIRSTY','Vice':'VICE','City,':'CITY,','Little':'LITTLE',"Cuba'daki":"CUBA'DAKİ",'Guardia.':'GUARDIA.','Shipping':'SHIPPING','Facility.':'FACILITY.','Leonida':'LEONIDA','Carrier':'CARRIER','Mining':'MINING','Dolphin':'DOLPHIN',"Drive'daki":"DRIVE'DAKİ",'Fix':'FIX',"Belville'in":"BELVILLE'İN",'Chatfield':'CHATFIELD'}
i=0
while i<len(w):
    x=dict(w[i])
    if i==0: x.update(text="GTA 6'te",end=w[3]['end']); i=3
    elif x['text']=='Ar': x.update(text='RV',end=w[i+1]['end']); i+=1
    else: x['text']=UP.get(x['text'],x['text'])
    out.append(x); i+=1
json.dump(out,open(O+'words.json','w'),ensure_ascii=False)
names=['KINGPIN BOWLING','BROOKS BOATWORKS','LA CASCARA MOTEL','NOVA AUTO','SUNRISE RV PARK','WATSON BAY EVİ','PALMER BALIK DEPOSU','THIRSTY WOLF','FARM FIX',"JANJAK'IN GARAJI",'KAÇAK AYAKKABI, DAİRE 12','CASA GUARDIA','SABER SHIPPING YARD','SABER SHIPPING FACILITY','LEONIDA CARRIER','CHATFIELD DEPOSU']
sp=dict(voice=O+'ses.wav',words=O+'words.json',tempo=1.0,music='/tmp/claude-0/s/794347308147/scratchpad/st/music.mp3',music_vol=.22,lufs=-14,src=src,out=O+'GTA6_Kasa_Sifreleri_Yatay.mp4',tail=.5,shots=shots,heads=sorted(H,key=lambda h:h['from']),
 table={'from':CUT,'until':at(431)-.05,'l1':'16 KASA ŞİFRESİ','l2':'DURDUR, EKRAN GÖRÜNTÜSÜ AL','items':[[n+1,names[n],a[5]] for n,a in enumerate(A)]},
 sfx=[dict(t=at(a[1])+.35,type='ding',g=.16) for a in A]+[dict(t=CUT,type='boom',g=.25)]+[dict(t=at(i),type='kaching',g=.18) for i in (446,474,539)])
json.dump(sp,open(D+'/spec.json','w'),ensure_ascii=False,indent=1)
t=0
for s in shots:
    if s['end']-t<.6: print('kısa',s,round(s['end']-t,2))
    t=s['end']
print(len(shots),'plan',round(t,1),'sn; en uzun',max(round(b['end']-a['end'],1) for a,b in zip(shots,shots[1:])))
