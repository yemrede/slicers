// Pıtır'ın kalp yaması — 3D Dükkanı (@3dukkani)
// "2 cm'lik bir kalp yama yap. Kenarında dikiş izleri olsun."
// Ölçüler milimetredir; aşağıdaki sayıları değiştirip F6 ile oluştur, F7 ile STL kaydet.
genislik    = 20;    // kalbin eni
kalinlik    = 2;     // yamanın kalınlığı
dikis_sayisi = 22;   // çevredeki dikiş adedi
dikis_boy   = 1.7;   // bir dikişin uzunluğu
dikis_en    = 0.9;   // 0.4 nozulla iki çizgi
dikis_yuk   = 0.6;   // yüzeyden yükseklik (0.2 mm katmanla 3 katman)
kenar       = 1.9;   // dikişin kenardan uzaklığı

$fn = 24;
o = genislik/32;
function kalp(t) = [16*pow(sin(t),3), 13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)] * o;
n = 180;
nokta = [for (i=[0:n-1]) kalp(i*360/n)];
// dikişler: kalbin içe çekilmiş kopyası üzerinde eşit aralıklı
ic = (genislik-2*kenar)/genislik;
mrk = [0, -1.2*o];
yol = [for (p=nokta) mrk+(p-mrk)*ic];
bir = [for (i=0, s=0; i<=n; s=s+norm(yol[(i+1)%n]-yol[i%n]), i=i+1) s];
function yer(d) = let(k=[for (i=[0:n-1]) if (bir[i]<=d && d<bir[i+1]) i][0], u=(d-bir[k])/(bir[k+1]-bir[k])) yol[k]*(1-u)+yol[(k+1)%n]*u;

module govde() hull_yuvarla() polygon(nokta);
module hull_yuvarla() { linear_extrude(kalinlik-0.4) children(); translate([0,0,kalinlik-0.4]) linear_extrude(0.2) offset(-0.2) children(); translate([0,0,kalinlik-0.2]) linear_extrude(0.2) offset(-0.45) children(); }
module dikis(d) { a=yer(d-dikis_boy/2); b=yer(d+dikis_boy/2);
  translate([0,0,kalinlik-0.3]) hull() { translate(a) cylinder(d=dikis_en, h=dikis_yuk+0.3); translate(b) cylinder(d=dikis_en, h=dikis_yuk+0.3); } }
union() { govde(); if (dikis_sayisi > 0) for (i=[0:dikis_sayisi-1]) dikis((i+0.5)*bir[n]/dikis_sayisi); }
