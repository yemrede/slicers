// Karne Kupası videosunun üstüne metin, müzik ve çağrıyı bindirir (1080x1920, 24 fps)
// Kullanım: NODE_PATH=$(npm root -g) node kupa_birlestir.js <kare_klasörü> <çıktı.mp4> [önizleme_sn,sn,...]
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process'); const { chromium } = require('playwright');
const [,, KARE, CIKTI, ONIZLE] = process.argv, MARKA = path.join(__dirname, '..', 'marka'), fps = 24, n = 624, DUR = 26;
const S = [
  { a: 0, b: 4.2, k: 1, h: 'Karne hediyesi<br><em>hazır mı?</em>' },
  { a: 5.0, b: 8.6, h: 'Adını taşıyan <em>bir kupa</em>', p: 'Dünyada bir tane' },
  { a: 9.0, b: 12.8, h: 'Adını yaz,<br><em>rengini seç</em>' },
  { a: 13.3, b: 16.6, h: '<em>Katman katman</em> basılır', p: 'Sadece onun için' },
  { a: 17.0, b: 20.6, h: 'Notu ne olursa olsun<br><em>o sizin kahramanınız</em>' },
  { a: 20.75, b: 99, h: 'İhtiyacınız ne olursa olsun<br><em>3D Dükkanı burada!</em>', p: 'Size özel tasarlayalım, basalım', son: 1 },
];
const CTA = 'Sipariş için DM’den yaz';
const b64 = f => fs.readFileSync(path.join(MARKA, f)).toString('base64');
const html = `<html><head><style>@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64('outfit.ttf')});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Outfit}#bg{position:absolute;inset:0;width:1080px;height:1920px}
.s{position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center}.s>div{background:#F7F5F0;border-radius:44px;padding:30px 56px 36px;text-align:center;box-shadow:0 16px 50px rgba(40,25,10,.22)}
.s h1{font:800 78px/1.08 Outfit;letter-spacing:-2.4px;color:#2E2D2B}.s h1 em{font-style:normal;color:#E85A17}.k h1{font-size:104px;letter-spacing:-3.6px}.son{top:238px}.son>div{padding:22px 52px 26px}.son h1{font-size:62px;letter-spacing:-1.6px}.son h1 em{font-size:92px;letter-spacing:-3px}.s p{font:600 42px/1.2 Outfit;color:#6A675F;margin-top:12px}
#cta{position:absolute;left:0;right:0;top:1480px;display:flex;flex-direction:column;align-items:center;gap:26px}#cta b{font:700 56px Outfit;letter-spacing:-1px;color:#fff;background:#F26B2A;padding:28px 60px 32px;border-radius:60px;box-shadow:0 14px 40px rgba(150,60,10,.35)}
#cta span{font:700 38px Outfit;color:#2E2D2B;background:#F7F5F0;border-radius:40px;padding:12px 30px 14px}
</style></head><body><img id="bg">${S.map((s, i) => `<div class="s ${s.k ? 'k' : ''}${s.son ? 'son' : ''}" id="s${i}"><div><h1>${s.h}</h1>${s.p ? `<p>${s.p}</p>` : ''}</div></div>`).join('')}
<div id="cta"><b>${CTA}</b><span>@3dukkanimiz</span></div>
<script>const S=${JSON.stringify(S)},cl=x=>Math.max(0,Math.min(1,x)),ge=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};
window.ciz=t=>{S.forEach((s,i)=>{const e=document.getElementById('s'+i),g=s.k?1:cl((t-s.a)/.38),c=1-cl((t-s.b+.18)/.18);e.style.opacity=(s.k||t>=s.a)?Math.min(1,g*2.5)*c:0;e.style.transform='scale('+(s.k?1:.8+.2*ge(g))+')'});
const c=document.getElementById('cta'),g=cl((t-22.0)/.4);c.style.opacity=Math.min(1,g*2.5);c.style.transform='scale('+((.8+.2*ge(g))*(1+.018*Math.sin(Math.max(0,t-22.4)*5)))+')'}</script></body></html>`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ku-')), br = await chromium.launch(); const K = ONIZLE ? ONIZLE.split(',').map(s => Math.round(s*fps)) : [...Array(DUR*fps).keys()]; if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  await Promise.all([0,1,2,3].map(async w => { const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => Promise.all(['800','700','600'].map(k => document.fonts.load(k+' 40px Outfit'))));
    for (let q = w; q < K.length; q += 4) { const i = K[q], src = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(KARE, String(Math.min(i, n-1)).padStart(5, '0') + '.jpg')).toString('base64');
      await p.evaluate(async ([s, t]) => { const g = document.getElementById('bg'); g.src = s; await g.decode(); ciz(t); }, [src, i/fps]); await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(ONIZLE ? i : q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 }); } }));
  await br.close();
  if (!ONIZLE) { execFileSync('ffmpeg', ['-y','-loglevel','error','-framerate',String(fps),'-i',path.join(tmp,'%05d.jpg'),'-i',path.join(MARKA,'ses-kupa.wav'),'-map','0:v','-map','1:a','-t',String(DUR),'-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k',CIKTI]); console.log('üretildi:', CIKTI); }
  fs.rmSync(tmp, { recursive: true, force: true });
})();
