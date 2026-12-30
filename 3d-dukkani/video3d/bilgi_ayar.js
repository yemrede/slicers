// 3B bilgi videolarının yazıları. h: üst kart, e: sahnedeki noktaya bağlı etiket (p: anc.json adı ya da [x,y]), m: alt yazıda kısaltılan sözler, gec: geçiş sesleri
const d = (t, a, b) => `<i class="v" data-t="${t}" data-a="${a}" data-b="${b}"></i>`, satir = (ad, v) => `<div class="r"><span>${ad}</span>${v}</div>`;
const panel = (ad, ...r) => `<div class="pn"><div class="pb">${ad}</div>${r.join('')}</div>`;
module.exports = {
  destek: { n: 694, et: 'Ayar Kartı #02', kay: 25.55, kart: 'Destek ayarı', ozet: [['Üst Z mesafesi', '0,2 mm'], ['Arayüz katmanı', '3']], gec: [5.6, 11.8, 18.5, 23.4, 25.5],
    m: [['sıfır virgül iki milimetre', '0,2 mm'], ['üç', '3']],
    h: [[0, 5.6, 'Destekler<br><b>sökülmüyor</b> mu?'], [5.6, 11.75, 'Sorun<br><b>aradaki boşlukta</b>'], [11.75, 22.45, panel('Dilimleyici › Destek', satir('Üst Z mesafesi', d(13.8, '0 mm', '0,2 mm')), satir('Üst arayüz katmanı', d(19.7, '0', '3')))], [22.45, 25.55, 'Tek hamlede<br><b>ayrılıyor</b>']],
    e: [{ a: 8.9, b: 11.7, t: 'Boşluk 0 mm', p: 'ust', x: 540, y: 900, c: 'k' }, { a: 14.4, b: 18.3, t: '0,2 mm boşluk', p: 'alt', x: 540, y: 1200, c: 't' }, { a: 19.6, b: 22.2, t: '3 arayüz katmanı', p: 'a0', x: 540, y: 1215, c: 's' }] },
};
