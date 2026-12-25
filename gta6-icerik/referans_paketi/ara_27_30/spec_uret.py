import json,sys
S='/tmp/claude-0/s/794347308147/scratchpad'; R='/home/user/slicers/gta6-icerik/referans_paketi/ara_27_30/'
SRC={'t':S+'/ara/src/thrax.mp4','h':S+'/ara/src/hayvan.mp4','k':S+'/ara/src/kursun1.mp4','n':S+'/ara/src/tank1.mp4','z':S+'/ara/src/hz.mp4','g':S+'/ara/src/siginak.mp4'}
G=lambda x:f'eq=gamma={x}:contrast=1.05:saturation=1.1'
SL=lambda f,q='':(q+',' if q else '')+f'setpts={f}*PTS,fps=30'
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
def words(n,rep):
    w=json.load(open(R+n+'/words_raw.json')); o=[];i=0
    rep=[(a.split(),b) for a,b in rep]; used=set()
    while i<len(w):
        for j,(a,b) in enumerate(rep):
            if [x['text'] for x in w[i:i+len(a)]]==a:
                o.append({'text':b,'start':w[i]['start'],'end':w[i+len(a)-1]['end']}); i+=len(a); used.add(j); break
        else: o.append(w[i]); i+=1
    miss=[rep[j] for j in range(len(rep)) if j not in used]; assert not miss,(n,miss)
    json.dump(o,open(R+n+'/words.json','w'),ensure_ascii=False); print(n,' '.join(x['text'] for x in o))
def make(n,out,P,heads,sfx,rep):
    words(n,rep); shots=[]; pe=0
    for s,t,c,e,*q in P:
        assert e>pe,(n,t); pe=e
        d={'s':s,'t':t,'crop':c,'end':e}
        if q and q[0]: d['eq']=q[0]
        shots.append(d)
    json.dump({'voice':R+n+'/ses_nil_raw.mp3','words':R+n+'/words.json','tempo':1.0,'music':S+'/st/music.mp3','music_vol':.3,'src':SRC,'out':S+f'/ara/out_{n}/{out}.mp4','tail':.5,'shots':shots,'heads':heads,'sfx':sfx},open(R+n+'/spec.json','w'),ensure_ascii=False,indent=1)
A=[386,125,1146]; F=[300,0,1313]; g3=G(1.3)
make('thrax','GTA6_Thrax_Bedava',[
('t',318.9,[600,0,1313],1.9,G(1.2)),('t',326.3,F,3.4),('t',330.2,F,6.4,G(1.15)),('t',297,A,8.6),('t',303,A,10.5),
('t',88.3,[370,80,1206],12.9,G(1.15)),('t',153.3,[300,80,1206],14.88),('t',203,[350,80,1206],16.3,G(1.2)),('t',129.3,[300,80,1206],18.95,g3),
('t',236,[700,125,1146],20.6),('t',243,A,21.9,G(1.2)),('t',247,A,23.9,g3),('t',252.4,A,25.95,g3),('t',255.0,[740,240,700],27.97,g3),
('t',278.3,F,30.3,g3),('t',287.6,[400,125,1146],31.85),('t',299,A,33.0,G(1.15)),('t',303.6,A,34.6),('t',320.4,[400,0,1313],36.03,G(1.2)),('t',323.2,[200,0,1313],37.55,G(1.2)),
('t',318.4,F,39.85,G(1.2)),('t',327.7,F,42.62),('t',331.4,F,44.95,G(1.15)),('t',334.0,F,47.55,G(1.2)),('t',326.2,F,49.0),('t',329.6,F,50.43,G(1.15)),
('t',150.2,[660,80,1206],52.58),('t',320.0,[500,0,1313],53.55,G(1.2))],
[H(0,"EN HIZLI ARABA","BEDAVA!","AMA TEK HATA 70.000$"),H(3.44,"TEK BİR HATA","70.000$ GİDER","SONUNDA AÇIKLIYORUM",True),H(6.56,"ANDREW NODE'UN","THRAX'I","STARFISH ISLAND"),
H(10.64,"1/4 · VICE BEACH","MAVİ İŞARETLER","15 TANE VAR"),H(16.34,"1/4 · WAiNK İLE","10 TANE TARA","TUVALET İŞARETLERİ"),H(18.97,"2/4 · GARAJA GİT","NOTU ÇEVİR","KONUM TELEFONUNA GELİYOR"),
H(23.93,"2/4 · KAPI ŞİFRESİ","8554013","NOTUN ARKASINDA"),H(28.01,"3/4 · BİLGİSAYARA BAK","STARFISH ISLAND","MALİKANENİN ADRESİ"),H(31.93,"3/4 · ÖNCE KAYIT AL","ARKADAN DOLAN","AYRI BİR SLOTA"),
H(34.65,"3/4 · KAPISI AÇIK","TAKİP CİHAZI YOK","BİN VE GİT"),H(37.57,"4/4 · SAKIN","MODİFİYE ETME","ÖZEL VERSİYON GİDİYOR",True),H(42.65,"70.000$'LIK HATA","KAYIT ÜCRETİ","TAM 70.000$",True),
H(47.57,"MOSES İLK ARABANI","BEDAVA KAYDEDER","TEK SEFERLİK HAK"),H(50.45,"O HAKKI","THRAX'A SAKLA","70.000$ CEBİNDE KALIR")],
[{'t':1.9,'type':'boom','g':.22},{'t':4.8,'type':'beep','g':.18},{'t':27.7,'type':'ding','g':.28},{'t':47.0,'type':'kaching','g':.3},{'t':52.6,'type':'ding','g':.28}],
[("Ci Ti Ey Six'in","GTA 6'nın"),("yetmiş bin dolara","70.000$'a"),("On beş","15"),("on tanesini","10 tanesini"),("sekiz beş beş,","855,"),("dört sıfır,","40,"),("bir üç.","13."),("yetmiş bin dolarlık","70.000$'lık"),("yetmiş bin.","70.000$.")])
C=[240,52,804]; M=[240,60,790]; g4=G(1.4)
make('hayvan','GTA6_4_Efsane_Hayvan',[
('h',309.0,C,1.95,G(1.15)),('h',347.0,C,3.7,g4),('h',477.0,C,4.9),('h',788.8,C,6.08),('h',717.2,[0,52,804],9.1,G(1.6)),
('h',835.5,[360,50,760],11.4),('h',839.6,[320,50,730],13.55),('h',437.2,[400,52,804],15.2),('h',471.2,C,17.05),('h',311.0,C,19.75),('h',478.4,C,20.85),
('h',755.4,C,22.55,G(1.15)),('h',731.2,[290,60,790],24.15),('h',770.4,C,26.4),('h',788.6,C,28.05),
('h',474.0,C,29.85),('h',425.0,M,31.25),('h',485.7,C,32.76,G(1.2)),('h',283.6,C,35.1,g3),('h',274.6,M,38.33),('h',308.9,C,39.9,G(1.15)),
('h',320.3,C,41.25,g3),('h',317.0,C,42.25,g3),('h',820.2,[400,50,780],43.5),('t',40.3,[560,80,1206],46.85,G(1.5)),('h',441.0,C,48.68),
('h',351.0,[200,52,804],50.72,g4),('h',334.4,M,52.5),('h',347.0,C,54.38,g4),('h',384.0,[390,60,740],56.8,'eq=gamma=1.45:contrast=1.2:saturation=1.2')],
[H(0,"SADECE 4 HAYVAN","90.000$'A YAKIN","GTA 6 · EFSANE AV"),H(6.16,"YANLIŞ YERDEN VURMA","PARA ERİYOR","HAYVAN BOZULUYOR",True),H(9.2,"ÖNCE · BÖLÜM 2","COFFEE BREAK","SONRA JASON'LA BRET'E GİT"),
H(13.68,"İLK GÖREVDE","SM-69 TÜFEĞİ","BRET VERİYOR"),H(17.12,"KURAL BASİT","TEK ATIŞ","KAFA YA DA KALP"),H(20.96,"1/4 · HOWE DAIRY","BEYAZ TİLKİ","18.000$'A KADAR"),
H(28.24,"2/4 · WILD HOG POINT","YABAN DOMUZU","18.000$"),H(32.8,"3/4 · LEAF LINKS","GOLF TİMSAHI","4. DELİĞİN YANI"),H(38.36,"3/4 · GOLF TİMSAHI","25.000$","LEAF LINKS"),
H(40.0,"3/4 · TAŞIMA","FOTOĞRAF ÇEK","BRET KENDİSİ ALIYOR"),H(43.68,"DİKKAT · YAĞMURDA","HİÇBİRİ ÇIKMAZ","EVDE UYU, HAVA AÇSIN",True),H(48.8,"4/4 · EN PAHALISI","DEV TİMSAH","COTTONMOUTH GÖLÜ'NÜN BATISI"),H(54.48,"4/4 · TEK BAŞINA","28.000$","DEV TİMSAH")],
[{'t':1.8,'type':'boom','g':.22},{'t':20.0,'type':'shot','g':.18},{'t':27.0,'type':'kaching','g':.25},{'t':32.1,'type':'kaching','g':.25},{'t':39.0,'type':'kaching','g':.25},{'t':44.4,'type':'beep','g':.18},{'t':55.9,'type':'kaching','g':.32}],
[("Ci Ti Ey Six'te","GTA 6'te"),("doksan bin dolara","90.000$'a"),("dört hayvan","4 hayvan"),("Bölüm İki'de","Bölüm 2'de"),("SM altmış dokuz","SM-69"),("on sekiz bin dolara","18.000$'a"),("on sekiz bin.","18.000$."),("dördüncü","4."),("yirmi beş bin dolara","25.000$'a"),("yirmi sekiz bin dolar.","28.000$.")])
K=[0,500,1080]; K0=[0,360,1080]; KB=[0,550,1080]
make('kursun','GTA6_Kursun_Gecirmez',[
('k',36.6,K,1.9),('k',17.0,KB,3.55),('k',30.5,K,4.7),('k',3.68,K,5.4),('k',50.2,K,6.95),
('k',47.7,K,9.4,G(1.3)),('k',44.0,K0,10.5),('k',46.55,K,12.0,SL(1.6,g3)),('k',50.0,K,13.86),('k',42.85,K,15.2,SL(1.4,g3)),('k',3.68,K,16.25,SL(1.35)),('k',50.4,K,17.9),
('k',66.3,K,19.6,SL(1.25,G(1.15))),('k',15.0,K0,22.0,g3),('k',66.6,K,23.12,G(1.15)),('k',11.9,K0,24.8,SL(2.2,G(1.15))),('k',13.0,KB,26.42,SL(2,G(1.6))),('k',70.05,KB,27.9,SL(1.25)),('k',71.7,KB,29.46,SL(1.5)),
('k',8.4,K,31.1,SL(2.5)),('k',17.0,KB,33.22),('k',14.1,K,34.98,SL(2)),('k',66.3,K,36.3,G(1.15)),
('k',30.4,K,37.4),('k',40.2,KB,39.48,SL(1.35)),('k',33.1,K0,41.98,SL(2)),('k',34.0,K0,43.18,SL(1.6)),('k',35.42,K0,45.55,SL(2.7)),
('k',36.6,K,48.28,SL(1.25)),('k',29.6,KB,49.52),('k',39.1,K,51.9),('k',68.05,K,52.72,SL(1.4))],
[H(0,"KURŞUN GEÇİRMEZ","SATILMIYOR!","ÇALMAN LAZIM"),H(4.8,"ŞU 3 ARABADAN","BİRİ TUZAK","DİKKATLİ SEÇ",True),H(7.12,"1/3 · TUZAK OLAN","ZORRUSSO","PEACOCK ESTATES",True),H(12.04,"1/3 · ZORRUSSO","KAYDI 87.000$","PEACOCK ESTATES",True),
H(13.88,"1/3 · CAMI KORUMUYOR","SADECE LASTİK","UZAK DUR",True),H(18.24,"2/3 · AMBROSIA","GAUNTLET","HOG STARS GARAJI"),H(23.2,"2/3 · KAPIYLA UĞRAŞMA","ÇATIDAN ATLA","CAMDAN İÇERİ"),
H(26.44,"2/3 · GAUNTLET","KAYDI 8.500$","TAKİP CİHAZI YOK"),H(29.48,"2/3 · DİKKAT","CAMLAR AÇIK","KAPATMAZSAN KORUMAZ",True),H(33.24,"2/3 · CAMLARI KALDIR","YÖN TUŞU SOL","BASILI TUT"),
H(36.36,"3/3 · ŞİFRELİ KAPI","STALLION","AMBROSIA'NIN BATISI"),H(42.04,"3/3 · YAN KAPI ŞİFRESİ","120113","AHŞAP GARAJ"),H(45.57,"3/3 · STALLION","CAM + LASTİK","İKİSİ DE DAYANIYOR"),H(48.32,"3/3 · TEK AÇIĞI","TAVANI","CAM VE LASTİK SAĞLAM",True),H(49.6,"3/3 · ALARMI VAR","HEMEN UZAKLAŞ","BİN VE GİT")],
[{'t':1.7,'type':'shot','g':.14},{'t':6.2,'type':'boom','g':.24},{'t':13.3,'type':'kaching','g':.25},{'t':17.1,'type':'shot','g':.16},{'t':28.9,'type':'kaching','g':.25},{'t':45.0,'type':'ding','g':.28},{'t':49.6,'type':'beep','g':.2}],
[("Ci Ti Ey Six'te","GTA 6'te"),("seksen yedi bin dolar.","87.000$."),("sekiz bin beş yüz dolar.","8.500$."),("bir iki sıfır,","120,"),("bir bir üç","113")])
N=[0,600,1080]; N2=[0,720,1080]; g=[0,330,1080]; g2=G(2.0)
make('silah','GTA6_Efsane_Silahlar',[
('n',.3,N,2.9),('n',10.6,N2,5.5),('g',4.0,g,6.75,G(1.2)),('g',80.15,g,7.9),('n',17.6,[0,560,1080],9.15,SL(1.3)),('g',64.6,g,10.85,G(1.2)),
('n',1.6,N,13.4),('n',19.85,[0,460,1080],15.78),('n',11.2,N2,17.35),('n',14.6,N2,19.33),
('z',350.1,[200,60,860],20.3),('z',351.35,[60,40,690],22.4,SL(1.7,G(1.8))),('z',353.0,[200,60,690],24.2,g2),('z',355.4,[330,60,690],26.44,g2),('z',363.4,[300,60,690],28.2,g2),
('z',358.2,[60,20,690],29.55,g2),('h',232.5,C,30.92,g4),('z',178.0,[0,0,690],32.35,G(1.7)),('z',161.0,[330,100,690],33.56,G(1.9)),
('z',162.6,[330,60,690],34.5,G(1.5)),('z',167.4,[330,0,690],36.18,G(1.3)),('z',176.6,[60,190,690],38.28,SL(2,G(1.4))),('z',175.75,[0,190,690],40.52,SL(2,G(1.5))),
('g',36.0,g,42.36,G(1.5)),('g',16.6,g,44.0),('g',21.0,g,46.1),('g',23.65,g,48.3,SL(1.4,G(1.15))),('g',33.4,g,50.18),('g',63.5,g,52.6,G(1.25)),('g',57.2,g,53.75,G(1.3)),('g',81.3,g,55.28)],
[H(0,"KIYIDAKİ BATIK TANK","KAPAĞINI AÇ!","İÇİNDE EFSANE VAR"),H(5.6,"EFSANE SİLAHLAR","4 YERDE BEDAVA","ÖLSEN DE KAYBOLMUYOR"),H(11.28,"1/4 · BATIK TANK","BOBCAT BIGHT","BOBCAT KEY SAHİLİ"),H(15.92,"1/4 · KAPAĞIN ALTINDA","COMBAT KNIFE","SOLDIER'S · EFSANE"),
H(19.44,"2/4 · PELICAN VALLEY","BATAKLIK KULÜBESİ","2 SİLAH BİRDEN"),H(24.32,"2/4 · VERANDADA","KESKİN NİŞANCI","İÇERİDE AĞIR TABANCA"),H(28.32,"2/4 · DİKKAT","TİMSAH DOLU","PELICAN VALLEY",True),
H(30.96,"3/4 · TEQUESTA","SUNRISE MOTEL","DEPOSUNA GİR"),H(33.6,"3/4 · DEPODA","TUVALET KÂĞIDI","ARKASINA BAK"),H(36.2,"3/4 · SUSTURUCULU","TÜFEK + BOMBAATAR","AYNI ODADA"),
H(40.56,"4/4 · EN DOLUSU","BALSERO","GRIFFIN ATIŞ ALANI"),H(46.12,"4/4 · HURDALIKTA","KARAVANI BUL","ÇATISI ANTENLE KAPLI"),H(48.36,"4/4 · KARAVANIN ALTI","GİZLİ SIĞINAK","KAPAKTAN İN"),H(50.2,"4/4 · İÇERİDE","HAFİF MAKİNELİ","EFSANE"),H(52.64,"4/4 · YANINDA","ROKETATAR","TAMAMEN BEDAVA")],
[{'t':3.9,'type':'boom','g':.22},{'t':8.4,'type':'ding','g':.25},{'t':17.4,'type':'ding','g':.28},{'t':28.5,'type':'beep','g':.16},{'t':49.3,'type':'boom','g':.24},{'t':53.8,'type':'boom','g':.26}],
[("Ci Ti Ey Six'te","GTA 6'te")])
