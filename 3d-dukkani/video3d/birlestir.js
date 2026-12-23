// 3B karelerin üstüne Türkçe metin + işaretleri bindirip Reels videosunu üretir (1080x1920, 24 fps)
// Kullanım: NODE_PATH=$(npm root -g) node birlestir.js <kare_klasörü> <çıktı.mp4> [önizleme_sn,sn,...]
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const [,, KARE, CIKTI, ONIZLE] = process.argv;
const MARKA = path.join(__dirname, '..', 'marka');
// iz.json: her kare için 3B noktaların ekrandaki yeri
const { fps, n, iz } = JSON.parse(fs.readFileSync(path.join(KARE, 'iz.json'), 'utf8'));
const S3 = n / fps, SON = 3, DUR = S3 + SON;
const O = '#F26B2A', BG = '#EAE9E3', K = '#2E2D2B';

const SAHNE = [
  { a: 0, b: 3.35, kapak: 1, baslik: 'Nozulun <em>içinde</em><br>ne oluyor?', alt: 'Katı bir ipten 3 boyutlu nesneye: 5 adım.' },
  { a: 3.75, b: 7.4, no: 1, baslik: 'Dişliler <em>iter</em>', alt: '1,75 mm’lik filament iki dişlinin arasında sıkışıp aşağı sürülür.', et: [['filament', 'Filament · 1,75 mm', 1], ['disli', 'Ekstruder dişlisi', 1, 150]] },
  { a: 7.8, b: 11.4, no: 2, baslik: 'Burada <em>katı</em> kalmalı', alt: 'Kanatlar ve fan ısıyı atar. Isı yukarı kaçarsa filament erken yumuşar ve <b>tıkanır</b>.', et: [['kanat', 'Soğutucu kanatlar', 1, 60]] },
  { a: 11.8, b: 15.4, no: 3, baslik: 'Saniyeler içinde <em>erir</em>', alt: 'Isıtıcı blok PLA’yı <b>200–220°C</b>’ye çıkarır. Katı ip, akışkan plastiğe döner.', et: [['isitici', 'Isıtıcı', 1, -90], ['erimis', 'Erimiş plastik', -1, 60]] },
  { a: 15.8, b: 19.2, no: 4, baslik: '1,75’ten <em>0,4 mm</em>’ye', alt: 'Delik çok daralır: 1 mm filament, nozuldan <b>yaklaşık 19 mm</b> ip olarak çıkar.', et: [['delik', 'Nozul deliği · 0,4 mm', 1, 100]] },
  { a: 19.6, b: 23.2, no: 5, baslik: 'Katmanlar <em>kaynaşır</em>', alt: 'Sıcak çizgi alttaki katmanın yüzeyini yumuşatır ve ona yapışır. Parçayı <b>sağlam</b> yapan budur.', et: [['yeni', 'Yeni katman: sıcak', -1, -150], ['eski', 'Alt katman: soğumuş', -1, 190]] },
  { a: 23.5, b: S3 - .1, baslik: 'Yüzlerce katman,<br><em>tek parça</em>', alt: 'Bu 5 adım her çizgide yeniden yaşanır.' },
];

const b64 = f => fs.readFileSync(path.join(MARKA, f)).toString('base64');
const html = `<html><head><style>
@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b64('outfit.ttf')});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111;font-family:Inter;color:${BG}}
#bg{position:absolute;inset:0;width:1080px;height:1920px}
.golge{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(14,12,11,.94),rgba(14,12,11,.86) 55%,rgba(14,12,11,0))}
.bar{position:absolute;left:76px;right:76px;top:190px;display:flex;gap:12px}.bar i{flex:1;height:8px;border-radius:4px;background:rgba(234,233,227,.22);overflow:hidden}.bar i b{display:block;height:100%;background:${O};border-radius:4px}
.s{position:absolute;left:76px;right:76px;top:232px}
.ust{display:flex;align-items:center;gap:28px}.no{flex:none;width:104px;height:104px;border-radius:28px;background:${O};color:#fff;font:700 68px Outfit;display:flex;align-items:center;justify-content:center}
h1{font:700 82px/1.04 Outfit;letter-spacing:-1.5px}h1 em{font-style:normal;color:#FF8A4C}.k h1{font-size:124px;letter-spacing:-3px}
.s p{font-size:38px;line-height:1.36;margin-top:24px;color:#D9D6CE}.s p b{color:#fff}.k p{font-size:42px}
svg{position:absolute;inset:0}
.et{position:absolute;font:600 32px Outfit;background:rgba(24,22,21,.88);border:2px solid ${O};color:#fff;border-radius:16px;padding:12px 20px;white-space:nowrap}
.out{position:absolute;inset:0;background:${K};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px}
.out img{width:560px}.out .c{font:700 64px/1.15 Outfit;text-align:center}.out .c b{color:${O}}.out .h{font:700 34px 'JetBrains Mono';color:${O};letter-spacing:3px}
</style></head><body><img id="bg"><div class="golge"></div><div class="bar">${'<i><b></b></i>'.repeat(5)}</div>
${SAHNE.map((s, i) => `<div class="s ${s.kapak ? 'k' : ''}" id="s${i}"><div class="ust">${s.no ? `<div class="no">${s.no}</div>` : ''}<h1>${s.baslik}</h1></div><p>${s.alt}</p></div>`).join('')}
<svg id="sv" viewBox="0 0 1080 1920"></svg>${SAHNE.map((s, i) => (s.et || []).map((e, j) => `<div class="et" id="e${i}_${j}">${e[1]}</div>`).join('')).join('')}
<div class="out" id="out"><img src="data:image/png;base64,${b64('logo-acik.png')}"><div class="c">Kaydet, baskı arızası<br>ararken <b>lazım olacak.</b></div><div class="h">@3DUKKANI · TAKİP ET</div></div>
<script>
const SAHNE=${JSON.stringify(SAHNE)},DUR3=${S3};
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3);
window.ciz=(t,P)=>{let svg='';
 SAHNE.forEach((s,i)=>{const g=s.kapak?1:eo((t-s.a)/.45),c=1-cl((t-s.b)/.25),v=t<s.a&&!s.kapak?0:g*c,el=document.getElementById('s'+i);
  el.style.opacity=v;el.style.transform='translateY('+(1-g)*44+'px)';
  (s.et||[]).forEach((e,j)=>{const d=document.getElementById('e'+i+'_'+j),u=eo((t-s.a-1-j*.35)/.4)*c;d.style.opacity=u;if(u<=0)return;
   const x=P[e[0]][0]*1080,y=(1-P[e[0]][1])*1920,w=d.offsetWidth,h=d.offsetHeight,dy=e[3]||0;
   let bx=e[2]>0?Math.min(x+90,960-w):Math.max(x-90-w,60),by=y+dy-h/2; d.style.left=bx+'px';d.style.top=by+'px';
   const ex=(bx+w/2>x)?Math.max(bx,Math.min(x,bx+w)):Math.min(bx+w,Math.max(x,bx)),ey=Math.max(by,Math.min(y,by+h));
   svg+='<g opacity="'+u+'"><path d="M'+x+' '+y+' L'+ex+' '+ey+'" stroke="#fff" stroke-width="4"/><circle cx="'+x+'" cy="'+y+'" r="11" fill="${O}" stroke="#fff" stroke-width="4"/></g>';});
 });
 document.getElementById('sv').innerHTML=svg;
 document.querySelectorAll('.bar i b').forEach((b,k)=>{const s=SAHNE[k+1];b.style.width=cl((t-s.a)/(s.b-s.a))*100+'%'});
 const o=cl((t-DUR3)/.55),q=o<.5?4*o*o*o:1-Math.pow(-2*o+2,3)/2;document.getElementById('out').style.clipPath='inset('+(1-q)*100+'% 0 0 0)';
};</script></body></html>`;

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'uc3d-'));
  const tarayici = await chromium.launch();
  const kareler = ONIZLE ? ONIZLE.split(',').map(s => Math.round(s * fps)) : [...Array(Math.round(DUR * fps)).keys()];
  const isci = async (w, W) => {
    const p = await tarayici.newPage({ viewport: { width: 1080, height: 1920 } });
    await p.setContent(html); await p.evaluate(() => document.fonts.load('700 40px Outfit').then(() => document.fonts.ready));
    for (let q = w; q < kareler.length; q += W) {
      const i = kareler[q], k = Math.min(i, n - 1);
      const src = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(KARE, String(k).padStart(5, '0') + '.jpg')).toString('base64');
      await p.evaluate(async ([src, t, P]) => { const g = document.getElementById('bg'); g.src = src; await g.decode(); ciz(t, P); }, [src, i / fps, iz[k]]);
      await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(ONIZLE ? i : q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 });
    }
  };
  if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  await Promise.all([0, 1, 2, 3].map(w => isci(w, 4)));
  await tarayici.close();
  if (!ONIZLE) {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(tmp, '%05d.jpg'), '-i', path.join(MARKA, 'muzik.wav'), '-t', String(DUR),
      '-af', `volume=0.8,afade=t=in:d=0.4,afade=t=out:st=${DUR - 1.6}:d=1.6`, '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '160k', CIKTI]);
    console.log('üretildi:', CIKTI, DUR + ' sn');
  }
  fs.rmSync(tmp, { recursive: true, force: true });
})();
