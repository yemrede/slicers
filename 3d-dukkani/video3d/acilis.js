// Hikâye filmlerinin başına ~3 sn'lik vurucu açılış koyar, gereksiz yerleri keser, kapanışı kısaltır.
// Kullanım: NODE_PATH=$(npm root -g) node acilis.js <pati|pitir|ada> <kare_klasörü> <film.mp4> <çıktı.mp4 | önizleme_klasörü> [önizle]
// Pati, Pıtır ve Ada'nın açılışsız asılları 2726f13 kaydında (videolar/2026-12-26-pati, 2026-12-27-pitir, 2026-12-25-ada). Açılışlı dosyaya yeniden uygulama.
// cek: [ilk kare, süre sn, hız]; ses: anlatim-acilis.mp3 aralığı; muzik: filmin anlatımsız yerleri; at: filmden çıkarılan aralık; bit: filmin yeni sonu
const F = {
  pati: { cek: [[848, 1.875, 1], [1046, 1.5, 1]], yaz: [[0, 1.875, ['Bu köpek', '*yürüyemiyordu.']], [1.875, 9, ['Şimdi', '*ona bakın!']]], ses: [.08, 3.2], muzik: [[35.7, 39.4]], at: [16.12, 18.92], bit: 51.6 },
  pitir: { cek: [[122, 1.292, 1], [396, 1.042, 1.8], [986, 1.333, 1]], yaz: [[0, 1.292, ['Kaybolan', '*oyuncağı']], [1.292, 2.333, ['tek bir', '*fotoğraftan']], [2.333, 9, ['*geri getirdim.']]], ses: [4.42, 7.76], muzik: [[39.0, 41.1], [43.3, 45.4]], bit: 54 },
  ada: { cek: [[506, 1.167, 1], [70, 1.333, 1], [893, 1.25, 1]], yaz: [[0, 1.167, ['Bu küçük', '*robot']], [1.167, 2.5, ['hiç konuşmayan', 'bir çocuğu']], [2.5, 9, ['*konuşturdu.']]], ses: [8.72, 12.08], muzik: [[23.4, 27.2]], bit: 45.2 },
};
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process'), { chromium } = require('playwright');
const [,, AD, KARE, FILM, CIKTI, ONIZLE] = process.argv, f = F[AD], M = path.join(__dirname, '..', 'marka'), fps = 24;
const K = []; f.cek.forEach(([a, s, h], c) => { for (let i = 0; i < Math.round(s*fps); i++) K.push([Math.round(a + i*h), i, c]); }); const n = K.length, D = n/fps;
const html = `<html><head><style>@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${fs.readFileSync(path.join(M, 'outfit.ttf')).toString('base64')});font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111}#bg{position:absolute;inset:0;width:1080px;height:1920px}
.s{position:absolute;left:0;right:0;top:1345px;display:flex;flex-direction:column;align-items:center}.s span{font:800 124px/1 Outfit;letter-spacing:-5px;padding:14px 38px 26px;border-radius:30px;background:#FFF8EC;color:#2E2D2B;box-shadow:0 14px 44px rgba(0,0,0,.3)}.s span+span{margin-top:-6px}.s .v{background:#F26B2A;color:#fff}
#fl{position:absolute;inset:0;background:#FFF8EC;opacity:0}</style></head><body><img id="bg">${f.yaz.map(([, , l], i) => `<div class="s" id="s${i}">${l.map(x => x[0] === '*' ? `<span class="v">${x.slice(1)}</span>` : `<span>${x}</span>`).join('')}</div>`).join('')}<div id="fl"></div>
<script>const Y=${JSON.stringify(f.yaz)},cl=x=>Math.max(0,Math.min(1,x)),ge=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};window.ciz=(t,z)=>{Y.forEach((y,i)=>{const e=document.getElementById('s'+i);e.style.display=t>=y[0]-.001&&t<y[1]-.001?'flex':'none';e.style.transform='scale('+(i?.8+.2*ge((t-y[0])/.22):1)+')'});document.getElementById('bg').style.transform='scale('+(1.02+.035*z)+')';document.getElementById('fl').style.opacity=cl((t-${D}+.17)/.13)}</script></body></html>`;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-')), br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.load('800 40px Outfit'));
  if (ONIZLE) fs.mkdirSync(CIKTI, { recursive: true });
  for (let q = 0; q < n; q++) { if (ONIZLE && q % 12) continue; const [k, i] = K[q]; await p.evaluate(async ([s, t, z]) => { const g = document.getElementById('bg'); g.src = s; await g.decode(); ciz(t, z); }, ['data:image/jpeg;base64,' + fs.readFileSync(path.join(KARE, String(k).padStart(5, '0') + '.jpg')).toString('base64'), q/fps, i/fps]);
    await p.screenshot({ path: path.join(ONIZLE ? CIKTI : tmp, String(q).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 95 }); }
  await br.close(); if (ONIZLE) return;
  // ses: anlatım (filmle aynı seviye) + filmin kendi müziği + sonda geçiş rüzgârı
  const mz = f.muzik.map(([a, b], i) => `[0:a]atrim=${a}:${b},asetpts=N/SR/TB[m${i}]`).join(';') + ';' + (f.muzik.length > 1 ? '[m0][m1]acrossfade=d=0.25[mm]' : '[m0]anull[mm]');
  const parca = f.at ? [[0, f.at[0]], [f.at[1], f.bit]] : [[0, f.bit]], L = parca.length;
  const V = parca.map(([a, b], i) => `[0:v]trim=${a}:${b},setpts=PTS-STARTPTS[v${i}]`).join(';'), A = parca.map(([a, b], i) => `[0:a]atrim=${a}:${b + (i < L-1 ? .2 : 0)},asetpts=N/SR/TB[a${i}]`).join(';'), son = parca.reduce((s, [a, b]) => s + b - a, 0);
  execFileSync('ffmpeg', ['-y','-v','error','-i',FILM,'-framerate',String(fps),'-i',path.join(tmp, '%05d.jpg'),'-i',path.join(M, 'anlatim-acilis.mp3'),'-filter_complex',
    `${mz};[mm]apad,atrim=0:${D},afade=t=in:d=0.05,afade=t=out:st=${D-.25}:d=0.25,volume=-7dB[mu];[2:a]atrim=${f.ses[0]}:${f.ses[1]},asetpts=N/SR/TB,aresample=48000,highpass=f=80,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:${D}[an];anoisesrc=d=0.5:c=pink:a=0.5:r=48000,highpass=f=500,lowpass=f=5000,afade=t=in:d=0.32,afade=t=out:st=0.34:d=0.16,adelay=${Math.round((D-.42)*1000)}:all=1,aformat=channel_layouts=stereo,apad,atrim=0:${D}[wh];[mu][an][wh]amix=inputs=3:normalize=0,alimiter=limit=0.84:level=false[ta];` +
    `[1:v]scale=out_color_matrix=bt601:out_range=tv,format=yuv420p,setsar=1[tv];${V};${A};${L > 1 ? '[a0][a1]acrossfade=d=0.2:c1=tri:c2=tri[fa]' : '[a0]anull[fa]'};[fa]atrim=0:${son},afade=t=out:st=${son-.8}:d=0.8,aresample=48000,aformat=channel_layouts=stereo[ff];${parca.map((_, i) => `[v${i}]`).join('')}concat=n=${L}:v=1:a=0,format=yuv420p,setsar=1[fv];[tv][ta][fv][ff]concat=n=2:v=1:a=1[v][a]`,
    '-map','[v]','-map','[a]','-r',String(fps),'-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k',CIKTI]);
  fs.rmSync(tmp, { recursive: true, force: true }); console.log('üretildi:', CIKTI, 'açılış', D.toFixed(2), 'toplam', (D+son).toFixed(2));
})();
