// "3Dükkanı Hikayeleri" serisinin asılı dükkân tabelası: kapakların üst ortasına konur (logo çizimi + logo harfleri).
const fs = require('fs'), path = require('path');
const L = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../marka/logo-seffaf.png')).toString('base64');
const kirp = (x, y, w, h, o) => `<div style="width:${w * o}px;height:${h * o}px;background:url(${L}) ${-x * o}px ${-y * o}px/${910 * o}px auto no-repeat"></div>`;
module.exports = (ust = 316) => `<style>
.tb{position:absolute;left:50%;top:${ust}px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;padding:11px 30px 12px 26px;border-radius:24px;background:linear-gradient(180deg,#FFFCF5,#F1EADB);box-shadow:0 14px 34px rgba(0,0,0,.45),inset 0 -5px 0 rgba(150,110,70,.28),inset 0 2px 0 #fff}
.tb .ip{position:absolute;bottom:100%;width:5px;height:${ust + 10}px;margin-bottom:-6px;background:linear-gradient(90deg,#B98A52,#E7C48F 45%,#8E6436);box-shadow:3px 4px 6px rgba(0,0,0,.3)}
.tb .dl{position:absolute;top:7px;width:13px;height:13px;border-radius:50%;background:#7A5330;box-shadow:inset 0 2px 3px rgba(0,0,0,.6)}
.tb .h{font:800 41px/1 O,Outfit;color:#2E2D2B;letter-spacing:.083em;margin-top:7px;white-space:nowrap}</style>
<div class=tb><i class=ip style="left:22px"></i><i class=ip style="right:22px"></i><i class=dl style="left:18px"></i><i class=dl style="right:18px"></i>
${kirp(223, 4, 458, 522, .232)}<div>${kirp(151, 532, 754, 199, .372)}<div class=h>HİKAYELERİ</div></div></div>`;
