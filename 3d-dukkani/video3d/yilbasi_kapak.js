// node yilbasi_kapak.js <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}
.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,10,6,.35) 0,transparent 22%,transparent 55%,rgba(24,11,6,.74) 68%,rgba(20,9,5,.94) 92%),radial-gradient(ellipse 75% 60% at 50% 46%,transparent 55%,rgba(18,8,6,.5) 100%)}
.t{position:absolute;left:0;right:0;top:1206px;text-align:center;color:#FFF3DF;font-weight:800;letter-spacing:-.025em;text-shadow:0 6px 30px rgba(0,0,0,.55)}
.a{font-size:86px;line-height:1}.r{font-size:162px;line-height:1;margin:-10px 0 -8px;white-space:nowrap}
.i{position:relative;margin-left:9px}.i img{position:absolute;left:50%;top:25px;width:64px;height:64px;transform:translateX(-50%);filter:drop-shadow(0 0 16px rgba(47,191,163,.7))}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=t><div class=a>Her Şey Bir</div><div class=r>Ç<span class=i>ı<img src="${b(D + '/goz.png', 'image/png')}"></span>zimle</div><div class=a>Başladı</div></div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
