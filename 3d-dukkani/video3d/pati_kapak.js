// node pati_kapak.js <sahne klasörü> <çıktı.jpg>
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , D, CIK] = process.argv, b = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64');
const pati = '<svg viewBox="0 0 100 92"><g fill="#F26B2A"><ellipse cx="50" cy="65" rx="27" ry="23"/><ellipse cx="14" cy="42" rx="11" ry="15" transform="rotate(-22 14 42)"/><ellipse cx="37" cy="20" rx="11.5" ry="16" transform="rotate(-7 37 20)"/><ellipse cx="64" cy="20" rx="11.5" ry="16" transform="rotate(7 64 20)"/><ellipse cx="87" cy="42" rx="11" ry="15" transform="rotate(22 87 42)"/></g></svg>';
const i = '<span class=i>ı<i>' + pati + '</i></span>';
const html = `<meta charset=utf8><style>@font-face{font-family:O;src:url(${b(path.join(__dirname, '../marka/outfit.ttf'), 'font/ttf')});font-weight:100 900}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#111;font-family:O}
.s{position:absolute;inset:0;width:1080px;height:1920px}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(16,24,58,.30) 0,transparent 24%,transparent 55%,rgba(18,28,66,.80) 67%,rgba(13,20,50,.95) 92%),radial-gradient(ellipse 80% 62% at 50% 46%,transparent 58%,rgba(14,22,54,.45) 100%)}
.t{position:absolute;left:0;right:0;top:1196px;text-align:center;color:#FFF6E6;font-weight:800;letter-spacing:-.03em;text-shadow:0 6px 30px rgba(8,12,34,.6)}
.a{font-size:178px;line-height:1}.r{font-size:154px;line-height:1;margin-top:-2px;white-space:nowrap}
.i{position:relative;display:inline-block}.i i{position:absolute;left:50%;top:.055em;width:.27em;transform:translateX(-50%) rotate(8deg);line-height:0;filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))}</style>
<img class=s src="${b(D + '/sahne.png', 'image/png')}"><div class=g></div><div class=t><div class=a>Pat${i}’n${i}n</div><div class=r>Tekerlekler${i}</div></div>${require('./seri_tabela.js')()}`;
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: CIK, type: 'jpeg', quality: 95 }); await br.close(); })();
