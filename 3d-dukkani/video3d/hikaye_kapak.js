// node hikaye_kapak.js <film> <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), [, , AD, D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const F = { ay: ['10,18,48', [['Aya', 230], ['Merdiven', 206]]], isim: ['12,20,54', [['Duvardaki', 186], ['İsim', 230]]], kurabiye: ['58,26,12', [['Babaannemin', 156], ['Kurabiyesi', 186]]], suclu: ['34,18,14', [['Suçlu', 236], ['Kim?', 236]]] }[AD], r = F[0];
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(${r},.42) 0,transparent 25%,transparent 52%,rgba(${r},.82) 65%,rgba(${r},.96) 90%)}
.t{position:absolute;left:0;right:0;top:1190px;height:400px;display:flex;flex-direction:column;justify-content:center;text-align:center;color:#FFF6E6;font-weight:800;letter-spacing:-.035em;line-height:.98;text-shadow:0 6px 30px rgba(${r},.7)}.t div:last-child{color:#FF8A47}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=t>${F[1].map(([x, s]) => `<div style="font-size:${s}px">${x}</div>`).join('')}</div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
