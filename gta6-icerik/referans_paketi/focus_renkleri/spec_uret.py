import json
S='/tmp/claude-0/s/794347308147/scratchpad'; B='/home/user/slicers/gta6-icerik/referans_paketi/focus_renkleri/'
g=lambda x:f'eq=gamma={x}:contrast=1.06:saturation=1.15'
D=g(1.35); N=g(1.1)
P=[('K',9,[420,0,950],1.35,D),('K',51.6,[345,100,1110],3.1,N),('G',.5,[380,40,730],4.5,g(1.25)),('K',5.35,[300,60,1200],5.15,g(1.2)),('A',520.3,[120,0,960],6.85,D),
('K',43.2,[450,60,990],8.75,D),('K',151.9,[0,0,1400],9.9,D),('K',160.05,[380,100,1240],11.8,D),('K',198.2,[560,0,1300],13.05,D),
('K',111.05,[460,140,1100],14.75,D),('K',114.2,[560,0,1200],15.5,g(1.6)),('K',316.1,[560,130,1000],16.6,D),('K',156.2,[480,125,1260],18.7,D),
('K',121.05,[560,125,1270],20.2,g(1.2)),('A',522,[300,60,800],21.2,D),('K',125,[40,100,1300],22.4,D),
('K',405.05,[500,60,1260],23.8,D),('K',402.2,[440,0,1400],25.3,D),('K',189.22,[300,150,1200],27.15,g(1.2)),
('K',181.45,[560,150,1160],29.7,g(1.5)),('G',43,[400,100,600],31.1,g(1.4)),
('K',340.05,[400,120,1240],32.4,g(1.2)),('K',322.5,[300,130,1080],34.35,g(1.2)),('K',345.15,[640,150,800],36.7,g(1.25)),('K',342.25,[400,145,1240],38.6,g(1.2)),
('K',178.75,[440,130,1000],41.1,g(1.2)),('K',233.05,[520,120,1080],43.6,g(1.2)),('K',105.05,[560,0,1360],44.7,D),('K',45.65,[440,220,1000],45.6,D),
('A',548.4,[400,60,880],47.2,g(1.2)),('K',52.95,[345,100,1110],48.15,N),('K',49,[300,0,1120],49.2,N),('A',553,[300,130,720],50.25,g(1.2)),('A',555.8,[340,100,800],51.0,g(1.2)),('A',559,[380,100,800],51.7,g(1.1))]
H=lambda f,a,b,p,r=False:dict(**{'from':f},l1=a,l2=b,pill=p,**({'red':True} if r else {}))
heads=[H(0,"YEŞİL YANANI","BAYILTMA!","GTA 6 · FOCUS MODU",True),H(3.3,"6 RENGİN","ANLAMI","NEDENİ SONDA"),H(6.9,"L3 + R3","AYNI ANDA BAS","İKİ ANALOG"),H(8.85,"NİŞAN ALMADAN","BAR AZALMAZ","ÇEKİNMEDEN KULLAN"),
H(13.2,"RENK 1/6","KIRMIZI","DÜŞMAN · PATLAYICI",True),H(16.6,"KIRMIZI KAPI","ALARMLI!","DİKKAT ET",True),H(18.7,"RENK 2/6","MAVİ","POLİS · GÜVENLİK"),H(22.4,"RENK 3/6","BEYAZ","KAPI · YİYECEK · İÇECEK"),
H(27.2,"RENK 4/6","MOR","KARABORSACIYA SAT"),H(31.1,"RENK 5/6","SARI","NİŞAN ALINCA ÇIKAR"),H(34.4,"SARIYA VURURSAN","YARALANIR","KOL · BACAK"),H(36.7,"KIRMIZIYA VURURSAN","ÖLÜR","KAFA · KALP",True),
H(38.6,"RENK 6/6","YEŞİL","NAKİT PARA"),H(41.15,"YEŞİL BAGAJ","İÇİNDE PARA","ARABAYI KONTROL ET"),H(43.7,"YEŞİL ÇALIŞAN","ŞİFREYİ BİLİYOR!","KASANIN ŞİFRESİ"),H(47.25,"BAYILTMA","SİLAHI DOĞRULT","ŞİFREYİ SÖYLER",True)]
C={'MAVİ':(110,125,255),'BEYAZ':(255,255,255),'MOR':(190,85,255),'SARI':(255,226,40),'YARALANIR':(255,226,40)}
for h in heads:
    if h['l2'] in C: h['col']=C[h['l2']]
    elif 38<h['from']<47: h['col']=(70,235,110)
s=lambda t,y,v:{'t':t,'type':y,'g':v}
sfx=[s(.1,'boom',.28),s(2.45,'boom',.24),s(8.4,'beep',.14)]+[s(t,'beep',.16) for t in(13.3,18.8,22.5,27.3,31.2,38.7)]+[s(15.95,'boom',.24),s(17.95,'beep',.14),s(36.75,'shot',.16),s(40.6,'kaching',.28),s(46.1,'ding',.24),s(51.0,'kaching',.26)]
w=json.load(open(B+'words_raw.json'))
for x in w: x['text']=x['text'].replace('Fokus','Focus')
json.dump(w,open(B+'words.json','w'),ensure_ascii=False)
sh=[];pe=0
for k,t,c,e,q in P:
    W,h=(1920,1080) if k=='K' else (1280,720)
    assert e>pe and c[0]+c[2]<=W and c[1]+round(c[2]*.75)<=h,(k,t,c); pe=e
    sh.append(dict(s=k,t=t,crop=c,end=e,eq=q))
json.dump(dict(voice=B+'Focus_Renkleri_Nil.mp3',words=B+'words.json',tempo=1.0,music=S+'/st/music.mp3',music_vol=.3,src={k:f'{S}/focus/src/{k}.mp4' for k in 'KGA'},out=S+'/focus/out/GTA6_Focus_Renkleri.mp4',tail=.5,shots=sh,heads=heads,sfx=sfx),open(B+'spec.json','w'),ensure_ascii=False,indent=1)
