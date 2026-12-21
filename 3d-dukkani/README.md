# 3D Dükkanı · Instagram gönderi kiti

@3dukkani Instagram hesabının günlük gönderileri burada üretilir ve buradan paylaşılır.

- `plan.json`: Gönderi planı. Her gönderinin tarihi, kart içeriği, Instagram açıklaması, `onay` ve `paylasildi` bilgisi.
- `uret.js`: Kartları üretir: `node 3d-dukkani/uret.js [YYYY-AA-GG]` → `gonderiler/<tarih>.jpg` (1080×1350, 4:5).
- `marka/`: Logo, gönderi logosu ve Outfit fontu (OFL lisanslı).
- `gonderiler/`: Paylaşılacak JPEG görseller. Repo herkese açık olduğu için Instagram görseli buradan çeker.

Tüm çalışma `claude/sleepy-planck-kpncdo` dalında yapılır.

## Marka kuralları

- Renkler: zemin `#EAE9E3`, koyu `#2E2D2B`, turuncu `#F26B2A`, kart `#F7F5F0`.
- Başlık fontu Outfit (Türkçe karakterleri destekler). Fredoka kullanma: "ş" harfini bozuyor.
- Kart türleri: Ayar kartı (sorun + 3-4 ayar), Özel gün fikirleri, Dükkân hesabı (satış/maliyet).
- Her ayar değeri doğru ve dilimleyicide bulunabilir olmalı; menü yolunu `not` alanına yaz.
- Açıklamalar Türkçe, sonunda "Kaydet" çağrısı, bir soru ve `#3DDükkanı` etiketi.

## Günlük paylaşım (her gün ~12:30, Türkiye saati)

1. `git fetch origin claude/sleepy-planck-kpncdo && git checkout claude/sleepy-planck-kpncdo && git pull`
2. Bugünün tarihini Türkiye saatine göre bul: `TZ=Europe/Istanbul date +%F`.
3. `plan.json` içinde bu tarihli gönderiyi bul. Gönderi yoksa, `onay` false ise ya da `paylasildi` true ise **hiçbir şey paylaşma**, durumu raporla ve bitir.
4. Görsel adresi: `https://raw.githubusercontent.com/yemrede/slicers/claude/sleepy-planck-kpncdo/3d-dukkani/gonderiler/<tarih>.jpg`
   `curl -sI` ile 200 döndüğünü ve içeriğin `image/jpeg` olduğunu doğrula. Dönmüyorsa paylaşma, raporla.
5. Windsor `instagram_create_image_post` ile paylaş:
   - `account`: `17841471210828710` (@3dukkani)
   - `image_url`: yukarıdaki adres
   - `caption`: gönderinin `aciklama` alanı
   - `alt_text`: gönderinin `konu` alanı
6. Başarılıysa `paylasildi: true` ve dönen medya kimliğini `medya_id` olarak yaz, commit et ve dala push et.
   Başarısızsa tekrar deneme; hatayı raporla.

## Haftalık hazırlık (her cumartesi)

1. Dalı güncelle (yukarıdaki 1. adım).
2. Gelecek pazartesiden itibaren 7 gün için `plan.json`'a yeni gönderiler ekle (`onay: false`, `paylasildi: false`).
   Karışım: 3 ayar kartı, 2 özel gün / hediye fikri, 1 dükkân hesabı, 1 serbest (soru, anket, karşılaştırma).
   Yaklaşan özel günleri gözet (14 Şubat, 8 Mart, Ramazan Bayramı, 23 Nisan, Anneler Günü, Babalar Günü…).
   Daha önce işlenmiş konuları tekrar etme.
3. `node 3d-dukkani/uret.js <tarih>` ile her görseli üret, görsellere bakıp taşma veya bozuk karakter olmadığını kontrol et.
4. Commit et, push et, kullanıcıya 7 görseli ve açıklamaları gönder, onay iste.
5. Kullanıcı onaylarsa ilgili gönderilerde `onay: true` yap, commit et, push et. Değişiklik isterse düzeltip yeniden sor.
