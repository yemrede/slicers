# GTA 6 Çıkış İçerik Brifi (kalıcı hafıza)

> Yeni bir Claude oturumunda: "gta6-icerik/BRIEF.md dosyasını oku ve oradan devam et" demen yeterli.

## Kanal ve hesaplar
- YouTube: **@artozlab** (artoZLab) — vidIQ üzerinden bağlı, paylaşım yapabilir
- TikTok: **artozLab** — vidIQ üzerinden bağlı (19 Kas), paylaşım yapabilir. Ayarlar: herkese açık, yorumlar açık, müzik onayı kabul.
- Instagram: **@artozlab** (artoZ.lab, profesyonel hesap) — vidIQ üzerinden bağlı, paylaşım yapabilir
- İçerik alanı: video oyunları, 3D modeller, lifestyle

## Kararlar (kullanıcı onaylı)
- **ŞABLON (5 Ara’dan itibaren ZORUNLU):** Tüm dikey videolar "kart" şablonunda: spec’e `"template":"card"`; üstte Anton fontla büyük başlık (beyaz 1. satır + altın 2. satır) ve hap etiket, ortada köşeleri yuvarlatılmış video kartı (1000x730, y=700), arka plan aynı videonun bulanık + mor-koyu tonlu hali, kartın sağ üstünde sayaç rozeti ("HAREKET 1/6"), tuş paneli kartın altına bindirilmiş, altyazı kartın altında (caption_y 1600). Overlay: `ui_anims.tpl(satır1, satır2, hap, rozet, ps, xb)`. Referans: sablon/referans.png, örnek: sablon/ornek_spec.json. Görüntü kaynağı yatay (16:9) olmalı.
- **LOGO (5 Ara’dan itibaren ZORUNLU):** Tüm videolarda artozlab logosu (`artozlab_logo.png`, temiz şeffaf PNG; engine.py ile aynı klasörde) otomatik basılır: kart şablonunda sol üstte (62,48), 210px genişlik, başlığın üstünde; diğer şablonlarda sağ üstte 150px. Kapatmak için spec’e `"logo": false`. Yatay videolarda da sağ üst köşeye küçük logo eklenecek.
- **MERAK + İZLENME SÜRESİ KURALI (6 Ara’dan itibaren ZORUNLU, her video):** Senaryo ve kapak, izleyiciyi sonuna kadar tutacak şekilde yazılır. Senaryo onaya sunulurken hangi tekniklerin kullanıldığı kısaca belirtilir. Kontrol listesi:
  - **Somut nesne:** Konu tek bir görülebilir şeye bağlanır (karakter, araba, yer, bug, gönderme). Soyut tavsiye başlıkları ("Akıllı hamleler", "Tuzaklar") YASAK — 6 Ara analizi: bunlar 250-500 izlenmede kaldı, somut olanlar 2K-21K.
  - **Kanca (0-1,5 sn):** İlk cümle ya şok bir iddia ya da açık bir soru/çelişki ("Bu araba oyunda olmamalıydı."). Selamlama, "bugün size..." YASAK. İlk karede en çarpıcı görüntü + ekranda 3-5 kelimelik başlık.
  - **Açık döngü:** Cevap/en iyi madde sona saklanır ve başta vaat edilir ("Sonuncusu çok korkunç", "3. sırada olan herkesi şaşırtıyor"). Liste videolarında en güçlü madde EN SONDA.
  - **Yeniden kanca:** Her 5-7 sn'de bir mini merak cümlesi ("Ama asıl ilginç olan bu değil…", "Ve burada iş garipleşiyor"). Sayaç rozeti (1/4, 2/4…) izleyiciye kalan yolu gösterir.
  - **Tempo:** Her cümlede sahne değişimi, ölü an yok; 35-45 sn ideal, 60 sn üst sınır. Gereksiz giriş/özet cümlesi yok.
  - **Döngü bitiş:** Son soru ("… Yorumlara yaz!") mümkünse başa bağlanır ki video tekrar izlensin.
  - **Kapak:** Tek odak nesne büyük ve net + 2-4 kelimelik merak metni (cevabı VERMEYEN: "BUNU KİMSE FARK ETMEDİ", "SONUNCUSU ÇOK KORKUNÇ"), yüksek kontrast, kırmızı/sarı vurgu, ok/daire ile işaret, logo. Kapak metni başlığı tekrar etmez, tamamlar. Gerçek kişi fotoğrafı yok.
  - **Paylaşım metni (6 Ara güncel):** Alt metin/açıklama YAZILMAZ. Tüm mecralarda SADECE BAŞLIK: IG/TT açıklaması = YouTube başlığının aynısı (başlığın içinde 2-3 hashtag olabilir: #gta6 #shorts); YouTube açıklaması boş. Başlık kısa, cevabı vermeyen merak cümlesi.
  - **YAPAY ZEKA ETİKETİ (7 Ara’dan itibaren ZORUNLU):** Tüm paylaşımlarda AI etiketi açık. TikTok: destinasyonda `isAiGenerated: true` (planlanabilir). Instagram (7 Ara kullanıcı tekrar vurguladı: ASLA ATLAMA, istisnasız her Reel etiketli): vidIQ çoklu paylaşım taslağına Instagram'ı ASLA ekleme, orada AI etiketi alanı YOK → Instagram `vidiq_instagram_publish_reel` ile `isAiGenerated: true` olarak yayınlanır; bu araç planlama yapamaz, anında yayınlar → paylaşım saatinde send_later hatırlatıcısıyla yayınla. YouTube: API ile 'değiştirilmiş/sentetik içerik' beyanı yapılamıyor; gerekiyorsa kullanıcı Studio'dan işaretler.
  - **Paylaşım saati (6 Ara analizi, TikTok verisi):** Varsayılan **13:00 TR** (son 2 haftada en iyi pencere 13:00-16:00; 19:00-22:00 en zayıf, medyan ~550). Günde 2 video varsa 2.si 16:00. Saati sabit tut, sık değiştirme. Kullanıcı başka saat söylerse o geçerli.
  - **Başlık:** Somut nesne + merak boşluğu, ≤60 karakter (örn. "GTA 6'da Silah HÂLÂ Orada Duruyor!"). Başlık, kapak ve ilk cümle aynı vaadi verir.
- **Format:** Dikey (Shorts/Reels/TikTok) + kullanıcı isteyince yatay 5 dk YouTube (yatay/ klasörü: build.py + overlay.py).
- **Dil:** Sadece Türkçe seslendirme.
- **Telaffuz (19 Kas güncel):** Seslendirmede "GTA 6" her zaman **"Ci Ti Ey Six"** diye okunur (örn. `{Ci Ti Ey Six'te|GTA 6'da}`; ekranda/altyazıda GTA 6 kalır). Eski "Ge Te A altı" kuralı İPTAL.
- **Ses:** ElevenLabs **"Nil - Dynamic, Playful and Clear"** — voice_id `N0wraTTB0pquzsz3DLG8`, model `eleven_v4`, her zaman **tek take** (generations_count=1).
- **Senaryo yapısı:** 35-45 sn; ilk 1,5 sn kanca; her cümlede sahne değişimi; **son cümle "çünkü..." gibi yarıda kalmaz → izleyiciyi harekete geçiren bir SORU ile biter** ("... Yorumlara yaz!").
- **Akış:** Senaryo → (gerekirse ses örneği onayı) → seslendirme → montaj → paylaşım metni → **kullanıcının SON ONAYI** → paylaşım. Onaysız asla paylaşılmaz. Paylaşım saatini kullanıcı söyler.
- **Telif:** Kullanıcı başka hesapların kliplerini kullanmayı kabul ediyor; tercih edilen görüntü kaynağı Rockstar'ın resmi görselleri/klipleri (rockstargames.com/VI).
- **Yapılmayacak konular (kullanıcı zaten hazırladı):** "212 GB – hangi oyunu sileceksin?", "Kutudan disk değil kâğıt çıktı".
- **Kredi uyarısı:** ElevenLabs karakteri 2.000'in altına düşünce ve bittiğinde kullanıcıya AYRICA ve açıkça haber ver (başka hesaptan seslendirme alabilir).

## Önemli saatler (Türkiye saati)
- GTA 6 ilk açılış: Yeni Zelanda 19 Kas 00:00 NZDT = **18 Kasım 14:00 TR**
- Avustralya 16:00 · Güney Kore 18:00 · BAE 23:00 · **Türkiye 19 Kas 00:00 (beklenen, resmi değil)** · İngiltere 03:00 · ABD Doğu 08:00 · Meksika 09:00
- 14:00–00:00 arası: Türk izleyici oynayamıyor ama izliyor → en değerli pencere.

## Üretilen videolar
| # | Konu | Durum |
|---|---|---|
| 1 | Türkiye'den 10 saat önce GTA 6 oynayan ülke | Hazır ama kullanıcı RAFA KALDIRDI (18 Kas) — paylaşma, hatırlatma |
| 2 | Yeni Zelanda hilesi PS5'te işe yarıyor mu? | PLANLANDI: Instagram 18 Kas 13:00 (kapaklı, ilk kare), YouTube Shorts 18 Kas 14:00 (https://www.youtube.com/watch?v=t0sxlBv5HGY) |
| 3a | GTA 6'ya 99 puan! Tarihe geçti (Metacritic) | YAYINDA: YouTube Shorts 18 Kas ~14:40 (https://www.youtube.com/watch?v=Fdjnp0nqG3w). Instagram'a kullanıcı istemedi. |
| 4 | GTA 6'yı açar açmaz bu 5 şeyi yap | Hazır, YouTube taslağı var (postId 54ec4c63...), kullanıcı kararı bekleniyor (öneri 23:00) |
| 5 | GTA 6'nın ilk oynanış görüntüleri (kullanıcının verdiği X + YouTube klipleri) | YAYINDA: YouTube Shorts 18 Kas (https://www.youtube.com/watch?v=yt35uvE33xo) |
| 6 | Bedava GTA 6 kazanmanın 2 resmi yolu (Kick + Twitch, gerçek arayüz + kasa/drop animasyonları; ses: kullanıcının gönderdiği Nil kaydı) | YAYINDA: YouTube Shorts 18 Kas ~21:15 (https://www.youtube.com/watch?v=igoOsIpHxPM) + Instagram Reels (kapaklı) + TikTok 19 Kas (https://www.tiktok.com/@artozlab/video/7709845401485970696) |
| 7 | GTA 6'da ilk saatler: 4 trick (açılış görevleri, Focus Mode, koyu mavi binalar, NPC dinle; overlay animasyonları; ses: kullanıcının Nil kaydı) | YAYINDA: YouTube Shorts 19 Kas ~00:35 (https://www.youtube.com/watch?v=fBgZ4GDQUSQ) + Instagram Reels |
| 8 | GTA 6'da ilk gecede bulunan en çılgın 4 detay (terlik+çorap kilidi, ev tamiri, kedi saldırısı, jet ski süren köpek — her biri gerçek oyun içi klip; kuşlar çıkarıldı; ses: ElevenLabs Nil) | YouTube Shorts 19 Kas 14:00 planlandı (https://www.youtube.com/watch?v=0O-DULBFx2M), Instagram 14:00 planlandı, TikTok hemen paylaşıldı (postId d23d31b9) |
| 9 | GTA 6'da 4 gizli easter egg (Dexter apartmanı, kuledeki yumurta, Cool Dog/Köpek Adası, UFO) — gerçek oynanış klipleri, Nil/ElevenLabs 2. hesap; kapak: 'GİZLİ SIRLAR / BU GECE DENE! / UFO SENİ KAÇIRIYOR' | PLANLANDI 21 Kas 12:00 YT (pQht1-AiL00) + IG + TikTok; eski kopya PPAnxYayXek gizliye alındı |
| 10 | GTA 6'da Türkçe konuşan NPC — Rockstar doğruladı (orijinal oyun sesi; Ci Ti Ey Six telaffuzu) | PLANLANDI 19 Kas 20:00: YouTube (https://www.youtube.com/watch?v=GOBCKOGZ4Ls), Instagram, TikTok (postId bc0bac35); başlık "GTA 6'da Türkçe Konuşan Npc 😳" |
| 11 | Paul Walker'ın arabası (Maibatsu Penumbra = Brian'ın Eclipse'i, Vespucci Adası, plaka HAD YOU) + See You Again arka plan müziği | PLANLANDI 20 Kas 21:00 YT (kDiPjseqe30) + IG + TikTok |
| 12 | Konsolu Olmayanlara Sevindirici Haber: GTA 6 Tarayıcıdan da Oynanıyor (hayran sitesi, sıra sistemi, 10 dk ücretsiz, taklit site uyarısı; site adı yazılmadı; Brezilya geçmiyor; ilk 3 sahne sitenin gerçek canlı kaydı — site_kayit/) | Planlandı: 20 Kas 14:00 YT+IG+TikTok; yeni kapak (MÜJDE + tarayıcı penceresi, cover15.py); YT yeni yükleme QVFPzlc-JBE, eski 8A0DIuQ0efY gizlide |
| 13 | Kız arkadaşı evde yokken / eve gelirken (Jason+Cal bros night, aynı yatakta uyanma, Lucia'nın araması, ev tadilatı montajı, kavuşma) — seslendirmesiz meme formatı, müzik: Tate McRae 'Housewife' (Kas 2026 Reels trendi), kaynak: 5 YouTube oynanış videosu (logolar/altyazılar temizlendi) | Hazır, paylaşım onayı bekleniyor |
| 14 | GTA 6'da geri dönen 3 karakter: Niko Bellic (diyalogda adı geçiyor), Jimmy De Santa (oyun arayüzünde isim + 55.275 takipçi), Valentina (altyazıda isim) — Phil Cassidy teyit edilemedi, kullanılmadı; SPOILER etiketli, Nil sesi, Tommy Vercetti kapanışı | YAYINDA 22 Kas: IG DgDTcI0mR3S + TikTok 7711043429903437077; YT kullanıcı kendisi yükledi |
| 15 | SERİ 'Bölüm 1'de Kaçırma' #1 — Shirley'nin romu + Peggy'nin scooter'ı (Tourist Trap'te kapanır, ConCon rehberiyle teyitli), Lucia ile balkon meditasyonu (sadece Bölüm 1; kupa için şart değil — tepe meditasyonuyla da açılıyor, videoda kupa iddiası yok). Cal merch ve 2.400$ iddiaları teyitsiz → kullanılmadı. Kapak: 'CHAPTER 1'DE TEKRARI OLMAYAN ŞEYLER / SAKIN KAÇIRMA! / #1 YAN GÖREVLER' | PLANLANDI 24 Kas 20:00 (IG+TT vidIQ'da; YT rp6tLq2yu1s Studio'dan elle) + IG + TikTok |
| 16 | SERİ #2 Gizli ganimetler — konuşan papağan zulası (jeneratör 1.264$ + kasa 1.000$ ≈ 2.361$, rehber anlatımıyla teyitli), Donnie'nin H&L .38'i (Don Gone, kırmızı araba bagajı; görevden sonra erişim yok), para: Tourist Trap'ten önce aile birikim hesabına yatır, cüzdan/ev zulası/çek hesabı Bölüm 2'de silinir | PLANLANDI 26 Kas 15:00 (IG+TT; YT aft4dEJIiFo elle) + IG + TikTok |
| 17 | SERİ #3 Gizli sırlar — Jason'ın evi yanındaki teknenin ekranında GTA 5 haritası (Michael'ın teknesi olduğu 'konuşuluyor' diye verildi), Mandy'nin lavabosu (Pipework; çıkan nesne 'parmak mı?' — oyun söylemiyor, spekülasyon olarak verildi), Jason'ın evindeki 5 dergi/kitap (sadece Bölüm 1, %100'e sayılır — ConCon). Arthur Morgan şapkası Bölüm 2+ olduğu için dışarıda | PLANLANDI 27 Kas 12:30 (IG+TT; YT 8SDO0fO0O6s elle) + IG + TikTok |
| 18 | SERİ #4 Lucia'nın gönlü — Lucia çıkmadan 5 iş (berber, Siren's Chest'ten özel kolye, gül [eve teslim], market→buzdolabı, Andy'den kıyafet→bagaj) = ilişki 3/4 kalple başlar (ConCon; menüde 'Crazy in love 3/4' görüntüsü), ev tamiri iki ara sahneyi değiştirir (Lucia merdivenleri fark eder), Lucia eve gelince işler kaybolur; kalpler sonra birlikte soygunlarla artar (Paul Tassi) | BEKLEMEDE — kullanıcı 27 Kas paylaşımı iptal etti, IG+TT taslakta (postId e6ae1e8e; YT h7YhNva_qfw Studio'da; YT h7YhNva_qfw elle) + IG + TikTok |
| 19 | SERİ #5 Araba ve para hatası — Jason'ın arabası Bölüm 2'de gider (modifiye yapma), Moses'ta ilk araç kaydı bedava (Paul Walker'ın Penumbra'sı sonradan 6.750$), aile hesabına sığmayan parayı silaha harca (satın alınan silah ölünce kaybolmaz) — 'Bölüm 1'e özel araba' iddiası teyitsiz olduğu için konu değiştirildi | BEKLEMEDE — kullanıcı 28 Kas 15:00 paylaşımını iptal etti, IG+TT taslakta (postId d701a894; YT Ftb1rBRU424 elle) + IG + TikTok |
| Y2 | YATAY derleme 'Chapter 1'de Tekrarı Olmayan Şeyler' (4:18) — 5 Shorts + giriş + bonus (Lucia'nın güneş gözlüğü / Donnie'nin aviator'u / Andy'nin ceketi) + kapanış; bölüm kartları, alt yazı, alt bant; yatay/bolum1/ | YAYINDA 23 Kas 14:00 sadece YouTube (ZXutmfirKQU) |
| 20 | Tommy Vercetti'nin malikanesi — Starfish Island (haritada isim görüntüyle teyitli), Vice City malikanesine benzeyen ev ('olabilir' / 'Tommy'nin evi mi?' diye verildi, oyunda 'Vercetti' adı teyit edilmedi), arazide polis/aranma yıldızı (dispatch 'reckless drive on Starfish Island'), kapıdaki leopar desenli 'standout vehicle' — modifiye edilirse bazı parçalar geri gelmez (oyun mesajı yakın planda), garajda süper arabalar | PLANLANDI 25 Kas 19:00 IG+TT; YT pMungEekwnU (vidIQ 28 Kas 19:00 kurdu, Studio'dan 25 Kas 19:00 yapılmalı) |
| 21 | Vice City portalı easter egg — Key Lento radyo kulesi şalteri → 12 trafo 'LIFE IS PASSING ME BY' sırayla, hızlı seyahat yok → 'U-235 REACTOR2 19-06' mesajı → TH Power Station Reaktör 2, 19:00-06:00, levye → PS2 Malibu Club, Kent Paul → ödül: Tommy'nin gömleği, American Glory motor, Vice Vinyl kaplaması. Teyit: Forbes/Kotaku/Vice/Dot Esports + 2 reel + Shirrako/Lootward/AFGuides oynanış | PLANLANDI 24 Kas 14:00 IG+TT; YT nVOJOyxMeNg |
| — | Seri planı: #2 gizli yerler/ganimetler, #3 Bölüm 1 easter egg'leri (eski easter egg videosunu tekrar etme), #4 Lucia'nın gönlünü kazan, #5 Bölüm 1'e özel arabalar | Plan |
| Y1 | YATAY 5:08 — GTA 6'da İlk Saatlerde BUNU BİL! 14 trick + Bigfoot (Nil/ElevenLabs 2. hesap; lansman günü oynanış klipleri; metin: yatay/ilk_saatler_youtube_metni.md) | YAYINDA: YouTube (yatay) 19 Kas ~11:25 TR (https://www.youtube.com/watch?v=A46cTBTCkmI) |
| 3 | GTA 6'da Türkçe yok – CİMER şikâyeti | Senaryo yazıldı, henüz üretilmedi |
| 4 | 4.811 gün – 13 yıllık bekleyiş | Senaryo yazıldı, henüz üretilmedi |

Paylaşım metinleri (onaylı):
- V1 başlık: `Türkiye'den 10 Saat Önce GTA 6 Oynayan Ülke 😳 #shorts`
- V2 başlık: `GTA 6 Yeni Zelanda Hilesi PS5'te Çalışıyor mu? 🤔 #shorts`
- Hashtagler: #GTA6 #GTAVI #GTA6Türkiye #GrandTheftAuto6 (+ konuya özel)

## Teknik kurulum (yeni bulut makinesinde)
```
pip3 install yt-dlp faster-whisper edge-tts
```
- `engine.py <spec.json>` → 1080x1920 MP4 (Inter Display Black font, kelime kelime altyazı, kanca yazısı, soru kartı, sahne geçiş efekti).
- Görseller: rockstargames.com/VI sayfasındaki `/VI/_next/static/media/*.jpg` dosyaları indirilir; `contact_index.txt` numaralarıyla spec'te kullanılır.
- Klip indirme: TikTok ve Instagram çalışıyor; YouTube bulut IP'sinde bot kontrolüne takılıyor.
- Altyazı zamanlaması: faster-whisper (small) ile ses ↔ senaryo hizalaması.

## Notlar
- 'En çılgın' ifadesi kullanıldı (Video 8) → tekrar kullanma; farklı kanca/kapak söylemleri seç.
- ElevenLabs (bu hesap) 19 Kas 02:45 itibarıyla ~35 karakter kaldı → BİTTİ sayılır; yeni seslendirme için kullanıcının başka hesabı/kaydı gerekir.
- Görüntü kuralı: her konu için o konuyu gösteren GERÇEK klip bul (YouTube Shorts → vidIQ import, X → yt-dlp); genel/eski oynanış görüntüsünü tekrar kullanma.
- ElevenLabs ücretsiz paketi bir kez "olağan dışı etkinlik" diye üretimi durdurdu, sonra tekrar çalıştı. Yedek: vidIQ seslendirmesi (~28 kredi / 1000 karakter) veya Microsoft Edge "tr-TR-AhmetNeural".
- vidIQ kredisi sınırlı (~100); araştırmada önce ücretsiz web aramasını kullan.
- Araştırma brifi: `arastirma/01_cikis_oncesi.md`

- Varsayılan paylaşım saatleri: 15:00 ve 20:00 (TR), günde iki video.
| 22 | Paranı kaybetme Bölüm 2 (kit 2 #2): cep max 20.000$ (oyun menüsü), wasted/busted cep gider (+küçük BuckMe ücreti), çanta ganimeti satana kadar 0$, ATM→BuckMe, bölüm sonunda sadece Family Savings kalır, 10.000$ sonrası limit artışı (rehberlerden; oyunda ilk birikim hedefi 5.000$ görünüyor). Görüntüler: Dodik in GTA 4K, CosmiCandy, kevinsmak menü, PowerPyx, ConCon — dikey 9:16 kesim | PLANLANDI 26 Kas 20:00 YT (jf-F41zRkTw, vidIQ) + IG + TikTok |
| 23 | Gizli Tuşlar #1 Dövüş & Silah: kontra (✕→□ / A→X), R2 basılı yakala + □, çömel + arkadan R2 sessiz yakala, nişanda D-pad sol omuz değiştir, L2 + bak ıslık. Teyit: oyunun Help > Combat & Movement menüsü (kevinsmak kaydı) + oyun içi "Press □ to fight" ipucu. PS5/Xbox tuş ikonları animasyonlu. Görüntü: Gemzy GTA, kevinsmak, How To Video Game | PLANLANDI 27 Kas 21:00 YT (tYowriEuIzw) + IG + TikTok |
| 24 | Xbox One’ın varsa bunu kaçırma (kullanıcının kendi videosu + kapağı): Xbox One’a yüklenmiyor, Xbox Cloud Gaming ile bulutta; Series X|S’e kurulur; oyun ayrıca satın alınır; bulut her ülkede yok (TR resmi destek yok) | PLANLANDI 28 Kas 14:00 YT (xQ3p0EG6sNQ) + IG |
| 25 | Gizli Tuşlar #2 Sadece PS5: Adaptive Speed Limiter (R2 direnç noktası), Touch Pad Button = Harita, Controller Cop Scanner (Ses ayarı, varsayılan kapalı; hoparlörden dinleme çıkarım), Adaptive Triggers Resistance kapatma. Teyit: oyunun Settings > Controller/Audio menüsü (HelloItsVG kaydı) | PLANLANDI 28 Kas 20:00 YT (LgU-CkqWtnU) + IG + TikTok |
| 26 | Sınırsız para bugu (çanta katlama): çömel → L1 basılı eşya çarkı → ○ basılı çantayı bırak → sadece kamerayı çevir → geri al = değer ~x2; sınırı var; Bölüm 1’de yapma; yama yok (28 Kas). Kaynak: RockstarTurk IG + Mon Facts/Vice Dex oynanış + Insider Gaming | PLANLANDI 29 Kas 15:30 YT (fwzG8Njqc4g) + IG + TikTok |
| 27 | Gizli Tuşlar #3 Araçlar: D-pad sağ/sol sinyal (tekrar bas söner), D-pad sol basılı + sağ çubuk ↑ = araç menüsü (far/dörtlü/neon/motor/bagaj/cam), inerken △/Y x2 motor açık, arkada △ bagaj (silah sakla). Teyit: Bawsarnold + SolveBase oynanış | PLANLANDI 29 Kas 20:30 YT (N5mMn1kOBhU) + IG + TikTok |
| 28 | Mandy WHAT IF — "Ya Jason Mandy’yi seçseydi?" (hayal/what-if; gerçek oyun sahneleri: Pipework, Mandy’nin evi gece, veda; Mandy’nin gerçek mesajı tehditkâr olduğu için alıntı kullanılmadı; "WHAT IF?" damgası; yumuşak müzik) — CTA: KAL MI GİT Mİ? | PLANLANDI 30 Kas 16:00 YT (UoJgoqk7s4g) + IG + TikTok (21:00 derbi nedeniyle öne alındı) |
| 29 | Gizli süper arabalar Bölüm 2: altın Pegassi Lustrous Toros (Rialto Islands malikane garajı, Key Cloner, kayıt 29.900$), Pegassi Infernus (Randy listesi, Crosstown polis otoparkı 7. kat), Progen Royal Ruby Emerus (malikane çiti). Teyit: oyun içi araç paneli + harita | PLANLANDI 1 Ara 16:00 YT (SOnRCW2INcM) + IG + TikTok |
| 30 | GTA 6 Mitleri #1 — 5 mit test: siren yol açar (GERÇEK), NPC silah kapar (GERÇEK), foto çekince telefon kırılır (GERÇEK), çok ye anında şişman (YALAN, zamanla), suya atla hasar yok (YALAN). GERÇEK/YALAN damga animasyonu, kapak: kule tepesinde Jason. Sabit yorum: "Test etmemizi istediğin mit ne? Bölüm 2" | PLANLANDI 1 Ara 21:00 YT (c4pUKUMOG4c) + IG + TikTok |
| Y3 | YATAY 2:04 — GTA 6 Gizli Tuşlar: Tam Rehber (PS5 & Xbox). Giriş + Dövüş & Silah (5) + PS5’e Özel (4) + Araçlar (4) + kapanış; 16:9 yeniden kesim, sağ altta tuş paneli, bölüm kartları; yatay/gizli_tuslar/ | PLANLANDI 1 Ara 20:00 sadece YouTube (O9rMBZITpRQ) |
| Y4 | YATAY 5:36 — GTA 6 Chapter 2’de Tekrarı Olmayan Her Şey: giriş + 7 bölüm (motel eşyaları, para/kolye, Lucia görevleri, motelin insanları, iki soygun, en büyük tuzaklar, akıllı hamleler) + Red Dead bonusu + kapanış; kaynak: ScreenRant/Beebom/gtasix/game-checklists + SubscribeForTacos/Jay Dunna/Jaac/BiggySweats oynanışları; yatay/chapter2/ | PLANLANDI 2 Ara 20:00 sadece YouTube (IMUDL02VXMg) |
| Y5 | YATAY 3:09 — GTA 6'da Hızlı Para Kazanmanın 5 Yolu (1 Dakikada 12.000$!): giriş + WAiNK + gizli süper arabalar 2 + depo + para bölüm 2 + para bugu + kapanış; yatay/hizli_para/ | YAYINDA 8 Ara ~14:00 TR sadece YouTube (H4APThqveOA), açıklama boş |
| 33 | Depo 1 dakikada 12.000$ (Apollo Aggregates: 13 kokain paketi x400$, kasa 1.500$+, Leroy Rook kartı rehincide 6.000$, kaydet+yükle döngüsü); depo_12000/ | YAYINDA 8 Ara 13:00 YT dFBSHVR85V0 + TT 7716871069570698517 + IG DgrwJYwTrsg (AI etiketli) |
| 34 | WAiNK'i yanlış kullanıyorsun (satış değeri, alet/Slim Jim, takip cihazı, bonus You WAiNKer kupası); waink_yanlis/ | YAYINDA 8 Ara 20:00 YT STRbV1-NpAU + TT 7716980879062617351 + IG Dgsgb8EAC8Q (AI etiketli) |
| 35 | Chapter 3 bitirmeden dur: 3 kaybolan şey (Monty'nin 1922 tabancası, Bricked Up kırmızı çanta 3.500$, Race Against Yago kum saati + Freeway Run 3.800$); chapter3_kaybolur/ | YAYINDA 9 Ara 13:00 YT Wt58VOJGA1g + TT 7717242448891677959 + IG DguUqtEx3qM (AI etiketli) |
| 36 | Oyunda olduğunu bilen NPC (Belville simülasyon garajı: IT'S A SIMULATION, 140 aynı insan, L kim J kim, Neden Leonida'dan çıkamıyorum, 2021 San Andreas UFO fotoğrafı); npc_simulasyon/ | YAYINDA 10 Ara 13:00 YT hP6fo92Amw0 + TT 7717613253827808564 + IG DgxwGDUxSmj (AI etiketli, 21:00 yeniden paylaşıldı; eski Dgw5BmpB6Ik silindi) |
| 37 | FİLM GÖNDERMELERİ serisi #1 Testere: Hyde Island (East Lummox kuzeyi) — bayılma, kırmızı oda, boyunda tasma, TV'deki gölge adam "hayatta kal", gece avı, ödül Island Poacher FF-50 + 10.000$. Seri planı: #2 O/Pennywise (Haymarket asansör 22-02), #3 Collateral, #4 Hızlı ve Öfkeli, #5 Yaralı Yüz, #6 Terminatör 2/Jaws. Kaynak: gtaculture/gamegpu; görüntü YT M4A2MIk6v7Q; gondermeler_1_testere/ | PLANLANDI 11 Ara 12:00 YT (CwtyUh0kx48) + TT (vidIQ zamanlı) + IG (hatırlatıcı, AI etiketli) |
| Y4-R | Chapter 2 REELS (dikey; günde 1 paylaşım, hepsi 16:00 — kullanıcı 3 Ara'da değiştirdi): #1 Motel eşyaları 2 Ara (YT ABlLFi0ZxGE) • #3 Lucia görevleri 3 Ara (YT HUjlzO_Qy94) • #4 Motelin insanları 3 Ara 19:30 IG+TT (YT pU_9WXezt3w 4 Ara 16:00 planlı — Studio’dan 3 Ara 19:30’a alınmalı; eski 21:00 kopyası v9namhh-qWM özel kaldı) • #5 Soygun+tuzaklar 5 Ara (YT tadDcMYDL18) • #6 Akıllı hamleler 6 Ara (YT QwQRVSy326U) • #7 Red Dead 7 Ara (YT PP47e6gbN9w) • #2 Para/kolye 8 Ara (YT FI6mDcur2Zw; eski kopya xd-_4sH3jhM özel kaldı) | IG+TikTok hepsi PLANLANDI; YT #5 #6 4 Ara 11:10'da, #7 #2 5 Ara 11:10'da yüklenecek (hatırlatıcılar kurulu) |
| 31 | Lucia suç yerine geri dönerse: Rosita’s Cuban Cafe (açılış kafesi, eski garson yok/2 yeni kız), çatıda havalandırma dibindeki Low Point Nipper .38 (tek, kaydedince kalıcı), soyduğu dükkânı tekrar soy. Kaynak fikir: barisijen IG reels; görüntü: Baylen/VVaby/TheGamingRevolution/LunarGaming | PLANLANDI 4 Ara 13:00 YT (20oFoeJRemk) + IG + TikTok |
| 32 | GTA 6 Barbie evi: Flamingo Island kuzeyindeki küçük adada tamamen pembe ev, pembe flamingolar, garajda pembe (Cotton Candy) Albany ’59 Devanity, önde korumalar (yandan gir), garajda nadir koleksiyon kartı, kayıt ≈20.000$. Kaynak: TheGamer/Dork + GGNoobie/DCA/Golden Wombat/Dan The Delight oynanışları | PLANLANDI 4 Ara 20:00 YT (oZnQLbHxEMA) + IG + TikTok; IG 10 Ara 22:00 yeniden paylaşıldı: Dgx5cd5BLL9 (AI etiketli) |
