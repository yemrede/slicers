// Yılbaşı filminin üstüne metin, müzik ve kapanışı bindirir (1080x1920, 24 fps)
// Kullanım: NODE_PATH=$(npm root -g) node yilbasi_birlestir.js <kare_klasörü> <çıktı.mp4> [önizleme_sn,sn,...]
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process'); const { chromium } = require('playwright');
const [,, KARE, CIKTI, ONIZLE] = process.argv, MARKA = path.join(__dirname, '..', 'marka');
const fps = 24, n = 816, S3 = 34, DUR = 38, O = '#F26B2A';
const S = [
  { a: 0, b: 3.8, k: 1, h: 'Bu hediyeler<br>mağazada<br><em>satılmıyor.</em>' , p: 'Ada uyurken annesiyle babası bastı.' },
  { a: 4.15, b: 7.3, h: 'Her şey onun<br><em>çizimiyle</em> başladı' },
  { a: 7.6, b: 10.3, no: 1, h: 'Çizdiği canavar<br><em>oyuncağı</em> oldu' },
  { a: 10.8, b: 15.3, no: 2, h: 'Adıyla yanan<br><em>gece lambası</em>', p: 'Harfler beyaz filament, içinde LED ışık.' },
  { a: 15.8, b: 20.3, no: 3, h: 'Kıpır kıpır<br><em>ejderha</em>', p: 'Tek parça basılır. Eklemleri montajsız oynar.' },
  { a: 20.8, b: 23.0, no: 4, h: 'Sıradan bir<br>beyaz <em>levha</em>…' },
  { a: 23.3, b: 25.85, no: 4, h: 'Işığı yakınca<br><em>ailesi</em> beliriyor', p: 'Litofan: kalın katman koyu, ince katman aydınlık.' },
  { a: 26.3, b: 28.6, s: 1, kart: 1, h: 'Ve yılbaşı<br><em>sabahı…</em>' },
  { a: 29.6, b: 33.9, s: 1, h: 'En güzel hediye,<br><em>ona özel</em> olandı.' },
];
const b64 = f => fs.readFileSync(path.join(MARKA, f)).toString('base64');
const html = `<html><head><style>
@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64('outfit.ttf')});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111;font-family:Inter;color:#FFF8EC}
#bg{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(10,12,30,.82),rgba(10,12,30,.62) 50%,rgba(10,12,30,0))}
#g2{background:linear-gradient(rgba(255,246,232,.95),rgba(255,246,232,.75) 45%,rgba(255,246,232,0));height:760px}
.s{position:absolute;left:76px;right:76px;top:220px}.s h1{font:700 100px/1.06 Outfit;letter-spacing:-2.4px;text-shadow:0 4px 30px rgba(0,0,0,.45)}.s h1 em{font-style:normal;color:#FF9A5C}
.k h1{font-size:128px;line-height:1.02;letter-spacing:-3.6px}.s p{font-size:42px;line-height:1.35;margin-top:24px;color:#FFEBD2;text-shadow:0 2px 16px rgba(0,0,0,.6)}
.d{color:#2E2D2B}.d h1{text-shadow:none}.d h1 em{color:#E4571A}
.kart{top:1390px;right:auto;background:#FFF8EC;border-radius:36px;padding:30px 44px 36px;box-shadow:0 14px 50px rgba(0,0,0,.25)}
.no{display:inline-flex;align-items:center;height:62px;padding:0 26px;border-radius:31px;background:${O};color:#fff;font:700 34px Outfit;margin-bottom:22px}
#out{position:absolute;inset:0;background:#2E2D2B;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;color:#EAE9E3}
#out h2{font:700 104px/1.05 Outfit;letter-spacing:-2.5px;text-align:center}#out h2 b{color:${O}}
.iz{display:grid;grid-template-columns:1fr 1fr;gap:22px}.iz div{position:relative;width:400px;height:400px;border-radius:36px;overflow:hidden;background:#111;border:4px solid rgba(255,255,255,.12)}.iz img{position:absolute;width:100%}
.iz i{position:absolute;left:18px;top:18px;width:70px;height:70px;border-radius:20px;background:${O};color:#fff;font:700 44px/70px Outfit;text-align:center}
#out .c{font:600 42px Outfit;color:#D9D6CE}#out .l{display:flex;align-items:center;gap:26px;font:700 32px 'JetBrains Mono';color:${O};letter-spacing:2px}#out .l img{height:120px}
</style></head><body><img id="bg"><div class="g" id="g1"></div><div class="g" id="g2"></div>
${S.map((s, i) => `<div class="s ${s.k ? 'k' : ''} ${s.s ? 'd' : ''} ${s.kart ? 'kart' : ''}" id="s${i}">${s.no ? `<div class="no">${s.no}. hediye</div>` : ''}<h1>${s.h}</h1>${s.p ? `<p>${s.p}</p>` : ''}</div>`).join('')}
<div id="out"><h2>Sen hangisini<br><b>isterdin?</b></h2><div class="iz">${[[9.5, 40], [14.5, 41], [19, 43], [25, 36]].map(([t, y], i) => { const f = path.join(KARE, String(Math.round(t*fps)).padStart(5, '0') + '.jpg'); return `<div>${fs.existsSync(f) ? `<img style="top:-${y*400*16/9/100}px" src="data:image/jpeg;base64,${fs.readFileSync(f).toString('base64')}">` : ''}<i>${i+1}</i></div>`; }).join('')}</div>
<div class="c">Numarasını yorumlara yaz</div><div class="l"><img src="data:image/png;base64,${b64('logo-acik.png')}">@3DUKKANI</div></div>
<script>const S=${JSON.stringify(S)},cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3);
window.ciz=t=>{S.forEach((s,i)=>{const g=s.k?1:eo((t-s.a)/.45),c=1-cl((t-s.b)/.2),e=document.getElementById('s'+i);e.style.opacity=t<s.a&&!s.k?0:g*c;e.style.transform='translateY('+(1-g)*40+'px)'});
document.getElementById('g1').style.opacity=t<26?1:0;document.getElementById('g2').style.opacity=cl((t-29.2)/.6);
const q=eo((t-${S3}+.12)/.5);document.getElementById('out').style.clipPath='inset('+(1-q)*100+'% 0 0 0)';
document.querySelectorAll('.iz div').forEach((d,i)=>{const u=eo((t-${S3}-.35-i*.16)/.4);d.style.opacity=u;d.style.transform='scale('+(.8+.2*u)+')'})}</script></body></html>`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'yb-')), br = await chromium.launch();
  const K = ONIZLE ? ONIZLE.split(',').map(s => Math.round(s*fps)) : [...Array(DUR*fps).keys()]; if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  await Promise.all([0,1,2,3].map(async w => { const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.load('700 40px Outfit').then(() => document.fonts.ready));
    for (let q = w; q < K.length; q += 4) { const i = K[q], k = ONIZLE ? Math.min(i, n-1) : Math.min(i, n-1); const src = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(KARE, String(k).padStart(5, '0') + '.jpg')).toString('base64');
      await p.evaluate(async ([s, t]) => { const g = document.getElementById('bg'); g.src = s; await g.decode(); ciz(t); }, [src, i/fps]); await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(ONIZLE ? i : q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 }); } }));
  await br.close();
  if (!ONIZLE) { execFileSync('ffmpeg', ['-y','-loglevel','error','-framerate',String(fps),'-i',path.join(tmp,'%05d.jpg'),'-i',path.join(MARKA,'muzik-yilbasi.wav'),'-t',String(DUR),'-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k',CIKTI]); console.log('üretildi:', CIKTI); }
  fs.rmSync(tmp, { recursive: true, force: true });
})();
