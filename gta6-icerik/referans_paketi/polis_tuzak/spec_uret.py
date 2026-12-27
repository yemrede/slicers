import json
S='/tmp/claude-0/s/794347308147/scratchpad'; R='/home/user/slicers/gta6-icerik/referans_paketi/polis_tuzak/'
SRC={k:f'{S}/polis/src/{k}.mp4' for k in 'bghkopqz'}
G=lambda x:f'eq=gamma={x}:contrast=1.08:saturation=1.15'
L=lambda m,k=1.15:f'eq=contrast={1/m:.2f}:brightness={(1/m-1)/2:.3f}:gamma={k}:saturation=1.25'
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
w=json.load(open(R+'words_raw.json'))
rep=[("Ci Ti Ey Six'te".split(),"GTA 6'te"),("üç mekandan".split(),"3 mekandan"),("dört rakam:".split(),"4 rakam:"),("on dokuz seksen iki.".split(),"1982."),("on dokuz altmış beş.".split(),"1965."),("on sekiz seksen altı.".split(),"1886.")]
o=[];i=0
while i<len(w):
    for a,b in rep:
        if [x['text'] for x in w[i:i+len(a)]]==a: o.append({'text':b,'start':w[i]['start'],'end':w[i+len(a)-1]['end']}); i+=len(a); break
    else: o.append(w[i]); i+=1
for x in o:
    for a in('Ambrosia','Thirsty','Little','Casa','Guardia','Bobcat'): x['text']=x['text'].replace(a,a.upper())
assert sum(x['text'] in('1982.','1965.','1886.') for x in o)==3
json.dump(o,open(R+'words.json','w'),ensure_ascii=False)
P=[('z',225.0,[160,0,900],1.9),('z',228.0,[290,80,760],2.9,G(1.25)),('z',229.15,[230,90,740],3.95,G(1.2)),('z',264.4,[230,80,760],5.75,G(1.1)),
('o',5.6,[400,60,780],6.6),('g',.5,[300,60,1300],7.4),('p',.5,[300,60,1300],8.45),
('z',218.1,[200,0,920],10.4),('k',27.3,[780,0,1080],12.45,G(1.15)),('z',221.45,[240,0,860],14.1,G(1.2)),('z',262.0,[270,80,740],16.2,G(1.1)),
('o',15.0,[200,60,880],17.9),('o',34.6,[250,40,900],19.65),('o',228.6,[240,0,930],21.1,G(1.15)),('o',432.6,[400,130,560],23.5,L(.55)),('o',384.6,[260,20,900],25.45,G(1.25)),
('g',8.3,[250,120,1150],26.9),('g',31.0,[400,60,1300],28.4),('g',47.5,[300,60,1300],30.2),('k',103.0,[600,100,1200],31.95),('q',68.1,[200,0,920],33.9),('g',222.0,[300,40,1200],35.0,G(1.1)),('g',10.3,[930,290,760],36.6),
('p',33.0,[300,60,1300],38.1),('p',6.25,[700,180,1000],39.4),('p',49.0,[300,60,1300],40.65),('p',259.5,[300,60,1300],42.2),('h',797.4,[0,0,470],44.45),('h',780.0,[150,35,420],45.6),
('h',900.0,[140,20,440],47.0,G(1.2)),('z',462.9,[410,40,720],48.95),('p',177.6,[500,0,900],50.4,L(.5)),('p',7.95,[900,250,780],51.5),('p',181.4,[450,0,1130],53.4,L(.6)),('p',185.6,[450,0,1130],55.4,L(.6))]
heads=[H(0,"TEK KURŞUN","SIKMA!","GTA 6 · İŞİ POLİSE YAPTIR",True),H(5.8,"3 MEKANDAN","BİRİ TUZAK","SONUNCUYA DİKKAT",True),
H(8.5,"YÖNTEM · 1. ADIM","EL BOMBASI AT","KİMSEYİ VURMA"),H(12.35,"YÖNTEM · 2. ADIM","ÇALILARA SAKLAN","HEMEN UZAKLAŞ"),H(14.15,"YÖNTEM · 3. ADIM","POLİSİ BEKLE","ÇETEYİ ONLAR DAĞITSIN"),
H(16.25,"1/3 · AMBROSIA","THIRSTY WOLF","MOTORCU BARI"),H(21.15,"1/3 · KASA ŞİFRESİ","1982","THIRSTY WOLF"),H(23.55,"1/3 · UNUTMA","ÖZEL TABANCA","KASANIN YANINDA"),
H(25.5,"2/3 · LITTLE CUBA","CASA GUARDIA","HARİTADAN BUL"),H(28.45,"2/3 · ANONS YOKSA","POLİS GELMEZ","TELSİZİ DİNLE",True),H(32.0,"2/3 · ÇÖZÜM","BİR BOMBA DAHA","BAŞKA YERDEN AT"),H(33.95,"2/3 · KASA ŞİFRESİ","1965","CASA GUARDIA"),
H(36.65,"3/3 · TUZAK","PALMER DEPOSU","BOBCAT KEY",True),H(40.7,"3/3 · TUZAK","SAHİLE KAÇIYORLAR","ALAN ÇOK BÜYÜK",True),H(44.5,"3/3 · TUZAK","POLİS GİTMİYOR","ARAMA SÜRÜYOR",True),H(45.65,"3/3 · SAKIN","KASAYI PATLATMA!","HEPSİ ÜSTÜNE GELİR",True),
H(49.0,"3/3 · KASA ŞİFRESİ","1886","PALMER DEPOSU")]
sfx=[{'t':.85,'type':'boom','g':.28},{'t':7.4,'type':'boom','g':.18},{'t':11.4,'type':'boom','g':.22},{'t':22.2,'type':'ding','g':.25},{'t':35.05,'type':'ding','g':.25},{'t':36.65,'type':'boom','g':.22},{'t':45.7,'type':'beep','g':.18},{'t':50.5,'type':'ding','g':.28}]
shots=[];pe=0
for s,t,c,e,*z in P:
    W,Hh=(1280,720) if s in'oqz' else (640,360) if s=='h' else (1920,1080)
    assert e>pe and c[0]+c[2]<=W and c[1]+round(c[2]*.75)<=Hh,(s,t,c); pe=e; d={'s':s,'t':t,'crop':c,'end':e}
    if z: d['eq']=z[0]
    shots.append(d)
json.dump({'voice':R+'Polis_Tuzak_Nil.mp3','words':R+'words.json','tempo':1.0,'music':S+'/st/music.mp3','music_vol':.3,'src':SRC,'out':S+'/polis/out/GTA6_Polis_Tuzak.mp4','tail':.5,'shots':shots,'heads':heads,'sfx':sfx},open(R+'spec.json','w'),ensure_ascii=False,indent=1)
