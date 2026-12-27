// 3D Dükkanı infografik video üreticisi (Reels, 1080x1920, 30 fps)
// Kullanım: node 3d-dukkani/video.js [YYYY-AA-GG] -> plan.json'daki 'reels' gönderileri için videolar/<tarih>.mp4
// Her videonun kapak karesini (ms) plan.json'a 'kapak_ms' olarak yazar.
// plan.json'daki kart içeriğini sahne sahne canlandırır; arka planda marka/muzik.wav çalar (python3 3d-dukkani/muzik.py ile üretilir).
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const { ICON, ILLUS, K, O, BG, T, CARD } = require('./uret.js');

const DIR = __dirname;
const FPS = 30;

function build(p) {
  // Zamanlama (saniye)
  let t = 0.3;
  const at = (dt) => { const v = t; t += dt; return v; };
  const tTag = at(0.25), tH1 = at(0.5), tSub = at(p.alt ? 1.1 : 0.2);
  const tIll = p.cizim ? at(1.6) : null;
  const items = p.satirlar || p.izgara || [];
  const tItems = items.map(() => at(p.izgara ? 1.3 : 2.1));
  const tSpecs = p.ozellikler ? at(1.8) : null;
  const tTip = p.ipucu ? at(2.6) : null;
  const tNote = p.not ? at(1.2) : null;
  t += 1.8;
  const tOut = t; const dur = t + 3.2;
  const d = (s) => `style="animation-delay:${s.toFixed(2)}s"`;

  let h = `<div class="tag a-up" ${d(tTag)}>${p.etiket}</div><h1 class="a-up" ${d(tH1)}>${p.baslik}</h1>`;
  if (p.alt) h += `<div class="sub a-up" ${d(tSub)}>${p.alt}</div>`;
  if (p.cizim) h += `<div class="a-pop" ${d(tIll)}>${ILLUS[p.cizim](p.cizimMetni)}</div>`;
  if (p.satirlar) h += `<div class="rows">${p.satirlar.map((r, i) => `<div class="r a-left" ${d(tItems[i])}><div class="n a-num" ${d(tItems[i] + 0.15)}>${i + 1}</div><div><h3>${r.ad}${r.deger ? ` <span class="chip">${r.deger}</span>` : ''}</h3>${r.aciklama ? `<p>${r.aciklama}</p>` : ''}</div>${r.sure ? `<div class="t">${r.sure}</div>` : ''}</div>`).join('')}</div>`;
  if (p.izgara) h += `<div class="grid">${p.izgara.map((g, i) => `<div class="g a-pop" ${d(tItems[i])}><div class="top"><svg viewBox="0 0 64 64">${ICON[g.ikon]}</svg><span class="chip">${g.sure}</span></div><h3>${g.ad}</h3><p>${g.aciklama}</p></div>`).join('')}</div>`;
  if (p.ozellikler) h += `<div class="specs">${p.ozellikler.map((s, i) => `<div class="spec a-up" ${d(tSpecs + i * 0.2)}><b>${s[0]}</b><span>${s[1]}</span></div>`).join('')}</div>`;
  if (p.ipucu) h += `<div class="tip a-up" ${d(tTip)}>${p.ipucu}</div>`;
  if (p.not) h += `<div class="note a-up" ${d(tNote)}>${p.not}</div>`;

  const css = `@font-face{font-family:Outfit;src:url(marka/outfit.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:${BG};font-family:Inter;color:${K};position:relative;overflow:hidden}
.bgrid{position:absolute;inset:0;background-image:linear-gradient(rgba(46,45,43,.045) 2px,transparent 2px),linear-gradient(90deg,rgba(46,45,43,.045) 2px,transparent 2px);background-size:60px 60px}
.bar{position:absolute;left:76px;right:76px;top:150px;height:10px;border-radius:5px;background:rgba(46,45,43,.10)}
.fil{position:absolute;left:0;top:0;height:10px;border-radius:5px;background:${O};width:0;animation:grow ${dur}s linear forwards}
.noz{position:absolute;top:-62px;left:0;width:56px;margin-left:-28px;animation:move ${dur}s linear forwards}
@keyframes grow{to{width:100%}}@keyframes move{to{left:100%}}
.stage{position:absolute;left:76px;right:76px;top:210px;transform-origin:top center}
.tag{font-family:'JetBrains Mono';font-weight:700;font-size:28px;letter-spacing:5px;color:${O};display:flex;align-items:center;gap:14px;text-transform:uppercase}
.tag:before{content:"";width:18px;height:18px;border-radius:5px;background:${O}}
h1{font-family:Outfit;font-weight:700;font-size:100px;line-height:1.02;letter-spacing:-1.5px;margin-top:26px}
h1 em{font-style:normal;color:${O}}
.sub{font-size:36px;color:${T};margin-top:22px;line-height:1.35}.sub b{color:${K}}
.ill{display:flex;justify-content:center;gap:110px;margin-top:30px;height:400px}
.lab{font-family:Outfit;font-weight:600;font-size:32px;text-align:center}
.rows{display:flex;flex-direction:column;gap:18px;margin-top:34px}
.r{display:flex;align-items:center;gap:26px;background:${CARD};border-radius:28px;padding:24px 28px;border:2px solid rgba(46,45,43,.08);box-shadow:0 10px 30px rgba(46,45,43,.06)}
.n{font-family:Outfit;font-weight:700;font-size:50px;color:#fff;background:${O};width:80px;height:80px;border-radius:22px;display:flex;align-items:center;justify-content:center;flex:none}
.r h3{font-family:Outfit;font-weight:600;font-size:40px;display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.chip{font-family:'JetBrains Mono';font-weight:700;font-size:25px;background:${K};color:${BG};padding:5px 13px;border-radius:10px}
.r p{font-size:28px;color:${T};margin-top:8px;line-height:1.3}
.r .t{margin-left:auto;font-family:'JetBrains Mono';font-weight:700;font-size:36px;color:${O};white-space:nowrap}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:44px}
.g{background:${CARD};border:2px solid rgba(46,45,43,.08);border-radius:26px;padding:28px 28px;height:290px}
.g .top{display:flex;justify-content:space-between;align-items:center}.g svg{width:74px;height:74px}
.g h3{font-family:Outfit;font-weight:600;font-size:36px;margin-top:18px}.g p{font-size:26px;color:${T};margin-top:8px;line-height:1.3}
.specs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:26px}
.spec{background:${CARD};border:2px solid rgba(46,45,43,.08);border-radius:22px;padding:20px 22px}
.spec b{display:block;font-family:'JetBrains Mono';font-size:22px;color:${T};font-weight:600;letter-spacing:1px}
.spec span{display:block;font-family:Outfit;font-size:42px;font-weight:700;margin-top:4px}
.tip{margin-top:24px;background:rgba(242,107,42,.12);border:2px solid rgba(242,107,42,.5);border-radius:24px;padding:24px 28px;font-size:31px;line-height:1.4}
.tip strong{color:${O}}
.note{font-size:24px;color:#8A867F;margin-top:20px;line-height:1.4}
.a-up{animation:up .6s cubic-bezier(.2,.8,.2,1) both}
.a-left{animation:left .6s cubic-bezier(.2,.8,.2,1) both}
.a-pop{animation:pop .7s cubic-bezier(.2,.9,.25,1.2) both}
.a-num{animation:num .5s cubic-bezier(.2,.9,.3,1.4) both}
@keyframes up{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
@keyframes left{from{opacity:0;transform:translateX(-80px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.85)}to{opacity:1;transform:none}}
@keyframes num{from{transform:scale(0) rotate(-20deg)}to{transform:none}}
.out{position:absolute;inset:0;background:${K};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;animation:wipe .7s cubic-bezier(.7,0,.2,1) both;animation-delay:${tOut}s}
@keyframes wipe{from{clip-path:inset(100% 0 0 0)}to{clip-path:inset(0 0 0 0)}}
.out img{width:560px}
.out .c{font-family:Outfit;font-weight:700;font-size:64px;color:${BG};text-align:center;line-height:1.15}
.out .c b{color:${O};font-weight:700}
.out .h{font-family:'JetBrains Mono';font-weight:700;font-size:34px;color:${O};letter-spacing:3px}`;
  const noz = `<svg class="noz" viewBox="0 0 56 60"><rect x="20" y="0" width="16" height="12" rx="3" fill="${K}"/><rect x="2" y="10" width="52" height="30" rx="8" fill="${K}"/><path d="M16 40 H40 L30 56 Q28 59 26 56Z" fill="${K}"/></svg>`;
  const html = `<html><head><style>${css}</style></head><body><div class="bgrid"></div>
<div class="bar"><div class="fil"></div>${noz}</div>
<div class="stage" id="stage">${h}</div>
<div class="out"><img src="marka/logo-acik.png"><div class="c">Kaydet,<br><b>bir dahaki baskında</b><br>lazım olacak.</div><div class="h">@3DUKKANI · TAKİP ET</div></div>
</body></html>`;
  return { html, dur };
}

async function render(g) {
  const { html, dur } = build(g.kart);
  const tmp = path.join(DIR, `.tmp-video-${g.tarih}.html`);
  fs.writeFileSync(tmp, html);
  const frames = fs.mkdtempSync(path.join(require('os').tmpdir(), 'kare-'));
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + tmp);
  await page.waitForTimeout(400);
  // İçerik güvenli alana (üst 210px – alt ~1540px) sığmıyorsa küçült
  await page.evaluate(() => {
    const s = document.getElementById('stage');
    const h = s.scrollHeight, max = 1330;
    if (h > max) s.style.transform = `scale(${max / h})`;
  });
  const n = Math.ceil(dur * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate((ms) => document.getAnimations().forEach(a => { a.pause(); a.currentTime = ms; }), (i / FPS) * 1000);
    await page.screenshot({ path: path.join(frames, `${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 90 });
  }
  await b.close();
  fs.unlinkSync(tmp);
  fs.mkdirSync(path.join(DIR, 'videolar'), { recursive: true });
  const out = path.join(DIR, 'videolar', `${g.tarih}.mp4`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(frames, '%05d.jpg'),
    '-i', path.join(DIR, 'marka', 'muzik.wav'), '-t', dur.toFixed(2),
    '-af', `volume=0.8,afade=t=in:d=0.4,afade=t=out:st=${(dur - 1.6).toFixed(2)}:d=1.6`,
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '20', '-movflags', '+faststart',
    '-c:a', 'aac', '-b:a', '128k', out]);
  fs.rmSync(frames, { recursive: true, force: true });
  console.log('üretildi:', out, `(${dur.toFixed(1)} sn)`);
  return Math.round((dur - 4.2) * 1000); // kapak: kapanıştan hemen önceki tam infografik kare
}

(async () => {
  const plan = JSON.parse(fs.readFileSync(path.join(DIR, 'plan.json'), 'utf8'));
  const only = process.argv[2];
  for (const g of plan.gonderiler.filter(g => g.tur === 'reels' && !g.ozel && !g.sesli && (!only || g.tarih === only))) {
    g.kapak_ms = await render(g);
  }
  fs.writeFileSync(path.join(DIR, 'plan.json'), JSON.stringify(plan, null, 2) + '\n');
})();
