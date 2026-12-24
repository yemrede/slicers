// Film içi "beğen + takip et" kartı: üstten iner, kalp dolar ve kalpler uçuşur, düğme "Takiptesin" olur.
// require('./takip.js')(baslangic_sn, tempo, 'üst satır') -> { html, js, ses }  (js: window.takip(t) her karede çağrılır; ses: ffmpeg süzgeci)
const fs = require('fs'), path = require('path');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'marka', 'logo-seffaf.png')).toString('base64');
const KALP = 'M50 88C20 66 6 48 6 30 6 15 17 6 29 6c9 0 17 5 21 13C54 11 62 6 71 6c12 0 23 9 23 24 0 18-14 36-44 58Z';
// tempo: 'normal' 4 sn, 'kisa' 2,9 sn (ses dosyası takip_ses.py ile aynı süreleri kullanır)
const TEMPO = { normal: [4.0, .95, 2.0, 'ses-takip.wav'], kisa: [2.9, .7, 1.4, 'ses-takip-kisa.wav'] };
module.exports = (A, tempo = 'normal', ust = 'Yeni hikâyeler için', [SURE, BEGEN, TAKIP, SES] = TEMPO[tempo]) => ({
  SES,
  html: `<style>
#tk{position:absolute;left:80px;top:250px;width:920px;height:176px;border-radius:40px;background:linear-gradient(#FFFDF7,#F3EEDF);box-shadow:0 20px 60px rgba(0,0,0,.38),inset 0 -5px 0 #DDD3BC;display:flex;align-items:center;padding:0 34px 4px 28px;color:#2E2D2B;opacity:0}
#tk .av{width:120px;height:120px;border-radius:50%;background:#fff;border:5px solid #F26B2A;display:flex;align-items:center;justify-content:center;overflow:hidden;flex:none}#tk .av img{width:92px}
#tk .y{margin-left:24px;flex:1;white-space:nowrap}#tk .y b{display:block;font:800 40px/1.1 Outfit;letter-spacing:-.8px}#tk .y span{display:block;font:600 34px/1.2 Outfit;color:#6B675E;margin-top:7px}
#tk .kp{width:86px;height:86px;flex:none;margin-right:26px;overflow:visible}
#tk .dg{position:relative;width:236px;height:88px;border-radius:44px;flex:none;color:#fff;font:700 38px/88px Outfit;text-align:center;letter-spacing:-.4px}#tk .dg i{position:absolute;inset:0;font-style:normal}
.uc{position:absolute;left:0;top:0;width:60px;height:60px;opacity:0;filter:drop-shadow(0 6px 12px rgba(0,0,0,.25))}
.dk{position:absolute;width:120px;height:120px;border-radius:50%;border:7px solid #F26B2A;opacity:0}</style>
<div id="ucs"></div><div id="tk"><div class="av"><img src="${logo}"></div><div class="y"><b>@3dukkanimiz</b><span>${ust}</span></div>
<svg class="kp" viewBox="0 0 100 94"><path id="kd" d="${KALP}" fill="#E5484D"/><path id="kc" d="${KALP}" fill="none" stroke="#2E2D2B" stroke-width="7" stroke-linejoin="round"/></svg>
<div class="dg" id="dg"><i id="d1">Takip et</i><i id="d2">Takiptesin ✓</i></div></div>`,
  js: `;(()=>{const A=${A},SURE=${SURE},BE=${BEGEN},TA=${TAKIP},c=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-c(x),3),geri=x=>{x=c(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)},el=i=>document.getElementById(i);
const R=['#E5484D','#F26B2A','#FFC24A','#FF8C94'],H=[];const rs=k=>{const x=Math.sin(k*127.1+3.7)*43758.5453;return x-Math.floor(x)};
for(let k=0;k<26;k++){const kart=k<12;H.push(kart?{t:BE+.02+k*.045,x:680+(rs(k)-.5)*50,y:330,dx:(rs(k+40)-.5)*440,dy:-(90+rs(k+80)*190),s:.55+rs(k+9)*.55,d:1.15}:{t:BE+.15+(k-12)*.09,x:k%2?60+rs(k)*110:910+rs(k)*110,y:1330+rs(k+5)*120,dx:(rs(k+60)-.5)*90,dy:-(620+rs(k+30)*260),s:.75+rs(k+2)*.75,d:1.75})}
el('ucs').innerHTML=H.map((h,k)=>'<svg class="uc" viewBox="0 0 100 94"><path d="${KALP}" fill="'+R[k%4]+'"/></svg>').join('');const U=[...document.querySelectorAll('.uc')];
window.takip=t=>{const u=t-A,v=u>=0&&u<=SURE,g=geri(u/.55),z=c((u-SURE+.35)/.35),T=el('tk');T.style.opacity=v?c(u/.15)*(1-z*z):0;T.style.transform='translateY('+((g-1)*260-z*z*220)+'px)';
const b=u-BE,k=b<0?0:1;el('kd').style.opacity=k;el('kc').style.opacity=1-k;document.querySelector('#tk .kp').style.transform='scale('+(b<0?1-.18*c((b+.14)/.14):1+.42*Math.exp(-b*5)*Math.cos(b*13)+(b>.5?.07*Math.sin((b-.5)*8)*c((SURE-1-u)/.4):0))+')';
const f=u-TA,m=c(f/.12);el('dg').style.background=f<0?'#F26B2A':'#1F9E87';el('d1').style.opacity=f<0?1:0;el('d2').style.opacity=f<0?0:m;el('d2').style.fontSize='33px';el('dg').style.transform='scale('+(f<0?1-.1*c((f+.14)/.14):1+.16*Math.exp(-f*6)*Math.cos(f*14))+')';
H.forEach((h,i)=>{const q=(u-h.t)/h.d,e=U[i];if(!v||q<=0||q>=1){e.style.opacity=0;return}const p=eo(q);e.style.opacity=c(q/.12)*(1-c((q-.6)/.4));e.style.transform='translate('+(h.x+h.dx*p+14*Math.sin(q*9+i)-30)+'px,'+(h.y+h.dy*p-30)+'px) rotate('+(22*Math.sin(q*5+i))+'deg) scale('+h.s*geri(q/.25)+')'})}})();`,
  // ses-takip.wav, kartın başladığı ana yerleştirilir
  ses: `[2:a]adelay=${Math.round(A*1000)}:all=1,apad[k];[1:a][k]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.80:level=false[o]`,
});
