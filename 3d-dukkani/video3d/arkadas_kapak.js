// node arkadas_kapak.js <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}
.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,10,6,.35) 0,transparent 22%,transparent 62%,rgba(24,11,6,.72) 74%,rgba(20,9,5,.93) 100%),radial-gradient(ellipse 75% 60% at 50% 46%,transparent 55%,rgba(18,8,6,.5) 100%)}
.t{position:absolute;left:0;right:0;top:1328px;text-align:center;color:#FFF3DF;font-weight:800;letter-spacing:-.025em;text-shadow:0 6px 30px rgba(0,0,0,.55)}
.a{font-size:118px;line-height:1}.r{font-size:205px;line-height:1;margin-top:4px;white-space:nowrap}
.i{position:relative}.i img{position:absolute;left:50%;top:-9px;width:62px;height:62px;transform:translateX(-50%);filter:drop-shadow(0 0 16px rgba(255,120,40,.7))}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=t><div class=a>Ada’nın Yen<span class=i>ı<img src="${b(D + '/kalp.png', 'image/png')}"></span></div><div class=r>Arkadaşı</div></div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
