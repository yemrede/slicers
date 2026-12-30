import json,sys
S='/tmp/claude-0/s/794347308147/scratchpad'; B='/home/user/slicers/gta6-icerik/referans_paketi/hikaye_uclu/'
G=lambda x:f'eq=gamma={x}:contrast=1.08:saturation=1.2'
D=G(1.55)
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
s=lambda t,y,g:{'t':t,'type':y,'g':g}
V={}
V['mandy']=dict(ses='Lucia_Mandy_Nil.mp3',out='GTA6_Lucia_Mandy.mp4',rep=[("iki seçeneğin","2 seçeneğin")],up=['Lucia'],P=[
('P',43.4,[600,0,1200],1.3,G(1.3)),('E',36,[760,330,700],2.4,G(1.25)),('P',47.6,[560,60,1160],3.4,G(1.3)),('B',17,[300,0,1200],4.9,G(1.3)),('B',36,[340,60,1160],6.35,G(1.2)),
('B',47,[300,0,1200],7.7,G(1.5)),('P',.4,[300,75,1140],9.05,G(1.9)),('E',.2,[500,60,1000],10.05,G(1.6)),('E',9.3,[200,0,1200],11.2,G(1.5)),('E',12,[300,0,1120],12.35,G(1.6)),
('E',32.6,[300,100,1080],13.9,G(1.25)),('P',26,[440,180,960],15.2,G(1.5)),('E',34.2,[740,300,720],17.3,G(1.25)),('P',15,[420,60,1100],18.5,G(1.5)),('E',31.7,[720,300,760],19.8,G(1.25)),
('E',32.8,[960,360,960],21.45,G(1.3)),('E',37.1,[200,100,1040],22.95,G(1.25)),('E',39.3,[680,260,780],26.05,G(1.25)),
('P',41.6,[500,0,1200],28.4,G(1.4)),('E',43.4,[760,320,700],30.4,G(1.25)),('E',46.2,[820,0,1100],31.4,G(1.25)),('P',45.6,[560,60,1160],33.1,G(1.3)),
('B',411.5,[300,0,1200],35.2,G(1.5)),('B',419.4,[360,60,1200],36.8,G(1.5)),('B',443.2,[560,100,1100],38.1,G(1.45)),('B',445.8,[420,120,1060],39.0,G(1.8)),('B',450.2,[0,360,960],39.65,G(1.5)),('B',454.45,[700,240,1060],40.6,G(1.6)),('B',458,[420,200,1100],41.95,G(1.7))],
heads=[H(0,"LUCIA, MANDY'Yİ","YAKALADI!","TEK ŞANSIN VAR",True),H(3.4,"ÇOĞU OYUNCU","KAÇIRDI!","GTA 6 · GİZLİ SAHNE",True),H(6.4,"BÖLÜM 1 SONU","EV YANIYOR","HOME SWEET HOME"),H(9.1,"KAÇMA!","SOLA GİT","ÇALILARIN ARASI"),
H(12.4,"MANDY","İFADE VERİYOR","POLİSE NE DİYOR?"),H(15.25,"“YAKMAK İSTEDİM","YAPAMADIM”","MANDY'NİN İTİRAFI",True),H(19.8,"ŞİMDİ","2 SEÇENEK","SEN SEÇ"),H(21.55,"SEÇENEK 1/3","KONUŞ","“HAPİSHANE KARISI BU!”"),H(26.1,"SEÇENEK 2/3","KIŞKIRT","“JASON'DAN UZAK DUR!”",True),H(30.4,"FAZLA YAKLAŞMA","POLİS GELİR","4 YILDIZ",True),
H(33.2,"SEÇENEK 3/3","ASIL İNTİKAM","MANDY'NİN EVİ",True),H(36.9,"BU GECE","ARABASI AÇIK","MANDY'NİN APOC'U"),H(39.65,"ÇAL VE","KAÇ!","İNTİKAM TAMAM",True)],
sfx=[s(.1,'boom',.28),s(7,'boom',.2),s(12.4,'beep',.12),s(21.55,'beep',.16),s(26.1,'beep',.16),s(31.8,'boom',.24),s(33.2,'beep',.16),s(39.65,'ding',.28)])
V['olumsuz']=dict(ses='Olumsuz_Adam_Nil.mp3',out='GTA6_Olumsuz_Adam.mp4',rep=[("iki bin dolar","2.000 dolar")],up=[],P=[
('R',37.9,[520,160,960],1.05),('R',40,[560,160,960],2.1),('K',117.9,[300,0,1200],3.0),('M',497.15,[240,125,780],3.9),
('R',6.3,[300,0,1180],5.5),('R',8.3,[480,0,1180],6.8),('R',10.6,[560,0,1180],7.9),('T',117.4,[620,250,960],9.0,G(.8)),('R',13.8,[300,0,1180],10.5),('R',36.3,[480,60,1100],12.2),
('R',38.4,[560,200,900],13.6),('R',39.9,[560,180,900],15.3),('T',171.8,[600,420,700],16.6,G(.8)),('R',45.6,[500,120,980],18.1),
('R',43.2,[520,140,980],20.1),('T',173.6,[600,380,740],21.5,G(.8)),('Q',21.6,[300,40,860],22.85),
('R',50.6,[400,0,1180],24.75),('D',413.75,[640,0,1080],25.9),('M',339.4,[180,100,820],27.3),('K',118.3,[300,0,1200],27.95),('K',119.2,[500,0,1240],28.55),('K',126.6,[460,140,1000],29.1),
('R',61.4,[400,0,1180],30.95),('R',69.5,[620,0,1180],32.6),('R',74,[560,0,1180],34.8),('R',79,[560,0,1180],36.0),('R',85.2,[500,0,1180],37.8),
('R',90,[200,0,1180],39.25),('R',91.6,[300,0,1180],40.0),('R',95.3,[380,60,1080],41.3),('R',97.35,[740,0,1180],42.6)],
heads=[H(0,"DÜRBÜNLE ONA","SAKIN BAKMA!","GTA 6 · ÖLÜMSÜZ ADAM",True),H(3.95,"KEY LENTO","RADYO KULESİ","TEK BAŞINA TIRMAN"),H(6.85,"TEPEDE","KESKİN NİŞANCI","TÜFEĞİ AL"),H(9.1,"HEDEFİN","YALNIZ BİRİ","ELİ BOŞ YÜRÜYOR"),H(12.25,"BİRDEN DURUYOR","SENİ GÖRDÜ","ELİ BOĞAZINDA",True),H(16.65,"KOŞUYOR","SANA GELİYOR!","ÇOK GEÇ",True),
H(18.2,"TEHLİKE 1/3","KURŞUN İŞLEMİYOR","KAFADAN VURSAN BİLE",True),H(22.9,"TEHLİKE 2/3","SAKLANAMAZSIN","DİBİNDE BELİRİYOR",True),H(27.35,"TEK YUMRUK","ÖLDÜN!","WASTED",True),H(29.1,"AÇIĞI 3/3","MÜZİĞİ DİNLE","MERDİVENDE BEKLE"),H(34.85,"MÜZİK SUSTU","ARTIK ÖLÜMLÜ","ŞİMDİ VUR"),H(37.85,"KULEDEN","AŞAĞI AT!","KEY LENTO",True),H(39.65,"ÜSTÜNDEN ÇIKAN","2.000 $","NAKİT")],
sfx=[s(.1,'boom',.28),s(2.3,'boom',.28),s(12.3,'boom',.2),s(18.2,'beep',.16),s(18.8,'shot',.2),s(20.7,'shot',.2),s(22.9,'beep',.16),s(27.6,'boom',.32),s(29.15,'beep',.16),s(34.95,'ding',.22),s(38.9,'boom',.24),s(40.6,'kaching',.3)])
V['hayalet']=dict(ses='Hayalet_Nil.mp3',out='GTA6_Hayalet_Kadin.mp4',rep=[("birle dört arası,","01.00–04.00 arası,"),("Fokus'un","Focus'un")],up=[],P=[
('Y',20,[360,60,1200],1.5,D),('I',70.6,[420,200,1000],3.5,D),('I',100.2,[600,260,1060],5.25,D),
('Y',9,[360,60,1200],7.3),('Y',25,[360,60,1200],9.1,D),('I',26,[360,60,1200],11.1,D),('I',36.6,[680,60,1200],13.2,D),('I',56,[360,60,1200],14.3,D),('I',60,[360,60,1200],15.45,D),
('I',65.4,[480,120,1100],16.9,D),('I',68,[420,160,1000],18.1,D),('I',71.4,[440,220,1000],19.4,D),('I',80,[360,60,1200],20.65,D),('I',98.6,[600,260,1060],22.15,D),('Y',204,[360,60,1200],24.35,D),
('Y',174.4,[720,160,860],26.95,D),('Y',189.3,[400,0,1200],30.1,G(2.0)),
('Y',227,[420,150,1060],31.9,G(1.3)),('Y',234.6,[560,140,1030],33.4,G(1.3)),('Y',250.4,[640,150,900],35.3,G(1.3)),('Y',284.4,[380,150,1060],37.6,G(1.3)),('N',447.6,[1080,450,840],38.9,G(1.3)),('Y',288.8,[660,230,960],42.2,G(1.3))],
heads=[H(0,"GECE BU YOLA","GİRME!","GTA 6 · HAYALET KADIN",True),H(3.6,"HAYALET","EVE GELİYOR","ARABANDA BİRİ VAR",True),H(5.35,"LUMMOX","DAĞ YOLU","TALLALOKO GÖLÜ BATISI"),H(9.15,"GECE 1-4 ARASI","YALNIZ GİT","KENDİ ARABANLA"),H(13.25,"SİS ÇÖKTÜ","MOTOR DURDU","KAÇIŞ YOK",True),H(15.5,"SÜRÜNEREK","GELİYOR","CAMA BAK",True),H(19.45,"YAN KOLTUĞA","BAK!","ORADA OTURUYOR",True),H(22.2,"ARTIK","ARABA LANETLİ","PEŞİNİ BIRAKMIYOR",True),
H(24.45,"LANET 1/3","ARKA KOLTUK","ARKANDA BİRİ VAR",True),H(27.0,"LANET 2/3","BAGAJ","SAKIN AÇMA",True),H(30.15,"LANET 3/3","ARABAN YANIYOR","HAYALET İÇERİDE",True),H(35.35,"PATLAMADAN","CAMA ATEŞ ET","ONU KURTAR"),H(37.65,"ÖDÜLÜN","FOCUS ARTTI","HAYALET KURTULDU"),H(39.0,"MAVİ IŞIK","ÖZGÜR KALDI","LANET BİTTİ")],
sfx=[s(1.55,'boom',.28),s(14.4,'boom',.18),s(17.5,'boom',.22),s(20.8,'boom',.3),s(24.45,'beep',.16),s(25.4,'boom',.26),s(27.0,'beep',.16),s(28.8,'boom',.28),s(30.15,'beep',.16),s(36.3,'shot',.2),s(37.7,'ding',.26),s(39.1,'ding',.22)])
for n in sys.argv[1:] or V:
    v=V[n]; w=json.load(open(B+n+'/words_raw.json')); o=[]; i=0; R=[(a.split(),b) for a,b in v['rep']]; hit=0
    while i<len(w):
        for a,b in R:
            if [x['text'] for x in w[i:i+len(a)]]==a: o.append({'text':b,'start':w[i]['start'],'end':w[i+len(a)-1]['end']}); i+=len(a); hit+=1; break
        else: o.append(dict(w[i])); i+=1
    assert hit==len(R),n
    for x in o:
        for u in v['up']: x['text']=x['text'].replace(u,u.upper())
    json.dump(o,open(B+n+'/words.json','w'),ensure_ascii=False)
    shots=[]; pe=0
    for k,t,c,e,*z in v['P']:
        W,h=(1280,720) if k=='M' else (1280,716) if k=='Q' else (1920,1080)
        assert e>pe and c[0]+c[2]<=W and c[1]+round(c[2]*.75)<=h,(n,k,t,c); pe=e
        shots.append({'s':k,'t':t,'crop':c,'end':e,**({'eq':z[0]} if z else {})})
    json.dump({'voice':B+v['ses'],'words':B+n+'/words.json','tempo':1.0,'music':S+'/st/music.mp3','music_vol':.3,'src':{k:f'{S}/hik/src/{k}.mp4' for k in sorted({p[0] for p in v['P']})},'out':S+'/hik/out/'+n+'/'+v['out'],'tail':.5,'shots':shots,'heads':v['heads'],'sfx':v['sfx']},open(B+n+'/spec.json','w'),ensure_ascii=False,indent=1)
