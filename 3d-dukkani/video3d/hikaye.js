// Hikâye filmini birleştirir: kareler + alt yazı + takip kartı + kapanış + ses (1080x1920, 24 fps). Ayarlar hikaye_ayar.js içinde.
// Kullanım: NODE_PATH=$(npm root -g) node hikaye.js <film> <kare_klasörü> <çıktı.mp4 | önizleme_klasörü> [önizleme_sn,sn,...]
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process'), { chromium } = require('playwright');
const [,, AD, KARE, CIKTI, ONIZLE] = process.argv, F = require('./hikaye_ayar.js')[AD], MARKA = path.join(__dirname, '..', 'marka'), fps = 24, O = '#F26B2A', S = F.s;
const TK = require('./takip.js')(F.tk, 'kisa'), b64 = f => fs.readFileSync(f).toString('base64'), kare = k => path.join(KARE, String(k).padStart(5, '0') + '.jpg');
const html = `<html><head><style>
@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64(path.join(MARKA, 'outfit.ttf'))});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111;font-family:Inter;color:#FFF8EC}
#bg{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;left:0;right:0;bottom:0;height:980px;background:linear-gradient(0deg,rgba(18,12,10,.66),rgba(18,12,10,.5) 45%,rgba(18,12,10,0))}
.s{position:absolute;left:60px;right:60px;bottom:400px;text-align:center}.s h1{font:700 74px/1.14 Outfit;letter-spacing:-1.5px;text-shadow:0 4px 30px rgba(0,0,0,.45)}.s h1 em{font-style:normal;color:#FF9A5C}
.k{bottom:340px}.k h1{font-size:96px;line-height:1.08;letter-spacing:-2.8px}
.no{display:inline-flex;align-items:center;height:62px;padding:0 26px;border-radius:31px;background:${O};color:#fff;font:700 34px Outfit;margin-bottom:22px}

.rec{position:absolute;top:300px;left:90px;right:90px;display:flex;align-items:center;gap:20px;font:700 44px 'JetBrains Mono';color:#fff;letter-spacing:2px;opacity:0;text-shadow:0 2px 12px rgba(0,0,0,.6)}.rec i{width:34px;height:34px;border-radius:50%;background:#FF3B30}.rec b{margin-left:auto}
#out{position:absolute;inset:0;padding-top:170px;background:#2E2D2B;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:36px;color:#EAE9E3}
#out h2{font:700 100px/1.1 Outfit;letter-spacing:-2.6px;text-align:center}#out h2 b{color:${O}}
.iz{position:relative;width:430px;height:430px;border-radius:50%;overflow:hidden;background:#111;border:10px solid ${O}}.iz img{position:absolute;${F.izk}}
#out .hp{font:700 54px Outfit;color:${F.renk};letter-spacing:-.6px;text-align:center}#out .c{font:600 44px Outfit;color:#D9D6CE;text-align:center}#out .l{font:700 32px 'JetBrains Mono';color:${O};letter-spacing:2px}
</style></head><body><img id="bg"><div class="g" id="g1"></div>
${S.map((s, i) => `<div class="s ${s.k ? 'k' : ''}" id="s${i}"${s.y ? ` style="bottom:auto;top:${s.y}px"` : ''}>${s.y ? `<div style="position:absolute;left:-60px;right:-60px;top:${-s.y-60}px;height:${s.y+520}px;z-index:-1;background:linear-gradient(180deg,rgba(18,12,10,.78),rgba(18,12,10,.62) 60%,rgba(18,12,10,0))"></div>` : ''}${s.no ? `<div class="no">${s.no}</div>` : ''}<h1>${s.h}</h1></div>`).join('')}
${(F.ek || []).map((e, i) => `<div class="rec" id="r${i}"><i></i>KAYIT<b>${e.h}</b></div>`).join('')}
${TK.html}<div id="out"><div class="iz"><img src="data:image/jpeg;base64,${fs.existsSync(kare(F.iz)) ? b64(kare(F.iz)) : ''}"></div>${F.ust ? `<div class="hp">${F.ust}</div>` : ''}<h2>${F.bas}</h2><div class="c" id="alt">${F.alt}</div><div class="l">@3DUKKANIMIZ</div>${require('./seri_tabela.js')(300)}</div>
<script>const S=${JSON.stringify(S)},Z=${F.son},G=${F.gec || 0},E=${JSON.stringify(F.ek || [])},cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3);
window.ciz=t=>{S.forEach((s,i)=>{const g=s.k?1:eo((t-s.a)/.45),c=1-cl((t-s.b+.2)/.2),e=document.getElementById('s'+i);e.style.opacity=t<s.a&&!s.k?0:g*c;e.style.transform='translateY('+(1-g)*40+'px)'});
document.getElementById('g1').style.opacity=Math.max(...S.map(s=>s.y?0:(s.k?1:cl((t-s.a+.3)/.4))*(1-cl((t-s.b)/.5))));
E.forEach((e,i)=>{const r=document.getElementById('r'+i);r.style.opacity=t>=e.a&&t<e.b?1:0;r.children[0].style.opacity=(t*1.6)%1<.6?1:.15});const q=eo((t-Z+.12)/.5);document.getElementById('out').style.clipPath='inset('+(1-q)*100+'% 0 0 0)';const u=eo((t-Z-.35)/.4),d=document.querySelector('.iz');d.style.opacity=u;d.style.transform='scale('+(.8+.2*u)+')';if(G)document.getElementById('alt').style.opacity=eo((t-G)/.4)};${TK.js}</script></body></html>`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'hk-')), br = await chromium.launch();
  if (!ONIZLE) { const ek = [...Array(F.n).keys()].filter(k => !fs.existsSync(kare(k))); if (ek.length) { console.error('eksik kare:', ek.length, ek.slice(0, 5)); process.exit(1); } }
  const K = ONIZLE ? ONIZLE.split(',').map(s => Math.round(s*fps)) : [...Array(Math.round(F.dur*fps)).keys()]; if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  await Promise.all([0,1,2,3].map(async w => { const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.load('700 40px Outfit').then(() => document.fonts.ready));
    for (let q = w; q < K.length; q += 4) { const i = K[q], src = 'data:image/jpeg;base64,' + b64(kare(Math.min(i, F.n-1)));
      await p.evaluate(async ([s, t]) => { const g = document.getElementById('bg'); g.src = s; await g.decode(); ciz(t); takip(t); }, [src, i/fps]); await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(ONIZLE ? i : q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 }); } }));
  await br.close();
  if (!ONIZLE) { execFileSync('ffmpeg', ['-y','-loglevel','error','-framerate',String(fps),'-i',path.join(tmp,'%05d.jpg'),'-i',path.join(MARKA,`ses-${AD}.wav`),'-i',path.join(MARKA,TK.SES),'-filter_complex',TK.ses,'-map','0:v','-map','[o]','-t',String(F.dur),'-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k',CIKTI]); console.log('üretildi:', CIKTI); }
  fs.rmSync(tmp, { recursive: true, force: true });
})();
