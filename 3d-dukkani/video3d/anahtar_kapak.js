// Anahtar Evi kapağı. Kullanım: NODE_PATH=$(npm root -g) node anahtar_kapak.js <sahne.jpg> <çıktı.jpg>
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), [,, SAHNE, CIKTI] = process.argv;
const b = f => fs.readFileSync(f).toString('base64');
(async () => { const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(`<style>@font-face{font-family:Outfit;src:url(data:font/ttf;base64,${b(path.join(__dirname, '../marka/outfit.ttf'))});font-weight:100 900}*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden}img{position:absolute;left:0;top:0;width:1080px}
  div{position:absolute;left:0;right:0;top:268px;text-align:center}h1{display:inline-block;background:#F7F5F0;border-radius:44px;padding:24px 50px 32px;box-shadow:0 16px 50px rgba(40,25,10,.25);font:800 104px/1.02 Outfit;letter-spacing:-3.8px;color:#2E2D2B}em{font-style:normal;color:#E85A17}</style>
  <img src="data:image/jpeg;base64,${b(SAHNE)}"><div><h1>Anahtarın<br><em>yine mi kayıp?</em></h1></div>`);
  await p.evaluate(() => document.fonts.load('800 40px Outfit')); await p.waitForTimeout(200); await p.screenshot({ path: CIKTI, type: 'jpeg', quality: 93 }); await br.close(); })();
