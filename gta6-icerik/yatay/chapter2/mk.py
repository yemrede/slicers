import json
D='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/ch2y'
def S(src,t): return f"[[s:v:{D}/src/{src}.mp4@{t}@0]]"
secs={
's0':[('tacos',72,"{Ci Ti Ey Six'te|GTA 6'da} Starlet Motel'den çıktığın an bazı şeyler sonsuza dek kayboluyor. "),
 ('jay1',22,"{Bölüm İki'nin|Bölüm 2'nin} son görevi Checking Out bir dönüş noktası. "),
 ('biggy',48,"Bu görevi başlattıktan sonra motel artık evin değil; içindeki eşyalar, bazı yan görevler ve bir sürü para da onunla gidiyor. "),
 ('biggy',12,"Oyunda görev tekrarı da yok. "),('jay1',12,"Bu videoda {Bölüm İki|Bölüm 2} bitmeden yapman gereken her şeyi tek tek anlatıyorum. "),
 ('biggy',186,"Sonuna kadar izle, çünkü en büyük tuzak en sonda.")],
's1':[('tacos',76,"Önce motelin içini boşalt. "),('tacos',98,"Resepsiyondaki bilgisayarın yanında bir dergi var, "),('tacos',134,"kafeteryada pencerenin ve radyonun yanında da ikinci bir dergi duruyor. "),
 ('tacos',83,"Ofis tuvaletinde, klozetin yanında yerde Vicki'nin koleksiyon kartı var. "),('tacos',124,"Ortak mutfakta buzdolabının kapağında bir kart, "),('tacos',113,"çamaşır odasında makinenin üstünde de bir kart daha var. "),
 ('biggy',54,"Bazı oyuncular bu kartları sonradan başka yerde bulduğunu söylüyor ama garantiye al, hepsini tek turda toplayabilirsin. "),
 ('tacos',178,"Bir de odadaki yatağın üstünde pompalı tüfek var. "),('biggy',106,"Bunu mutlaka al, çünkü Checking Out görevinde pusuya düşüyorsun.")],
's2':[('jay1',46,"{Bölüm Bir'de|Bölüm 1'de} Lucia'ya aldığın kolyeyi hatırlıyor musun? "),('jay1',38,"Motelin sahibi Linda onu rehin tutuyor. "),('jay1',262,"Lucia'yla resepsiyona git ve borcu öde. "),
 ('jay1',266,"Borç {dokuz yüz|900} dolar ama zamanla artıyor, o yüzden erken öde. "),('jay1',30,"Ödemezsen kolye sonsuza dek gidiyor. "),
 ('y3X',268,"Slam Dunk görevinde havaalanındaki çatışmadan sonra Doktor Bill'in cesedini ara, görev ödemesinin üstüne yaklaşık {bin|1.000} dolar daha çıkıyor. "),
 ('tacos',250,"Afternoon Delight görevinde de etrafı iyi ara; Vicki'nin ödediği {on bin|10.000} doların yanında en az {bin sekiz yüz|1.800} dolar daha bulabilirsin. "),
 ('biggy',16,"Güzel haber şu: {Bölüm Bir'in|Bölüm 1'in} aksine bu sefer paran silinmiyor. "),('biggy',212,"Nakit, banka, araçlar ve silahlar {Bölüm Üç'e|Bölüm 3'e} geçiyor.")],
's3':[('jay1',298,"Bu görevler küçük görünüyor ama Checking Out'tan sonra kayboluyor. "),('jay1',244,"Pearl House kuaförüne gidip Lucia'ya yeni bir görünüm ver. "),
 ('jay1',256,"Sonra ona yeni kıyafetler al ve Jason'a göster. "),('jay1',340,"Gellhorn Outfitters'tan bir silah al. "),('jay1',118,"Çekilen kişisel aracını da otoparktan geri getir. "),
 ('jay1',304,"Yaralı Jason'ı motelde düzenli olarak ziyaret etmeyi unutma; bu da Slam Dunk'a kadar süren ayrı bir görev. "),
 ('jay1',59,"Bir de market alışverişine çıkmadan önce resepsiyonda Linda'yla konuş. "),('jay1',34,"Bu küçük sohbet de ayrı bir görev sayılıyor ve alışverişten sonra bir daha açılmıyor.")],
's4':[('biggy',94,"Otoparkta arabasıyla uğraşan Wyman'ı gördüysen Lucia'yla yanına git. "),('biggy',99,"O yarış yakıtını koyarken sen motoru gazla. "),('jay1',150,"Bu karşılaşma sadece moteldeyken var. "),
 ('jay1',328,"Ultimate Edition'ın Dominator Buggy görevi de Wyman'a bağlı, o yüzden Checking Out'tan önce başlat. "),
 ('y3X',543,"Afternoon Delight'ta Mario sana sahneye çıkmayı teklif ederse kabul et; Jason'ın dans ettiği gizli bir sahne açılıyor. "),
 ('y3X',550,"Delights Cabaret'de Vicki'nin şovunu izle ve bilardo masasındaki rakiple oyna. "),('y3X',556,"Bölüm biter bitmez o rakip ortadan kayboluyor.")],
's5':[('y3X',527,"Avery Pawn rehin dükkânı ve Kingpin bowling salonu isteğe bağlı iki soygun. "),('y3X',533,"İkisi de Checking Out'a kadar açık. "),
 ('y3X',568,"Bowling salonundaki kasayı açamadıysan üzülme, onu sonradan patlatabiliyorsun.")],
's6':[('jay1',290,"Şimdi en tehlikeli kısım. "),('jay1',276,"Bir: Çaldığın ambulansı Slam Dunk'tan önce yok et. "),('jay1',297,"Yoksa polis onu buluyor ve başın derde giriyor. "),
 ('y3X',624,"İki: Kelly County'deki kayıp kişiler davasını {Bölüm İki'de|Bölüm 2'de} bitir. "),('y3X',640,"{Bölüm Üç'ün|Bölüm 3'ün} başında yarım bırakırsan dava kilitlenebiliyor. "),
 ('jay1',388,"Üç: Kyle McKittrick görevlerinden önce ayrı bir kayıt al. "),('y3X',664,"Kyle ölürse ya da uçağı düşerse sonraki görevler bozulabiliyor. "),
 ('biggy',222,"Ve son olarak, Checking Out'u başlatmak için {on beş bin|15.000} dolar lazım. "),('biggy',552,"Başlatmadan önce mutlaka manuel kayıt al.")],
's9':[('tacos',303.5,"Son olarak, işini kolaylaştıracak birkaç akıllı hamle. "),('jay1',122,"Girl's Trip görevinden sonra Vicki seni Moses'la tanıştırıyor. "),
 ('jay1',130,"Moses çalıntı arabaları kayda geçiriyor ve ilk kayıt bedava, sonrakiler para istiyor. "),('biggy',173,"Bu bedava hakkı sıradan bir arabaya harcama; nitrolu ya da gerçekten sevdiğin bir arabaya sakla. "),
 ('tacos',240,"Soygunda dolu çantayı partnerine verdiysen arabanın bagajına bak, paranın bir kısmı orada kalmış olabiliyor. "),
 ('biggy',346,"Kingpin bowling soygununda kuzeydoğu köşedeki bilardo masasının üstünde özel bir pompalı tüfek var; üç değerli eşyayı alıp kaçarsan bir de kupa kazanıyorsun. "),
 ('biggy',334,"Gellhorn Outfitters'ta sadece orada satılan çift namlulu pompalıyı da {iki bin dört yüz|2.400} dolara alabilirsin. "),
 ('biggy',492,"Bir uyarı: Parayı aile birikim hesabına aktarma, oradan geri çekemiyorsun. "),('biggy',516,"{On beş bini|15.000'i} vadesiz hesabında tut. "),
 ('jay1',23,"Ve banyo kapısındaki çantaya dokunmadan önce yedek bir kayıt al. "),('tacos',116,"{Bölüm Üç'te|Bölüm 3'te} bir şeyi kaçırdığını fark edersen, motel o eski kayıtta seni bekliyor olacak.")],
's7':[('tacos',346,"Port Gellhorn'un güneyinde, Orchard Avenue'deki bahçe satışına uğra. "),('jay1',492,"Orada {otuz beş|35} dolara Arthur Morgan'ın kovboy şapkasını satıyorlar. "),
 ('jay1',28,"Red Dead hayranlarının kaçırmaması gereken bir sürpriz. "),('tacos',306,"Bazı oyuncular şapkayı sonraki bölümlerde de bulduğunu söylüyor, ama {otuz beş|35} dolarlık bu fırsatı bekletme. "),
 ('jay1',310,"Billy'nin Mud Club'ındaki çamur yarışlarını da bu bölümde bitirmeni öneririm. "),('jay1',322,"Kimi rehberler bu görevlerin kaybolduğunu söylüyor, kimi sonradan oynadığını. "),('jay1',334,"Risk alma.")],
's8':[('biggy',496,"İşte {Bölüm İki'de|Bölüm 2'de} tekrarı olmayan her şey. "),('biggy',508,"{Bölüm Üç|Bölüm 3} için de aynı videoyu hazırlıyorum, kaçırmamak için abone ol. "),('jay1',496,"Sen bunlardan kaçını kaçırdın? Yorumlara yaz!")],
}
cards={'s1':(1,"MOTELDEKİ EŞYALAR"),'s2':(2,"PARA VE KOLYE"),'s3':(3,"LUCIA'NIN GÖREVLERİ"),'s4':(4,"MOTELİN İNSANLARI"),'s5':(5,"İKİ SOYGUN"),'s6':(6,"EN BÜYÜK TUZAKLAR"),'s9':(7,"AKILLI HAMLELER"),'s7':(None,"BONUS: RED DEAD SÜRPRİZİ")}
parts=[]
for k in ['s0','s1','s2','s3','s4','s5','s6','s9','s7','s8']:
    sc="".join(S(a,b)+c for a,b,c in secs[k])
    json.dump({"script":sc},open(f'{D}/v/{k}_spec.json','w'),ensure_ascii=False)
    p={"spec":f'{D}/v/{k}_spec.json',"voice":f'{D}/v/{k}.mp3',"align":None}
    if k in cards: p["card"]=list(cards[k])
    if k=='s5': p["t0"]=0; p["t1"]=12.95
    parts.append(p)
json.dump({"out":"GTA6_Chapter2_Kacirma_Yatay.mp4","tag":"GTA 6 • CHAPTER 2 REHBERİ","card_head":"CHAPTER 2'DE KAÇIRMA","parts":parts},open(f'{D}/v/plan.json','w'),ensure_ascii=False,indent=1)
print('ok')
