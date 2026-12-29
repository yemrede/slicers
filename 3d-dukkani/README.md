# 3D Dükkanı · Instagram gönderi kiti

@3dukkanimiz Instagram hesabının günlük gönderileri burada üretilir ve buradan paylaşılır.

- `plan.json`: Gönderi planı. Her gün en fazla tek gönderi, `tur` yalnızca `reels` (`gorsel` kayıtlar eski; `iptal: true` olanlar paylaşılmaz). Her gönderinin tarihi, kart içeriği, Instagram açıklaması, `onay`, `paylasildi` ve (Reels için) `kapak_ms` bilgisi.
- `uret.js`: `gorsel` gönderileri üretir: `node 3d-dukkani/uret.js [YYYY-AA-GG]` → `gonderiler/<tarih>.jpg` (1080×1350, 4:5).
- `video.js`: `reels` gönderileri infografik video olarak üretir: `node 3d-dukkani/video.js [YYYY-AA-GG]` → `videolar/<tarih>.mp4` (1080×1920, 30 fps, müzikli). Kapak karesini `kapak_ms` olarak plan.json'a yazar.
- `bilgi.js` + `bilgi_ses.py`: Sesli, tam ekran bilgi Reels'i (19-21 sn, ilk karede dev soru): `node 3d-dukkani/bilgi.js <tarih> 3d-dukkani/videolar/<tarih>.mp4`. Metin ve kelime zamanları betikteki `V` içinde, anlatım `marka/anlatim-<tarih>.mp3`. Bu kayıtlar plan.json'da `sesli: true` taşır; `video.js` onları atlar, üstlerine yazma.
- `muzik.py`: Markanın özgün arka plan müziğini sentezler → `marka/muzik.wav`.
- `marka/`: Logo, gönderi logosu, Outfit fontu (OFL lisanslı) ve müzik.
- `gonderiler/`, `videolar/`: Paylaşılacak dosyalar. Repo herkese açık olduğu için Instagram dosyayı buradan çeker.

Node betiklerini `NODE_PATH=$(npm root -g)` ile çalıştır (Playwright genel kurulu).

Tüm çalışma `claude/sleepy-planck-kpncdo` dalında yapılır.

## Marka kuralları

- Renkler: zemin `#EAE9E3`, koyu `#2E2D2B`, turuncu `#F26B2A`, kart `#F7F5F0`.
- Başlık fontu Outfit (Türkçe karakterleri destekler). Fredoka kullanma: "ş" harfini bozuyor.
- Kart türleri: Ayar kartı (sorun + 3-5 ayar), Rehber (filament, dolgu, nozul gibi bilgi kartları), Dükkân hesabı (satış/maliyet).
- **Statik (görsel) gönderi yok** (kullanıcı kararı, 28 Aralık 2026): yalnızca video (`reels`) paylaşılır. `tur: gorsel` kayıtları paylaşma, yenisini ekleme.
- **Baskı fikri / ürün önerisi içeriği yok.** Elimizde orijinal ürün görseli olmadığı için "şunu bas" tarzı fikir ve hediye listeleri paylaşılmaz; içerik teknik bilgi ve rehber odaklıdır.
- Her ayar değeri doğru ve dilimleyicide bulunabilir olmalı; menü yolunu `not` alanına yaz.
- Açıklamalar Türkçe; konunun aranacak adı ilk cümlede geçer, sonunda "Kaydet" çağrısı ve bir soru olur.
- **En fazla 5 hashtag** (Instagram sınırı): `#3dbaskı #3dyazıcı #3dprinting` + konuya özel 2 etiket.

## Günlük paylaşım (hafta içi ~16:00, hafta sonu ~14:00, Türkiye saati)

Zamanlanmış görev her gün 13:56 ve 15:56'da çalışır: hafta içi yalnızca 15:56, hafta sonu yalnızca 13:56 çalışması paylaşır. `ozel: true` kayıtlar atlanır. **30 Aralık 2026'dan beri kapalı:** kullanıcı bilgi içeriklerini erteledi, her gün bir film paylaşılıyor. `ertelendi: true` kayıtlar yeni tarih verilmeden paylaşılmaz; haftalık hazırlık görevi de kapalı.

3B hikâye filmleri bu akışın dışındadır: ayrı, tek seferlik görevle 20:00'de kapak görseliyle paylaşılır ve plan.json'a paylaşıldıktan sonra yazılır. Aynı gün hem gündüz gönderisi hem film çıkabilir.

1. `git fetch origin claude/sleepy-planck-kpncdo && git checkout claude/sleepy-planck-kpncdo && git pull`
2. Bugünün tarihini Türkiye saatine göre bul: `TZ=Europe/Istanbul date +%F`.
3. `plan.json` içinde bu tarihli gönderiyi bul. Gönderi yoksa, `onay` false ise ya da `paylasildi` true ise **hiçbir şey paylaşma**, durumu raporla ve bitir.
4. Dosya adresi:
   - `gorsel`: `https://raw.githubusercontent.com/yemrede/slicers/claude/sleepy-planck-kpncdo/3d-dukkani/gonderiler/<tarih>.jpg`
   - `reels`: `https://raw.githubusercontent.com/yemrede/slicers/claude/sleepy-planck-kpncdo/3d-dukkani/videolar/<tarih>.mp4`
   `curl -sI` ile 200 döndüğünü doğrula. Dönmüyorsa paylaşma, raporla.
5. Paylaş (hesap `17841471210828710`, @3dukkanimiz):
   - `gorsel`: Windsor `instagram_create_image_post` → `image_url`, `caption` = `aciklama`, `alt_text` = `konu`.
   - `reels`: Windsor `instagram_create_video_post` → `video_url`, `caption` = `aciklama`, `thumb_offset` = `kapak_ms`, `share_to_feed` = true. Kayıtta `sesli: true` varsa `is_ai_generated` = true da ver (anlatım yapay zekâ sesi).
6. Başarılıysa `paylasildi: true` ve dönen medya kimliğini `medya_id` olarak yaz, commit et ve dala push et.
   Başarısızsa tekrar deneme; hatayı raporla.

## Haftalık hazırlık (her cumartesi)

1. Dalı güncelle (yukarıdaki 1. adım).
2. `plan.json`'daki son tarihe bak. Plan bugünden itibaren en az 9 gün ilerisini kapsıyorsa yeni bir şey hazırlama, bunu raporla ve bitir.
3. Son planlı tarihten sonraki 7 gün için gönderi ekle (`onay: false`, `paylasildi: false`). Kural: **her gün tek gönderi** ve **her içerik yalnızca bir kez**, yalnızca `reels` olarak paylaşılır; `gorsel` ekleme. Haftada en fazla 7 yeni içerik olur.
   Karışım: ayar kartları, rehberler, dükkân hesabı. Baskı fikri / hediye listesi ekleme. Tarihe bağlı metinlerin paylaşım gününe uyduğundan emin ol. Daha önce işlenmiş konuları tekrar etme.
4. `video.js` ile dosyaları üret, videolardan alınan karelere bakıp taşma veya bozuk karakter olmadığını kontrol et.
5. Commit et, push et, kullanıcıya videoları gönder, her günün tarihini, konusunu ve açıklamasını yaz, onay iste.
6. Kullanıcı onaylarsa ilgili gönderilerde `onay: true` yap, commit et, push et. Değişiklik isterse düzeltip yeniden sor.

## 3B animasyon (video3d/)

`video3d/sahne.py` nozul kesitini Blender/Cycles ile render eder (`pip install bpy`, Python 3.13; işlemcide yaklaşık 45-60 dk), `video3d/birlestir.js` üstüne metinleri, işaretleri, müziği ve kapanışı bindirir:

    python 3d-dukkani/video3d/sahne.py <kare_klasörü>
    NODE_PATH=$(npm root -g) node 3d-dukkani/video3d/birlestir.js <kare_klasörü> 3d-dukkani/videolar/<tarih>.mp4

plan.json'da `ozel: true` olan Reels'lerin videosu hazırdır ve `kart` alanı yoktur; `video.js` bunları atlar, videoyu silme ya da yeniden üretme.

Yılbaşı hediye filmi (`video3d/yilbasi.py`): kullanıcının özel isteğiyle yapılmış hikâye videosudur, "baskı fikri yok" kuralının tek istisnasıdır.
Doku klasörü: `cizim.png` (`cizim.html` ekran görüntüsü, 900×1100), `outfit800.ttf` (`fonttools varLib.instancer marka/outfit.ttf wght=800 --remove-overlaps`, `skia-pathops` gerekir), `aile.png` (`yilbasi.py <doku> aile`). Sonra `yilbasi.py <doku> <kareler>` (yaklaşık 2 saat 15 dk; yarıda kalırsa aynı komut kaldığı yerden sürer), `yilbasi_muzik.py marka/muzik-yilbasi.wav`, `yilbasi_ses.py` (kadın anlatım + müzik, `marka/ses-yilbasi.wav`), `yilbasi_birlestir.js <kareler> <çıktı.mp4>`.

Dedemin Radyosu filmi (`video3d/radyo.py`, 46 sn): "yedek parça bas" temalı duygusal hikâye. Doku klasörü: `outfit800.ttf`, `foto.png` (`radyo.py <doku> foto`). Sonra `radyo.py <doku> <kareler>` (yarıda kalırsa aynı komut sürer), `radyo_ses.py` (müzik + efekt + `marka/anlatim-radyo.mp3` -> `marka/ses-radyo.wav`), `radyo_birlestir.js <kareler> <çıktı.mp4>`. Ortak Blender yardımcıları `ortak.py` içindedir; yeni filmler oradan başlasın.

Ada'nın Yeni Arkadaşı filmi (`video3d/arkadas.py`, 46 sn): sınıfa yeni gelen çocuğun çizimini basma hikâyesi. Doku klasörü: `outfit800.ttf`, `robot.png`, `ikisi.png` (kopyaları `marka/cizim-robot.png`, `marka/cizim-ikisi.png`). Sonra `arkadas.py <doku> <kareler>`, `arkadas_ses.py`, `arkadas_birlestir.js <kareler> <çıktı.mp4>`. Kapak karesi: 33700 ms. `videolar/taslak-*.mp4` dosyaları kullanıcı onayı bekler, onaysız paylaşma.

Kapak görseli: `video3d/radyo_kapak.py <doku> <klasör>` sahneyi ve başlıktaki düğmeyi çizer, `radyo_kapak.js <klasör> <çıktı.jpg>` başlığı ekler. Çıktı `gonderiler/kapak/`. Önemli öğeler ortadaki 1080×1440 alanda (y 240–1680) kalmalı.
Ada kapağı aynı biçimde: `arkadas_kapak.py` + `arkadas_kapak.js` -> `gonderiler/kapak/adanin-yeni-arkadasi.jpg`. Yeni Reels'lerde kapak paylaşım anında `cover_url` ile verilir (`thumb_offset` ile birlikte kullanılmaz).
Seri adı: **3Dükkanı Hikayeleri** (hikâye filmleri: yılbaşı, Dedemin Radyosu, Ada'nın Yeni Arkadaşı, Pıtır'ın Yaması). Her kapağın üstünde `video3d/seri_tabela.js` tabelası bulunur; yeni kapakta sahnenin y 316–460 aralığını boş bırak. Izgara yalnızca y 240–1680 alanını gösterir; sağ üstte Reels simgesi, sol altta (y 1520+) izlenme sayısı biner: başlık y 1560 üstünde bitsin.

## Beğen + takip et kartı (hikâye filmleri)

Her hikâye filminde, anlatımın sustuğu "baskı" sahnesinde bir kez görünür: `video3d/takip.js` (görüntü), `video3d/takip_ses.py` (ses). Montaj dosyasında `const TK = require('./takip.js')(başlangıç_sn, 'normal' | 'kisa')`. Kart y 250–426 aralığındadır; o anda karakterlerin gözlerini kapatmadığını önizlemeyle kontrol et.

## Ortak film altyapısı (Aya Merdiven, Duvardaki İsim, Babaannemin Kurabiyesi, Suçlu Kim?)

`video3d/film.py` ortak sahne, ışık, kamera ve render döngüsüdür. Her film kendi `video3d/<film>.py` dosyasında sahnelerini ve `durum(i)` işlevini yazar. `<film>`: `ay`, `isim`, `kurabiye`, `suclu`.

1. Doku klasörü: `outfit800.ttf` (Outfit, kalınlık 800) ve filmin çizimi (`marka/cizim-<film>.png` kopyası `<film>.png` adıyla; kurabiye için ayrıca `kurabiye2.png`).
2. Kareler: `python <film>.py <doku> <kareler>` (yarıda kalırsa aynı komut kaldığı yerden sürer; ikinci süreci `RD_TERS=1` ile sondan başlat). Deneme: üçüncü değer kare numaraları, `RD_OLCEK=35`.
3. Ses: `python3 <film>_ses.py` (çalgılar ve karışım `ses_ortak.py` içinde).
4. Montaj: `node hikaye.js <film> <kareler> <çıktı.mp4>`. Alt yazılar, takip kartı ve kapanış `hikaye_ayar.js` içindedir. Önizleme: çıktı yerine klasör, sonuna saniyeler.
5. Kapak: `python hikaye_kapak.py <doku> <klasör> <film>`, sonra `node hikaye_kapak.js <film> <klasör> <çıktı.jpg>`.

