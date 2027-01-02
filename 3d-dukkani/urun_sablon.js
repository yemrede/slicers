// Ürün satış görseli şablonu (1080x1350, 2x): node urun_sablon.js <urun.json> <çıktı_klasörü> [sablon,sablon]
// urun.json: { ust, alt, cta, rozet, renk:{zemin,koyu,acik,ara}, foto:[{ad, dosya, zemin, yazi, nokta:[{t,x,y,ex,ey}]}] }  (nokta değerleri fotoğrafın yüzdesi)
// Kullanım: NODE_PATH=$(npm root -g) node urun_sablon.js ...
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [,, AYAR, CIK, SEC] = process.argv, U = JSON.parse(fs.readFileSync(AYAR)), M = path.join(__dirname, 'marka');
const b64 = f => fs.readFileSync(f).toString('base64'), R = { zemin: '#9B1B26', koyu: '#2B1B15', acik: '#F3EADB', ara: '#8A6248', ...U.renk };
const LS = 'data:image/png;base64,' + b64(path.join(M, 'logo-seffaf.png'));

// Basamaklı kilim elması: n yarıçap (kare sayısı), h kare boyu
const elmas = (cx, cy, n, h, renkler) => { let s = ''; renkler.forEach((c, i) => { const r = n - i * (n > 4 ? 2 : 1.5); if (r < 0) return; for (let y = -Math.ceil(r); y <= r; y++) { const w = Math.floor(r - Math.abs(y)); if (w < 0) continue; s += `<rect x="${cx - (w + .5) * h}" y="${cy + (y - .5) * h}" width="${(2 * w + 1) * h}" height="${h + .6}" fill="${c}"/>`; } }); return s; };
const arti = (cx, cy, h, c) => `<rect x="${cx - 1.5 * h}" y="${cy - h / 2}" width="${3 * h}" height="${h}" fill="${c}"/><rect x="${cx - h / 2}" y="${cy - 1.5 * h}" width="${h}" height="${3 * h}" fill="${c}"/>`;
// Ürünün kendi basamaklı beyaz şeridi: yatay kenar
const basamak = (w, renk, alt, p = 72, a = 15, k = 34) => { const ust = []; for (let x = -p; x < w + p; x += p) ust.push([x, 0], [x + p / 4, 0], [x + p / 4, a], [x + p / 2, a], [x + p / 2, 2 * a], [x + 3 * p / 4, 2 * a], [x + 3 * p / 4, a], [x + p, a]); const yol = d => ust.map(([x, y], i) => `${i ? 'L' : 'M'}${x} ${y + d}`).join(''); return `<path d="${yol(0)}L${w + p} 400L${-p} 400Z" fill="${renk}"/><path d="${yol(k)}L${w + p} 400L${-p} 400Z" fill="${alt}"/>`; };

const S = {
  // 1) Kilim kenarı: fotoğraf + ürünün basamaklı şeridi + kırmızı pano
  kenar: f => `<img class=f src="${f.d}" style="left:0;top:0;width:1080px;height:1080px">
   <div class=rz style="top:44px;left:44px"><img src="${LS}"></div>
   <svg style="left:0;top:1012px" width=1080 height=338 viewBox="0 0 1080 338">${basamak(1080, R.acik, R.zemin)}</svg>
   <div style="left:64px;right:64px;top:1096px;color:${R.acik}"><div style="font:500 44px/1.1 Outfit;color:#F0C9A8">${U.ust}</div><div style="font:700 66px/1.12 Outfit;letter-spacing:-1.8px;margin-top:6px;white-space:nowrap" class=sig>${U.alt}</div></div>
   <div style="left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;color:${R.acik}"><b style="font:600 32px Outfit">${U.cta}</b><span style="font:500 32px Outfit;color:#F0C9A8">@3dukkanimiz</span></div>`,
  // 2) Sade: fotoğraf masanın rengine doğru erir
  sade: f => `<div style="inset:0;background:${f.zemin}"></div><img class=f src="${f.d}" style="left:0;top:0;width:1080px;height:1080px;-webkit-mask-image:linear-gradient(180deg,#000 86%,transparent 99.5%)">
   <div style="left:0;right:0;top:1046px;text-align:center;color:${f.yazi}"><div style="font:300 62px/1.1 Outfit;letter-spacing:-.6px">${U.ust}</div><div class=sig style="font:700 62px/1.16 Outfit;letter-spacing:-1.6px;white-space:nowrap;display:inline-block">${U.alt}</div></div>
   <div style="left:72px;right:72px;bottom:46px;display:flex;justify-content:space-between;align-items:center;color:${f.yazi};font:500 31px Outfit"><span>${U.cta}</span><img src="${LS}" ${f.acikLogo ? "class=ak" : ""} style="height:84px"><span>@3dukkanimiz</span></div>`,
  // 3) Dokuma: ürünün motifi çerçeve olur
  dokuma: f => { const H = require('./kilim_harf.js').yaz(U.ust.toLocaleUpperCase('tr'), 5.6, { govde: R.zemin, ic: '#E9B98F', nokta: R.koyu, noktaIc: R.zemin }); let p = ''; const c = [R.acik, R.ara, R.koyu]; for (let i = 0; i < 9; i++) for (const y of [42, 1308]) { const x = 60 + i * 120; p += i % 2 ? elmas(x, y, 3, 7, c) : elmas(x, y, 5, 7, c); if (i < 8) p += arti(x + 60, y, 6, R.ara); }
    for (let i = 1; i < 10; i++) for (const x of [42, 1038]) { const y = 42 + i * 126.6; p += i % 2 ? elmas(x, y, 3, 7, c) : elmas(x, y, 5, 7, c); p += arti(x, y - 63, 6, R.ara); if (i === 9) p += arti(x, y + 63, 6, R.ara); }
    return `<div style="inset:0;background:${R.zemin}"></div><svg style="left:0;top:0" width=1080 height=1350>${p}</svg>
   <div style="left:90px;top:90px;width:900px;height:1170px;background:${R.acik}"></div><img class=f src="${f.d}" style="left:104px;top:104px;width:872px;height:838px;object-fit:cover;object-position:50% 60%">
   ${H ? `<div style="left:${540 - H.w / 2}px;top:966px;width:${H.w}px">${H.svg}</div>` : `<div style="left:104px;right:104px;top:980px;text-align:center;font:600 56px Outfit;color:${R.zemin}">${U.ust}</div>`}
   <div style="left:104px;right:104px;top:1072px;text-align:center;color:${R.koyu}"><div class=sig data-w=790 style="font:600 58px/1.16 Outfit;letter-spacing:-1.3px;white-space:nowrap">${U.alt}</div></div>
   <div style="left:138px;right:138px;bottom:110px;height:74px;display:flex;justify-content:space-between;align-items:center;color:${R.koyu};font:600 29px Outfit"><img src="${LS}" style="height:74px"><svg width=300 height=36 viewBox="0 0 300 36">${[0, 1, 2, 3, 4].map(i => (i % 2 ? arti(30 + i * 60, 18, 5, R.ara) : elmas(30 + i * 60, 18, 3, 5, [R.zemin, R.acik, R.koyu]))).join('')}</svg><span>@3dukkanimiz</span></div>`; },
  // 3b) Dokuma, hikâye boyu (1080x1920): yazılar Instagram'ın üst/alt düğmelerinden uzakta, altta çıkartma için yer var
  hikaye: f => { const H = require('./kilim_harf.js').yaz(U.ust.toLocaleUpperCase('tr'), 5.6, { govde: R.zemin, ic: '#E9B98F', nokta: R.koyu, noktaIc: R.zemin }); let p = ''; const c = [R.acik, R.ara, R.koyu];
    for (let j = 0; j < 16; j++) { const y = 60 + j * 120; for (let i = 0; i < 9; i++) { const x = 60 + i * 120, ic = y > 250 && y < 1650 && x > 100 && x < 980; if (ic) continue; p += (i + j) % 2 ? elmas(x, y, 3, 7, c) : elmas(x, y, 5, 7, c); if (i < 8 && !(y > 250 && y < 1650)) p += arti(x + 60, y, 6, R.ara); if (j < 15 && !(y + 60 > 222 && y + 60 < 1670 && x > 100 && x < 980)) p += arti(x, y + 60, 6, R.ara); } }
    return `<div style="inset:0;background:${R.zemin}"></div><svg style="left:0;top:0" width=1080 height=1920>${p}</svg>
   <div style="left:106px;top:236px;width:868px;height:1428px;background:${R.acik}"></div><img class=f src="${f.d}" style="left:120px;top:250px;width:840px;height:850px;object-fit:cover;object-position:${f.odak || '50%'} 50%">
   <div style="left:${540 - H.w / 2}px;top:1134px;width:${H.w}px">${H.svg}</div>
   <div style="left:120px;right:120px;top:1250px;text-align:center;color:${R.koyu}"><div class=sig data-w=790 style="font:600 58px/1.16 Outfit;letter-spacing:-1.3px;white-space:nowrap">${U.alt}</div></div>
   <svg style="left:390px;top:1344px" width=300 height=36 viewBox="0 0 300 36">${[0, 1, 2, 3, 4].map(i => (i % 2 ? arti(30 + i * 60, 18, 5, R.ara) : elmas(30 + i * 60, 18, 3, 5, [R.zemin, R.acik, R.koyu]))).join('')}</svg>
   <div style="left:160px;right:160px;top:1540px;height:96px;display:flex;justify-content:space-between;align-items:center;color:${R.koyu};font:600 36px Outfit"><img src="${LS}" style="height:96px"><span>@3dukkanimiz</span></div>`; },
  // 4) Sayfa kartı: bilgi videolarımızın beyaz başlık kartı + işaretler
  kart: f => `<div style="inset:0;background:#EAE9E3"></div>
   <img class=f src="${f.d}" style="left:40px;top:268px;width:1000px;height:940px;object-fit:cover;object-position:50% 62%;border-radius:44px">
   <svg style="left:0;top:0" width=1080 height=1350>${f.nokta.map(n => `<line x1="${n.ex}" y1="${n.ey}" x2="${n.x}" y2="${n.y}" stroke="#fff" stroke-width=5 /><circle cx="${n.x}" cy="${n.y}" r=12 fill="#F26B2A" stroke="#fff" stroke-width=5 />`).join('')}</svg>
   ${f.nokta.map(n => `<div style="left:${n.ex}px;top:${n.ey}px;transform:translate(-50%,-50%);background:#fff;color:#2E2D2B;border-radius:20px;padding:12px 22px;font:700 33px Outfit;white-space:nowrap;box-shadow:0 8px 22px rgba(0,0,0,.25)">${n.t}</div>`).join('')}
   <div style="left:40px;right:40px;top:66px;height:236px;background:#FCFAF4;border-radius:40px;box-shadow:0 14px 34px rgba(60,40,20,.16);text-align:center;padding-top:50px;color:#2E2D2B"><div style="font:600 58px/1.1 Outfit;letter-spacing:-1.4px">${U.ust}</div><div class=sig data-w=920 style="font:700 64px/1.16 Outfit;letter-spacing:-1.8px;color:#F26B2A;white-space:nowrap;display:inline-block">${U.alt}</div></div>
   <div style="left:50%;top:40px;transform:translateX(-50%);background:#F26B2A;color:#fff;border-radius:30px;padding:10px 30px;font:600 31px Outfit;white-space:nowrap">${U.rozet}</div>
   <div style="left:60px;right:60px;bottom:34px;height:84px;display:flex;justify-content:space-between;align-items:center"><img src="${LS}" style="height:84px"><span style="background:#2E2D2B;color:#fff;border-radius:42px;padding:18px 38px;font:600 34px Outfit">${U.cta}</span><span style="font:600 31px Outfit;color:#2E2D2B">@3dukkanimiz</span></div>`,
};
(async () => {
  fs.mkdirSync(CIK, { recursive: true }); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (const s of (SEC ? SEC.split(',') : Object.keys(S))) for (const f of U.foto) {
    f.d = 'data:image/jpeg;base64,' + b64(path.resolve(path.dirname(AYAR), f.dosya));
    const boy = s === 'hikaye' ? 1920 : 1350; await p.setViewportSize({ width: 1080, height: boy });
    await p.setContent(`<style>@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64(path.join(M, 'outfit.ttf'))});font-weight:100 900}*{margin:0;box-sizing:border-box}body{width:1080px;height:${boy}px;overflow:hidden;position:relative;font-family:Outfit}body>*{position:absolute}
.rz{background:rgba(252,250,244,.94);border-radius:28px;padding:15px 20px;box-shadow:0 8px 24px rgba(0,0,0,.22)}.rz img{height:88px;display:block}</style>${S[s](f)}`);
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode()));
      for (const i of document.querySelectorAll('.ak')) { const c = document.createElement('canvas'); c.width = i.naturalWidth; c.height = i.naturalHeight; const x = c.getContext('2d'); x.drawImage(i, 0, 0); const d = x.getImageData(0, 0, c.width, c.height), a = d.data; for (let k = 0; k < a.length; k += 4) if (Math.max(a[k], a[k + 1], a[k + 2]) - Math.min(a[k], a[k + 1], a[k + 2]) < 50) { a[k] = 247; a[k + 1] = 235; a[k + 2] = 221; } x.putImageData(d, 0, 0); i.src = c.toDataURL(); await i.decode(); } // koyu zeminde logonun siyahları krem olur
      document.querySelectorAll('.sig').forEach(e => { const w = +(e.dataset.w || 952); let n = parseFloat(getComputedStyle(e).fontSize); e.style.display = 'inline-block'; while (e.offsetWidth > w && n > 30) e.style.fontSize = (n -= 1) + 'px'; }); });
    const o = path.join(CIK, `${s}-${f.ad}.jpg`); await p.screenshot({ path: o, type: 'jpeg', quality: 93 }); console.log(o);
  } await b.close();
})();
