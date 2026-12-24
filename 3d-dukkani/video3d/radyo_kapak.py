"""Dedemin Radyosu kapak görseli: python radyo_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920) ve dugme.png (başlıktaki 'o' harfi, saydam). Sonra radyo_kapak.js yazıyı ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'radyo.py'), encoding='utf8').read().split('\nif FOTO:\n    durum(0)')[0]
exec(kod)
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
os.makedirs(OUT, exist_ok=True); durum(int(38*FPS))
MOD['kapak'] = dict(ana=(4200,'#FFC68A'), dolgu=(1300,'#FFD9B8'), arka=(6200,'#FFB56B'), bg=(.34,'#8F86A0'), gok=('#33508F','#182A5C',.9), lmb=2.4); mod('kapak')
# dede ile torun radyonun arkasında, başları birbirine yaslı
for P, loc, rz, by, bz, bx in ((DEDE, (-1.62,1.35,1.2), .16, .15, .2, .1), (DENIZ, (1.6,.95,2.62), -.16, -.2, -.22, .06)):
    P[0].location = loc; P[0].rotation_euler = (0,0,rz); P[1].rotation_euler = (bx,by,bz)
    for q in (-1, 1): P[2][q].rotation_euler = (-.55, -q*.1, 0)
yuz(DEDE, 'mutlu', 'gul'); yuz(DENIZ, 'acik', 'gul'); DAM.hide_render = True
KOL1.location.x -= .9; KOL2.location.x += .9
CR.location = (.95,YD-.25,11.3); CR.scale = (.72,)*3
# radyodan yükselen notalar
NM = mat('nota', '#F2701F', 0, .3, em='#F2701F', guc=.22, Coat_Weight=.5); NM2 = mat('nota2', '#FFD89A', 0, .35, em='#FFB648', guc=.5)
def nota(m, loc, s, rz, cift=False):
    g = [kure(m, .3, (0,0,0), (1.25,.6,.9), (0,-.4,0), 24), boru(m, [(.31,0,.08),(.31,0,1.55)], .07)]
    if cift: g += [kure(m, .3, (1.15,0,.18), (1.25,.6,.9), (0,-.4,0), 24), boru(m, [(1.46,0,.26),(1.46,0,1.73)], .07), boru(m, [(.31,0,1.5),(1.46,0,1.68)], .13)]
    else: g.append(boru(m, [(.31,0,1.55),(.45,0,1.25),(.75,0,1.05),(.78,0,.75)], .08))
    o = birles(g, 'nota'); o.location = loc; o.scale = (s,)*3; o.rotation_euler = (0,rz,0)
nota(NM, (-3.75,-1.9,5.5), .62, -.25); nota(NM2, (-4.15,-1.2,8.0), .55, .15, True); nota(NM, (-3.3,-.6,10.2), .5, .3)
nota(NM2, (3.25,-1.9,5.7), .6, .2); nota(NM, (3.35,-1.2,8.1), .62, -.15, True); nota(NM2, (3.0,-.6,10.4), .48, -.2)
for k, (o, *_) in enumerate(ZER): o.hide_render = o.location.y < 3.2
CAME.default_value = 1.15; YZIE.default_value = 2.4; nk.energy = 300; NOK.location = rn(.6,-3.6,4.4)
kamera((0,-1.0,5.45), 18.4, 0, 3, 5.6, (0,-1.2,4))
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
# başlıktaki düğme
for o in sc.objects:
    if o.type == 'MESH': o.hide_render = True
gorunur(DGM, True); mod('sabah'); IS['ana'].energy = 2700; IS['dolgu'].energy = 900; IS['arka'].energy = 1500; nk.energy = 0; dugme_yer(DGM, (0,0,5), (math.pi/2-.1,.5,.0), 1); kamera((0,0,5), 1.5, 0, 0); cd.clip_start = .01
BG.inputs[1].default_value = .45; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
sc.render.resolution_x = sc.render.resolution_y = 600; sc.render.filepath = os.path.join(OUT, 'dugme.png'); bpy.ops.render.render(write_still=True)
