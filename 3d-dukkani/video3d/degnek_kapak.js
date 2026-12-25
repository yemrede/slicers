// node degnek_kapak.js <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}
.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,40,.35) 0,transparent 24%,transparent 46%,rgba(8,12,38,.80) 60%,rgba(6,9,28,.96) 92%)}
.t{position:absolute;left:0;right:0;top:1316px;text-align:center;color:#FFF6E6;font-weight:800;letter-spacing:-.03em;text-shadow:0 6px 30px rgba(4,8,24,.7)}
.a{font-size:72px;line-height:1.05}.r{font-size:128px;line-height:1;margin-top:-6px;color:#9BFFB9;text-shadow:0 0 60px rgba(70,255,135,.55),0 0 18px rgba(70,255,135,.45)}
@font-face{font-family:A;src:url(${b(path.join(__dirname, '../marka/almendra-700.woff2'), 'font/woff2')})}
.hp{position:absolute;left:0;right:0;top:1040px;text-align:center;line-height:1;filter:drop-shadow(0 5px 3px rgba(20,8,0,.75)) drop-shadow(0 0 34px rgba(255,190,90,.35))}
.hp b{display:block;font:700 176px/1.12 A;letter-spacing:-.01em;white-space:nowrap;background:linear-gradient(178deg,#FFF6DC 12%,#F0C67C 40%,#B87A3A 62%,#F6D79B 78%,#A9682E 98%);-webkit-background-clip:text;color:transparent}
.hp i{display:block;font:800 66px/1 O;color:#FFF6E6;letter-spacing:-.02em;margin-top:-4px}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=hp><b>Harry Potter</b><i>başladı!</i></div><div class=t><div class=a>Işığı Saklayan</div><div class=r>Değnek</div></div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
