// 3D Dükkanı gönderi üreticisi
// Kullanım: node 3d-dukkani/uret.js            -> plan.json'daki tüm gönderileri üretir
//           node 3d-dukkani/uret.js 2026-12-22 -> yalnızca o günün gönderisini üretir
// Çıktı: 3d-dukkani/gonderiler/<tarih>.jpg (1080x1350, Instagram 4:5)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const DIR = __dirname;
const K = '#2E2D2B', O = '#F26B2A', BG = '#EAE9E3', T = '#5E5B56', CARD = '#F7F5F0';

const ICON = (() => {
  const S = `fill="none" stroke="${O}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"`;
  return {
    sus: `<circle cx="32" cy="38" r="20" ${S}/><path d="M26 12h12v6H26zM20 38h24" ${S}/>`,
    kar: `<path d="M32 6v52M9.5 19l45 26M9.5 45l45-26M26 10l6 6 6-6M26 54l6-6 6 6" ${S}/>`,
    yazi: `<rect x="6" y="40" width="52" height="12" rx="3" ${S}/><path d="M12 40V22h8v18M26 40V18h8v22M40 40V22h8v18" ${S}/>`,
    agac: `<path d="M32 6L14 32h8L10 50h44L42 32h8z M28 50v8h8v-8" ${S}/>`,
    zil: `<path d="M16 44c0-18 6-30 16-30s16 12 16 30z M10 44h44M32 8v6" ${S}/><circle cx="32" cy="52" r="4" ${S}/>`,
    yildiz: `<path d="M32 6l7.6 15.4 17 2.5-12.3 12 2.9 16.9L32 44.8l-15.2 8 2.9-16.9-12.3-12 17-2.5z" ${S}/>`,
    halka: `<ellipse cx="32" cy="32" rx="22" ry="22" ${S}/><ellipse cx="32" cy="32" rx="13" ry="13" ${S}/><path d="M32 4v6M32 54v6" ${S}/>`,
    kart: `<path d="M8 44 L32 20 L56 44 Z" ${S}/><path d="M18 40h28" ${S}/><path d="M24 34h16" ${S}/>`,
    mum: `<rect x="22" y="26" width="20" height="30" rx="3" ${S}/><path d="M32 26v-6M32 8c4 4 4 8 0 12c-4-4-4-8 0-12z" ${S}/>`,
  };
})();

const ILLUS = {
  dikis: () => {
    const vase = (id, seam) => {
      const p = 'M-70 -150 C-70 -110 -105 -70 -105 0 C-105 80 -80 130 -60 150 H60 C80 130 105 80 105 0 C105 -70 70 -110 70 -150Z';
      let lines = ''; for (let y = -146; y < 150; y += 10) lines += `<rect x="-120" y="${y}" width="240" height="4" fill="rgba(0,0,0,.09)"/>`;
      let s = ''; if (seam) for (let y = -145; y < 150; y += 10) s += `<ellipse cx="22" cy="${y + 3}" rx="5" ry="3.2" fill="${K}" opacity=".75"/>`;
      return `<clipPath id="${id}"><path d="${p}"/></clipPath><path d="${p}" fill="${CARD}"/><g clip-path="url(#${id})">${lines}${s}</g><path d="${p}" fill="none" stroke="${K}" stroke-width="5"/>`;
    };
    return `<div class="ill"><div><svg width="300" height="345" viewBox="-150 -165 300 330">${vase('a', true)}
<circle cx="22" cy="0" r="40" fill="none" stroke="${O}" stroke-width="5" stroke-dasharray="10 8"/><path d="M62 -10 L120 -50" stroke="${O}" stroke-width="4"/>
<text x="124" y="-56" font-family="Outfit" font-weight="600" font-size="22" fill="${O}" text-anchor="middle">dikiş</text></svg><div class="lab">Önce</div></div>
<div><svg width="300" height="345" viewBox="-150 -165 300 330">${vase('b', false)}
<circle cx="100" cy="-125" r="26" fill="${O}"/><path d="M88 -125 l9 9 l16 -18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="lab">Sonra</div></div></div>`;
  },
  sus: (isim) => `<div class="ill" style="height:420px"><svg width="440" height="420" viewBox="0 0 520 470">
<defs><pattern id="l" width="10" height="7" patternUnits="userSpaceOnUse"><rect width="10" height="7" fill="${O}"/><rect y="5.5" width="10" height="1.5" fill="rgba(0,0,0,.12)"/></pattern></defs>
<path d="M260 10 v60" stroke="${T}" stroke-width="4"/><rect x="225" y="62" width="70" height="40" rx="8" fill="#C9C6BF"/>
<ellipse cx="270" cy="460" rx="160" ry="10" fill="rgba(0,0,0,.12)"/><circle cx="260" cy="270" r="180" fill="url(#l)"/>
<ellipse cx="200" cy="180" rx="60" ry="34" fill="rgba(255,255,255,.22)" transform="rotate(-30 200 180)"/>
<text x="260" y="300" text-anchor="middle" font-family="Outfit" font-weight="800" font-size="96" fill="${K}">${isim}</text>
<text x="260" y="352" text-anchor="middle" font-family="JetBrains Mono" font-weight="700" font-size="30" fill="${K}" letter-spacing="6">2027</text></svg></div>`,
  yildiz: () => `<div class="ill" style="height:260px;margin-top:10px"><svg width="290" height="260" viewBox="-180 -170 360 340">
<defs><radialGradient id="g"><stop offset="0" stop-color="#FFE6B8"/><stop offset=".55" stop-color="#FFB46B" stop-opacity=".55"/><stop offset="1" stop-color="${BG}" stop-opacity="0"/></radialGradient></defs>
<circle r="170" fill="url(#g)"/><path d="M0 -130 L30 -42 L124 -40 L49 16 L76 106 L0 52 L-76 106 L-49 16 L-124 -40 L-30 -42Z" fill="rgba(255,255,255,.55)" stroke="${O}" stroke-width="6" stroke-linejoin="round"/>
<circle r="16" fill="#FFF3D6"/></svg></div>`,
};

const CSS = `@font-face{font-family:Outfit;src:url(marka/outfit.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;background:${BG};font-family:Inter;color:${K};position:relative;overflow:hidden}
.w{padding:72px 76px}
.tag{font-family:'JetBrains Mono';font-weight:700;font-size:22px;letter-spacing:4px;color:${O};display:flex;align-items:center;gap:12px;text-transform:uppercase}
.tag:before{content:"";width:14px;height:14px;border-radius:4px;background:${O}}
h1{font-family:Outfit;font-weight:700;font-size:74px;line-height:1.04;letter-spacing:-1px;margin-top:22px}
h1 em{font-style:normal;color:${O}}
.sub{font-size:29px;color:${T};margin-top:16px;line-height:1.35}.sub b{color:${K}}
.ill{display:flex;justify-content:center;gap:120px;margin-top:22px;height:385px}
.lab{font-family:Outfit;font-weight:600;font-size:28px;text-align:center;margin-top:-4px}
.rows{display:flex;flex-direction:column;gap:14px;margin-top:26px}
.r{display:flex;align-items:center;gap:22px;background:${CARD};border-radius:22px;padding:18px 24px;border:2px solid rgba(46,45,43,.08)}
.n{font-family:Outfit;font-weight:700;font-size:42px;color:#fff;background:${O};width:64px;height:64px;border-radius:18px;display:flex;align-items:center;justify-content:center;flex:none}
.r h3{font-family:Outfit;font-weight:600;font-size:31px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.chip{font-family:'JetBrains Mono';font-weight:700;font-size:20px;background:${K};color:${BG};padding:4px 11px;border-radius:8px}
.r p{font-size:21px;color:${T};margin-top:5px;line-height:1.3}
.rows.buyuk{gap:22px;margin-top:40px}.rows.buyuk .r{padding:30px 30px}.rows.buyuk .r h3{font-size:38px}.rows.buyuk .r p{font-size:25px;margin-top:8px}.rows.buyuk .chip{font-size:22px}
.r .t{margin-left:auto;font-family:'JetBrains Mono';font-weight:700;font-size:30px;color:${O};white-space:nowrap}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:40px}
.g{background:${CARD};border:2px solid rgba(46,45,43,.08);border-radius:22px;padding:24px 26px;height:236px}
.g .top{display:flex;justify-content:space-between;align-items:center}.g svg{width:60px;height:60px}
.g h3{font-family:Outfit;font-weight:600;font-size:30px;margin-top:14px}.g p{font-size:21px;color:${T};margin-top:6px;line-height:1.3}
.specs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:22px}
.spec{background:${CARD};border:2px solid rgba(46,45,43,.08);border-radius:20px;padding:18px 20px}
.spec b{display:block;font-family:'JetBrains Mono';font-size:18px;color:${T};font-weight:600;letter-spacing:1px}
.spec span{display:block;font-family:Outfit;font-size:34px;font-weight:700;margin-top:4px}
.tip{margin-top:18px;background:rgba(242,107,42,.10);border:2px solid rgba(242,107,42,.45);border-radius:20px;padding:20px 24px;font-size:24px;line-height:1.4}
.tip strong{color:${O}}
.note{font-size:18px;color:#8A867F;margin-top:14px;line-height:1.4}
.foot{position:absolute;left:0;right:0;bottom:0;height:118px;background:${K};display:flex;align-items:center;justify-content:space-between;padding:0 76px}
.foot span{font-family:Outfit;font-weight:600;font-size:32px;color:${BG}}.foot span b{color:${O};font-weight:600}
.foot img{height:78px}`;

function body(p) {
  let h = `<div class="tag">${p.etiket}</div><h1>${p.baslik}</h1>`;
  if (p.alt) h += `<div class="sub">${p.alt}</div>`;
  if (p.cizim) h += ILLUS[p.cizim](p.cizimMetni);
  if (p.satirlar) h += `<div class="rows${p.cizim ? '' : ' buyuk'}">${p.satirlar.map((r, i) => `<div class="r"><div class="n">${i + 1}</div><div><h3>${r.ad}${r.deger ? ` <span class="chip">${r.deger}</span>` : ''}</h3>${r.aciklama ? `<p>${r.aciklama}</p>` : ''}</div>${r.sure ? `<div class="t">${r.sure}</div>` : ''}</div>`).join('')}</div>`;
  if (p.izgara) h += `<div class="grid">${p.izgara.map(g => `<div class="g"><div class="top"><svg viewBox="0 0 64 64">${ICON[g.ikon]}</svg><span class="chip">${g.sure}</span></div><h3>${g.ad}</h3><p>${g.aciklama}</p></div>`).join('')}</div>`;
  if (p.ozellikler) h += `<div class="specs">${p.ozellikler.map(s => `<div class="spec"><b>${s[0]}</b><span>${s[1]}</span></div>`).join('')}</div>`;
  if (p.ipucu) h += `<div class="tip">${p.ipucu}</div>`;
  if (p.not) h += `<div class="note">${p.not}</div>`;
  return `<html><head><style>${CSS}</style></head><body><div class="w">${h}</div>
<div class="foot"><span>${p.altSerit || 'Kaydet, <b>bir dahaki baskında</b> lazım olacak.'}</span><img src="marka/logo-acik.png"></div></body></html>`;
}

async function main() {
  const plan = JSON.parse(fs.readFileSync(path.join(DIR, 'plan.json'), 'utf8'));
  const only = process.argv[2];
  const list = plan.gonderiler.filter(g => (g.tur || 'gorsel') === 'gorsel' && (!only || g.tarih === only));
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const g of list) {
    const tmp = path.join(DIR, `.tmp-${g.tarih}.html`);
    fs.writeFileSync(tmp, body(g.kart));
    await page.goto('file://' + tmp);
    await page.waitForTimeout(300);
    const out = path.join(DIR, 'gonderiler', `${g.tarih}.jpg`);
    await page.screenshot({ path: out, type: 'jpeg', quality: 92 });
    fs.unlinkSync(tmp);
    console.log('üretildi:', out);
  }
  await b.close();
}

module.exports = { ICON, ILLUS, K, O, BG, T, CARD };
if (require.main === module) main();
