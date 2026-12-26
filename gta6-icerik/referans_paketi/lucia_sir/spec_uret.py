import json
S='/tmp/claude-0/s/794347308147/scratchpad'; R='/home/user/slicers/gta6-icerik/referans_paketi/lucia_sir/'
SRC={k:f'{S}/ask2/src/{k}.mp4' for k in('c1','c2','l2','t1','w1','w2')}
G=lambda x:f'eq=gamma={x}:contrast=1.08:saturation=1.15'
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
w=json.load(open(R+'words_raw.json')); rep=[("Ci Ti Ey Six'te".split(),"GTA 6'te"),("Dört gizli".split(),"4 gizli"),("Birinci bölümde,".split(),"1. bölümde,")]
o=[];i=0
while i<len(w):
    for a,b in rep:
        if [x['text'] for x in w[i:i+len(a)]]==a: o.append({'text':b,'start':w[i]['start'],'end':w[i+len(a)-1]['end']}); i+=len(a); break
    else: o.append(w[i]); i+=1
for x in o:
    for a in('Lucia','Vice','City','Goliath'): x['text']=x['text'].replace(a,a.upper())  # LUCİA değil LUCIA
json.dump(o,open(R+'words.json','w'),ensure_ascii=False)
L=lambda m,k=1.15:f'eq=contrast={1/m:.2f}:brightness={(1/m-1)/2:.3f}:gamma={k}:saturation=1.25'; g=L(.62)
P=[('w1',149.5,[640,150,1000],2.3,G(1.1)),('c2',315.0,[600,60,640],4.0),('w1',164.5,[560,130,1040],5.65,G(1.1)),('w1',44.0,[760,120,1040],7.2,G(1.1)),('l2',218.0,[180,60,1100],8.8),
('c1',.8,[300,120,1080],10.8),('c1',4.6,[800,180,1120],13.75),('c1',11.0,[560,120,1100],16.3),('c1',20.6,[800,200,900],17.7),('c1',80.5,[430,80,1140],19.0),('c1',87.5,[420,80,1140],21.1),
('l2',55.5,[380,80,1140],23.95,G(1.15)),('l2',74.0,[560,60,1160],26.0,G(1.2)),('l2',199.0,[350,0,1200],27.95),('l2',230.0,[180,60,1100],29.2),('l2',219.0,[180,40,960],30.5),
('t1',18.0,[500,0,1200],32.2,g),('t1',22.5,[500,0,1200],33.8,g),('t1',57.9,[500,40,1150],35.2,g),('t1',59.4,[500,40,1150],36.8,g),('t1',75.0,[440,60,1220],38.2,L(.5)),('t1',91.0,[380,60,1140],39.55,g),('t1',93.2,[380,60,1140],41.2,g),
('w1',.6,[420,60,1100],43.8,G(1.1)),('w1',89.0,[560,130,1040],45.6,G(1.1)),('w1',101.0,[500,60,1140],46.5,G(1.1)),('w1',112.0,[440,80,1100],48.55,G(1.1)),
('w1',52.0,[760,120,1040],50.9,G(1.1)),('w1',60.0,[640,100,1080],52.2,G(1.1)),('w1',84.6,[300,40,1160],54.2,G(1.1)),('w1',117.5,[440,80,1100],55.3,G(1.1)),('w1',122.0,[640,130,920],56.9,G(1.15)),('w1',152.8,[840,170,920],58.45,G(1.1))]
heads=[H(0,"LUCIA SENDEN","SIR SAKLIYOR","GTA 6 · 4 GİZLİ AN"),H(4.04,"SAKIN","TUŞA BASMA!","YOKSA HİÇ DUYMAZSIN",True),H(7.4,"KAÇIRMA","4 GİZLİ AN","SIR SONUNCUDA"),
H(8.9,"1/4 · BÖLÜM 1","LUCIA ARIYOR","DAY RELEASE'TEN SONRA"),H(13.9,"1/4 · REDDEDERSEN","BİR DAHA YOK","TEK SEFERLİK GÖREV",True),H(16.5,"1/4 · GEÇ KALMA","16:00'DAN ÖNCE","ARABAYLA GİT"),
H(21.1,"2/4 · MOUNT KALAGA","LOVERS LOOKOUT","İKİSİYLE BİRLİKTE GİT"),H(24.2,"2/4 · YOLU TAKİP ET","KIRMIZI KORKULUK","SONUNDA KEMER VAR"),H(28.1,"2/4 · KEMERDE","ÖZEL SAHNE","LOVERS LOOKOUT"),
H(30.5,"3/4 · AMBROSIA","OLD GOLIATH","SİLAHÇININ YANINDA"),H(33.9,"3/4 · BIÇAK ŞART","J+L KAZI","İLİŞKİYİ YÜKSELTİYOR"),H(38.2,"3/4 · DİKKAT","TEK HAKKIN VAR","ARANIZ BOZULUNCA KULLAN",True),
H(41.25,"4/4 · VICE CITY","DÖNME DOLAP","DOCK RING"),H(44.0,"4/4 · ÖNCE İLİŞKİ","EN ÜST SEVİYE","SONRA BİRLİKTE BİNİN"),H(46.5,"4/4 · OTUR VE BEKLE","TUŞA BASMA!","KENDİLERİ KONUŞACAK",True),
H(48.7,"4/4 · JASON ANLATIYOR","GELMEDİĞİ GÜN","İKİ BİLET ALMIŞTI"),H(52.35,"4/4 · O GÜN","TEK BAŞINA","DOLABA BİNMİŞ"),H(54.3,"LUCIA'NIN SIRRI","\"ÖZÜR DİLERİM\"","4/4 · DOCK RING"),H(56.9,"LUCIA'NIN SIRRI","JASON'I ÖZLEMİŞ","4/4 · DOCK RING")]
sfx=[{'t':3.95,'type':'boom','g':.22},{'t':9.6,'type':'beep','g':.18},{'t':13.9,'type':'boom','g':.16},{'t':28.6,'type':'ding','g':.25},{'t':37.0,'type':'ding','g':.25},{'t':46.8,'type':'boom','g':.22},{'t':57.7,'type':'ding','g':.25}]
shots=[];pe=0
for s,t,c,e,*z in P:
    assert e>pe; pe=e; d={'s':s,'t':t,'crop':c,'end':e}
    if z: d['eq']=z[0]
    shots.append(d)
json.dump({'voice':R+'Lucia_Sir_Nil.mp3','words':R+'words.json','tempo':1.0,'music':S+'/st/music.mp3','music_vol':.3,'src':SRC,'out':S+'/ask2/out/GTA6_Lucia_Sirri.mp4','tail':.5,'shots':shots,'heads':heads,'sfx':sfx},open(R+'spec.json','w'),ensure_ascii=False,indent=1)
