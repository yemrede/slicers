// node pitir_kapak.js <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}
.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,10,6,.35) 0,transparent 22%,transparent 55%,rgba(24,11,6,.74) 68%,rgba(20,9,5,.94) 92%),radial-gradient(ellipse 75% 60% at 50% 46%,transparent 55%,rgba(18,8,6,.55) 100%)}
.t{position:absolute;left:0;right:0;top:1216px;text-align:center;color:#FFF3DF;font-weight:800;letter-spacing:-.025em;text-shadow:0 6px 30px rgba(0,0,0,.55)}
.a{font-size:118px;line-height:1}.r{font-size:196px;line-height:1;margin-top:-6px;white-space:nowrap}
.r img{width:150px;height:150px;vertical-align:-30px;margin:0 -4px 0 -16px;filter:drop-shadow(0 0 26px rgba(255,90,70,.45))}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=t><div class=a>Pıtır’ın</div><div class=r>Y<img src="${b(D + '/yama.png', 'image/png')}">ması</div></div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
