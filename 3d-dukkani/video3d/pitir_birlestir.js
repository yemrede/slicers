// Pıtır'ın Yaması filminin üstüne metin, müzik ve kapanışı bindirir (1080x1920, 24 fps)
// Kullanım: NODE_PATH=$(npm root -g) node pitir_birlestir.js <kare_klasörü> <çıktı.mp4> [önizleme_sn,sn,...]
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process'); const { chromium } = require('playwright');
const [,, KARE, CIKTI, ONIZLE] = process.argv, MARKA = path.join(__dirname, '..', 'marka');
const fps = 24, n = 1200, S3 = 50, DUR = 54.5, O = '#F26B2A';
const TK = require('./takip.js')(36.5, 'kisa');   // beğen + takip et kartı (başlangıç sn)
const YAZ = { a: 27.6, b: 29.75, t: "2 cm'lik bir kalp yama yap. Kenarında dikiş izleri olsun." };   // Claude'a yazılan istek
const S = [
  { a: 0, b: 4.4, k: 1, h: 'Kızım üç gecedir<br><em>uyuyamıyordu.</em>' },
  { a: 4.95, b: 6.95, h: 'Pıtır’ı <em>otobüste</em><br>unutmuştuk.' },
  { a: 7.0, b: 9.8, h: 'Elimizde tek bir<br><em>fotoğrafı</em> kalmıştı.' },
  { a: 10.4, b: 14.2, no: '1 · Fotoğraf', h: 'Net, aydınlık<br><em>bir fotoğraf</em> seçtim.', p: 'Tek nesne · sade arka plan · yumuşak ışık' },
  { a: 14.7, b: 18.8, no: '2 · Yükle', h: 'Yapay zekâ onu<br><em>3B modele</em> çevirdi.' },
  { a: 19.4, b: 21.2, no: '3 · Kontrol et', h: 'Ama <em>sırtı boştu.</em>' },
  { a: 21.2, b: 23.8, no: '3 · Kontrol et', dur: 1, h: 'Fotoğrafta<br><em>görünmüyordu ki.</em>' },
  { a: 24.5, b: 27.2, h: 'Oradaki yamayı<br><em>ben dikmiştim.</em>' },
  { a: 27.6, b: 30.35, no: '4 · Claude’a anlat', h: 'Claude’a <em>anlattım…</em>' },
  { a: 30.35, b: 34.3, no: '4 · Claude’a anlat', dur: 1, h: '…o da <em>çizdi.</em>' },
  { a: 34.9, b: 38.9, no: '5 · Dilimle ve bas', h: 'Dilimledim, <em>bastım.</em>' },
  { a: 41.2, b: 43.5, h: 'Önce <em>sırtına</em> baktı.' },
  { a: 45.55, b: 47.6, h: '<em>“Anne, bu Pıtır!”</em><br>dedi.' },
  { a: 47.75, b: 50.0, h: 'Yapay zekâ çizdi.<br><em>Annesi hatırladı.</em>' },
];
const b64 = f => fs.readFileSync(path.join(MARKA, f)).toString('base64');
const html = `<html><head><style>
@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64('outfit.ttf')});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111;font-family:Inter;color:#FFF8EC}
#bg{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;left:0;right:0;bottom:0;height:980px;background:linear-gradient(0deg,rgba(18,12,10,.66),rgba(18,12,10,.5) 45%,rgba(18,12,10,0))}
.s{position:absolute;left:60px;right:60px;bottom:400px;text-align:center}.s h1{font:700 74px/1.14 Outfit;letter-spacing:-1.5px;text-shadow:0 4px 30px rgba(0,0,0,.45)}.s h1 em{font-style:normal;color:#FF9A5C}
.k{bottom:340px}.k h1{font-size:88px;line-height:1.08;letter-spacing:-2.6px}.s p{font-size:42px;line-height:1.35;margin-top:24px;color:#FFEBD2;text-shadow:0 2px 16px rgba(0,0,0,.6)}
.d{color:#2E2D2B}.d h1{text-shadow:none}.d h1 em{color:#E4571A}
.kart{top:1390px;right:auto;background:#FFF8EC;border-radius:36px;padding:30px 44px 36px;box-shadow:0 14px 50px rgba(0,0,0,.25)}
.no{display:inline-flex;align-items:center;height:62px;padding:0 26px;border-radius:31px;background:${O};color:#fff;font:700 34px Outfit;margin-bottom:22px}
#out{position:absolute;inset:0;box-sizing:border-box;padding-top:170px;background:#2E2D2B;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;color:#EAE9E3}
#out h2{font:700 88px/1.1 Outfit;letter-spacing:-2px;text-align:center}#out h2 b{color:${O}}
.iz div{position:relative;width:460px;height:460px;border-radius:50%;overflow:hidden;background:#111;border:10px solid ${O}}.iz img{position:absolute;width:560px;left:-60px;top:-150px}
#out .c{font:600 42px Outfit;color:#D9D6CE}#out .l{display:flex;align-items:center;gap:26px;font:700 32px 'JetBrains Mono';color:${O};letter-spacing:2px}#out .l img{height:120px}
.ist{position:absolute;left:70px;right:70px;top:700px;background:#FFFFFF;color:#2E2D2B;border-radius:34px;padding:30px 40px 36px;box-shadow:0 18px 60px rgba(0,0,0,.4)}.ist b{display:block;font:700 30px Outfit;color:#8A867C;margin-bottom:12px}.ist span{font:600 46px/1.28 Outfit;letter-spacing:-.5px}.ist i{display:inline-block;width:4px;height:44px;background:${O};vertical-align:-7px;margin-left:4px}
</style></head><body><img id="bg"><div class="g" id="g1"></div>
${S.map((s, i) => `<div class="s ${s.k ? 'k' : ''} ${s.s ? 'd' : ''} ${s.kart ? 'kart' : ''}" id="s${i}">${s.no ? `<div class="no">${s.no}</div>` : ''}<h1>${s.h}</h1>${s.p ? `<p>${s.p}</p>` : ''}</div>`).join('')}
<div class="ist" id="ist"><b>Claude’a yaz</b><span id="yz"></span><i id="im"></i></div>${TK.html}<div id="out"><div class="iz"><div><img src="data:image/jpeg;base64,${(f => fs.existsSync(f) ? fs.readFileSync(f).toString('base64') : '')(path.join(KARE, '01176.jpg'))}"></div></div><h2>Sen hangi<br><b>fotoğrafı</b> elinde<br>tutmak isterdin?</h2><div class="c">Yorumlara yaz</div><div class="l">@3DUKKANIMIZ</div>${require('./seri_tabela.js')(300)}</div>
<script>const S=${JSON.stringify(S)},Y=${JSON.stringify(YAZ)},cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3);
window.ciz=t=>{{const g=eo((t-Y.a)/.35)*(1-cl((t-Y.b)/.3)),e=document.getElementById('ist');e.style.opacity=g;e.style.transform='translateY('+(eo((t-Y.a)/.35)-1)*40+'px)';const k=Math.floor(cl((t-27.75)/1.5)*Y.t.length);e.querySelector('#yz').innerHTML=Y.t.slice(0,k)+'<span style="opacity:0">'+Y.t.slice(k)+'</span>';document.getElementById('im').style.display=k<Y.t.length?'none':(t*2%1<.5?'inline-block':'none')}S.forEach((s,i)=>{const g=s.k?1:s.dur?(t<s.a?0:1):eo((t-s.a)/.45),c=S[i+1]&&S[i+1].dur?(t<s.b?1:0):1-cl((t-s.b+.2)/.2),e=document.getElementById('s'+i);e.style.opacity=t<s.a&&!s.k?0:g*c;e.style.transform='translateY('+(1-g)*40+'px)'});
document.getElementById('g1').style.opacity=Math.max(...S.map(s=>(s.k?1:cl((t-s.a+.3)/.4))*(1-cl((t-s.b)/.5))));
const q=eo((t-${S3}+.12)/.5);document.getElementById('out').style.clipPath='inset('+(1-q)*100+'% 0 0 0)';
document.querySelectorAll('.iz div').forEach((d,i)=>{const u=eo((t-${S3}-.35-i*.16)/.4);d.style.opacity=u;d.style.transform='scale('+(.8+.2*u)+')'})};${TK.js}</script></body></html>`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pt-')), br = await chromium.launch();
  const K = ONIZLE ? ONIZLE.split(',').map(s => Math.round(s*fps)) : [...Array(DUR*fps).keys()]; if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  await Promise.all([0,1,2,3].map(async w => { const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.load('700 40px Outfit').then(() => document.fonts.ready));
    for (let q = w; q < K.length; q += 4) { const i = K[q], k = ONIZLE ? Math.min(i, n-1) : Math.min(i, n-1); const src = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(KARE, String(k).padStart(5, '0') + '.jpg')).toString('base64');
      await p.evaluate(async ([s, t]) => { const g = document.getElementById('bg'); g.src = s; await g.decode(); ciz(t); takip(t); }, [src, i/fps]); await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(ONIZLE ? i : q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 }); } }));
  await br.close();
  if (!ONIZLE) { execFileSync('ffmpeg', ['-y','-loglevel','error','-framerate',String(fps),'-i',path.join(tmp,'%05d.jpg'),'-i',path.join(MARKA,'ses-pitir.wav'),'-i',path.join(MARKA,TK.SES),'-filter_complex',TK.ses,'-map','0:v','-map','[o]','-t',String(DUR),'-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k',CIKTI]); console.log('üretildi:', CIKTI); }
  fs.rmSync(tmp, { recursive: true, force: true });
})();
