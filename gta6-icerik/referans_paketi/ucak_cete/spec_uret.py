import json
S='/tmp/claude-0/s/794347308147/scratchpad'; R='/home/user/slicers/gta6-icerik/referans_paketi/ucak_cete/'
SRC={k:f'{S}/ucak/src/{k}.mp4' for k in 'uJAYHC'}
G=lambda x:f'eq=gamma={x}:contrast=1.08:saturation=1.15'
L=lambda m,k=1.15:f'eq=contrast={1/m:.2f}:brightness={(1/m-1)/2:.3f}:gamma={k}:saturation=1.25'
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
w=json.load(open(R+'words_raw.json'))
rep=[("Ci Ti Ey Six'te".split(),"GTA 6'te"),("Birinci deneme:".split(),"1. deneme:"),("Üçüncü ve dördüncü:".split(),"3. ve 4.:"),("iki mil".split(),"2 mil"),("seksen kırk altı,".split(),"8046,"),("dokuz bin altı yüz dolar".split(),"9.600 dolar"),("dört yıldız,".split(),"4 yıldız,")]
o=[];i=0
while i<len(w):
    for a,b in rep:
        if [x['text'] for x in w[i:i+len(a)]]==a: o.append({'text':b,'start':w[i]['start'],'end':w[i+len(a)-1]['end']}); i+=len(a); break
    else: o.append(w[i]); i+=1
for x in o:
    for a in('Little','Shipping'): x['text']=x['text'].replace(a,a.upper())
assert len(o)==len(w)-14,(len(o),len(w))
json.dump(o,open(R+'words.json','w'),ensure_ascii=False)
P=[('u',282.4,[160,12,440],1.9),('u',577.6,[225,12,410],3.4),('J',14.1,[250,0,960],5.0),('J',128.6,[380,0,900],7.4),('H',234.2,[330,0,900],9.55),
('J',8.3,[300,100,800],10.75),('J',19.0,[300,60,860],12.0),('J',44.5,[300,40,880],12.7),('Y',8.4,[375,180,1000],13.8),('Y',.2,[1000,100,900],15.3,G(1.3)),
('u',37.5,[150,12,460],16.9),('u',45.8,[140,60,340],18.2),('u',123.8,[120,12,330],20.15,G(1.25)),('u',102.3,[120,0,480],22.1),
('u',214.8,[150,12,460],23.5),('u',256.3,[150,12,440],24.9),('u',223.1,[0,12,340],26.1),('u',280.2,[130,0,480],27.0),('u',282.85,[170,12,420],27.8),('u',362.95,[200,12,430],29.4),
('u',512.0,[140,0,480],30.9),('u',519.5,[140,0,480],32.0),('u',523.1,[120,0,480],32.8),('u',525.85,[130,12,460],34.4),
('Y',191.2,[300,0,1000],36.8,L(.45)),('Y',197.6,[350,60,1200],38.2,G(1.35)),('Y',199.4,[350,60,1200],39.35,G(1.35)),('Y',222.8,[350,60,1200],40.8,G(1.15)),('u',710.2,[130,30,440],41.8),
('C',413.9,[440,0,840],42.8,G(1.15)),('J',47.6,[400,0,880],44.85),('J',329.0,[350,20,930],46.5),('u',716.0,[170,12,460],47.8),('u',779.1,[150,12,440],49.2),('u',786.3,[130,12,380],50.3),('u',805.0,[140,12,440],51.2),('u',809.6,[150,12,440],52.2)]
heads=[H(0,"ÇETEYİ UÇAKLA","SİLDİ!","GTA 6 · 6 DENEME",True),H(5.05,"POLİS","GELMEDİ Mİ?","SONUNU KİMSE ANLATMIYOR",True),
H(9.6,"HAVALİMANI","JETİ ÇALIYOR","YOLCU UÇAĞI"),H(12.05,"HEDEF · LITTLE CUBA","SABER YARD","ÇETE DEPOSU"),
H(15.35,"DENEME 1/6","ISKALADI","HEDEF KAÇTI"),H(18.3,"DENEME 2/6","KAPI AÇILMADI","UÇAKLA ÇAKILDI",True),H(22.12,"DENEME 3/6 · 4/6","PATLAMADI","UÇAK DEPOYA SAPLANDI"),
H(26.15,"DENEME 5/6","PATLADI AMA...","1 KİŞİ SAĞ KALDI"),H(29.45,"DENEME 6/6","2 MİL GERİDEN","HİZALA VE ATLA"),H(32.85,"DENEME 6/6","ÇETE SİLİNDİ!","HEPSİ BİRDEN",True),
H(34.45,"KASA ŞİFRESİ","8046","SABER SHIPPING YARD"),H(36.8,"KASADAN ÇIKAN","9.600 $","NAKİT"),H(39.4,"AVLUDAKİ KLASİK","ARABA SAĞLAM","CHERRY BOMB CHINO"),
H(41.82,"PEKİ YA","POLİS?","CEVAP GELİYOR",True),H(42.85,"UÇAĞI ÇALDIĞIN AN","4 YILDIZ","SAVAŞ UÇAKLARI PEŞİNDE",True),H(46.55,"KAÇIŞ","HELİKOPTER","ONU BULUYOR",True),H(49.2,"GANİMET ARABA","PARAMPARÇA","SON BU",True)]
sfx=[{'t':.6,'type':'boom','g':.3},{'t':15.35,'type':'beep','g':.15},{'t':18.3,'type':'beep','g':.15},{'t':21.0,'type':'boom','g':.2},{'t':22.12,'type':'beep','g':.15},{'t':27.1,'type':'boom','g':.28},{'t':33.0,'type':'boom','g':.32},{'t':35.4,'type':'ding','g':.28},{'t':37.45,'type':'ding','g':.25},{'t':44.1,'type':'beep','g':.18},{'t':50.3,'type':'boom','g':.24}]
shots=[];pe=0
for s,t,c,e,*z in P:
    W,Hh=(1280,720) if s in'JHC' else (640,360) if s=='u' else (1920,1080)
    assert e>pe and c[0]+c[2]<=W and c[1]+round(c[2]*.75)<=Hh,(s,t,c); pe=e; d={'s':s,'t':t,'crop':c,'end':e}
    if z: d['eq']=z[0]
    shots.append(d)
json.dump({'voice':R+'Ucak_Cete_Nil.mp3','words':R+'words.json','tempo':1.0,'music':S+'/st/music.mp3','music_vol':.3,'src':SRC,'out':S+'/ucak/out/GTA6_Ucak_Cete.mp4','tail':.5,'shots':shots,'heads':heads,'sfx':sfx},open(R+'spec.json','w'),ensure_ascii=False,indent=1)
