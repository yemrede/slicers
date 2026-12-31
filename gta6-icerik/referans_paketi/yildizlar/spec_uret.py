import json
S='/tmp/claude-0/s/794347308147/scratchpad'; B='/home/user/slicers/gta6-icerik/referans_paketi/yildizlar/'
g=lambda x:f'eq=gamma={x}:contrast=1.06:saturation=1.15'
D=g(1.4); N=g(1.1); M=g(1.2)
ZS=[1668,22,238,79]; ZH=[1112,14,159,53]
# (kaynak, sn, [x,y,w], bitiş, eq, yıldız büyütme)
P=[('U',240.2,[250,60,880],1.9,M,1),('U',242.1,[380,180,640],3.5,M,1),
('S',257.9,[800,0,1100],4.7,M,1),('N',696.2,[430,0,850],5.9,M,1),('N',310.3,[230,60,880],8.25,M,0),
('N',240.6,[370,0,900],9.8,M,1),('N',216.1,[420,0,860],11.55,N,1),('N',243.2,[370,0,900],13.5,M,1),('N',263.42,[230,30,880],14.75,M,1),
('S',57.2,[560,0,1046],16.5,D,1),('S',62.05,[560,0,1046],19.0,D,1),
('S',260.2,[500,60,1240],20.5,M,1),('S',248.3,[800,60,1110],22.35,M,1),('S',282.3,[560,60,1240],23.8,g(1.7),0),
('N',700.3,[500,0,780],25.2,g(1.6),0),('S',77,[0,0,1046],26.4,N,1),('N',62.2,[560,30,700],28.6,N,0),('U',249.1,[300,40,900],31.2,M,1),
('N',650.3,[330,60,880],33.05,M,0),('S',264.3,[500,0,1240],35.15,M,1),
('S',139.9,[240,20,1060],36.6,M,0),('S',124.3,[560,0,1110],37.9,M,0),('S',.05,[520,75,900],39.2,N,0),('S',2.6,[380,75,930],41.45,N,0),('S',169.05,[100,0,1110],42.1,M,0),
('U',257.6,[540,0,740],43.15,N,0),('S',95.15,[560,230,800],43.95,M,0),('S',133.3,[500,0,1110],44.8,D,0),('N',395.5,[250,30,880],45.85,M,0),
('U',233.3,[300,60,880],47.6,D,1),('N',54,[560,0,720],49.2,M,0),('N',55.6,[850,0,430],51.1,M,0),('S',284.7,[420,60,1240],53.97,g(1.3),1)]
H=lambda f,a,b,p,c=None:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if c=='r' else {'col':c} if c else {}))
GRI=(170,175,185); BEY=(255,255,255); YES=(70,235,110)
heads=[H(0,"KIRMIZI YILDIZ","KURTULMADIN!","GTA 6 · ARANMA SİSTEMİ",'r'),H(3.5,"YILDIZIN RENGİ","NE ANLATIYOR?","SONUNCUSU ALTIN DEĞERİNDE"),
H(8.28,"YILDIZ 1/5","GRİ","YOLDA YA DA SENİ KAYBETTİ",GRI),H(13.1,"HEMEN","KAÇ!","EN İYİ AN"),H(14.8,"YILDIZ 2/5","İÇİ BOŞ","SENİ TANIMIYORLAR",BEY),
H(19.05,"YILDIZ 3/5","DOLU BEYAZ","SENİ GÖRÜYORLAR",BEY),H(22.35,"ÖNCE","GÖZDEN KAYBOL","SONRA İZİNİ SİL"),
H(23.85,"YILDIZ 4/5","KIRMIZI","BÖLGE HÂLÂ TEHLİKELİ",'r'),H(28.6,"GÖRÜRLERSE","BAŞTAN BAŞLAR","KOVALAMACA",'r'),
H(31.25,"SENİ NASIL","TANIYORLAR?","YILDIZLARIN ALTINA BAK"),H(35.2,"ASKI","KIYAFETİN","SİMGE 1"),H(36.65,"ARABA","ARACIN","SİMGE 2"),H(37.95,"YÜZ","GÖRÜNÜŞÜN","SİMGE 3"),H(39.25,"İKİ KİŞİ","BİRLİKTESİNİZ","SİMGE 4"),
H(42.15,"KIYAFETİNİ","DEĞİŞTİR","ASKI SİLİNİR",YES),H(43.15,"ŞAPKA","TAK","YÜZ SİLİNİR",YES),H(43.95,"ARABAYI","BIRAK","ARABA SİLİNİR",YES),H(44.85,"JASON + LUCIA","AYRIL!","İKİ KİŞİ SİLİNİR",YES),H(45.85,"SİMGELER","SİLİNİYOR","TEK TEK",YES),
H(47.65,"YILDIZ 5/5","İÇİ BOŞ KIRMIZI","ARTIK TANIMIYORLAR",'r'),H(51.1,"POLİSİN YANINDAN","GEÇ GİT!","YENİ SUÇ İŞLEME",YES)]
s=lambda t,y,v:{'t':t,'type':y,'g':v}
sfx=[s(.1,'boom',.28),s(2.4,'boom',.24)]+[s(t,'beep',.16) for t in(8.4,14.9,19.15,23.95,47.75)]+[s(28.7,'boom',.24)]+[s(t,'ding',.18) for t in(42.2,43.2,44,44.9)]+[s(51.15,'kaching',.26)]
w=json.load(open(B+'words.json')); i=next(i for i,x in enumerate(w) if x['text']=='Ci')
if i: w[i:i+4]=[dict(text="GTA",start=w[i]['start'],end=w[i+2]['end']),dict(text="6'da",start=w[i+3]['start'],end=w[i+3]['end'])]
json.dump(w,open(B+'words_ekran.json','w'),ensure_ascii=False)
sh=[];pe=0
for k,t,c,e,q,z in P:
    W,h=(1920,1080) if k=='S' else (1280,720)
    assert e>pe and c[0]+c[2]<=W and c[1]+round(c[2]*.75)<=h,(k,t,c); pe=e
    sh.append(dict(s=k,t=t,crop=c,end=e,eq=q,**({'zoom':ZS if k=='S' else ZH} if z else {})))
json.dump(dict(voice=B+'Yildizlar_Nil.mp3',words=B+'words_ekran.json',tempo=1.0,music=S+'/st/music.mp3',music_vol=.3,src={k:f'{S}/yildiz/src/{k}.mp4' for k in 'SUN'},out=S+'/yildiz/out/GTA6_Yildizlar.mp4',tail=.5,shots=sh,heads=heads,sfx=sfx),open(B+'spec.json','w'),ensure_ascii=False,indent=1)
