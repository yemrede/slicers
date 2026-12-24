"""Pıtır'ın Yaması kapak görseli: python pitir_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920) ve yama.png (başlıktaki a harfi, saydam). Sonra pitir_kapak.js yazıyı ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pitir.py'), encoding='utf8').read().split('\nfor i in ([int(k)')[0]
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
exec(kod)
durum(int(48.5*FPS)); goster(ODA, MIRA[0], ANNE[0], BS); gorunur(AY, True)
MOD['kapak'] = dict(ana=(3700,'#FFCB9C'), dolgu=(1300,'#FFDCC8'), arka=(500,"#FFBE8C"), bg=(.38,'#9A8FB8'), gok=('#3A5AA6','#1B2E66',.95)); mod('kapak')
SK.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.2; nk.energy = 260; nk.color = srgb('#FFB765')[:3]; NOK.location = (5.4,.6,6.2)
for P, loc, rz, by, bz in ((ANNE, (-1.74,1.3,2.1), .14, .13, .16), (MIRA, (1.55,.5,2.42), -.12, -.17, -.2)):
    P[0].location = loc; P[0].rotation_euler = (0,0,rz); P[1].rotation_euler = (.08,by,bz)
    for q in (-1, 1): P[2][q].rotation_euler = (-.6, -q*.1, 0)
yuz(ANNE, 'mutlu', 'gul'); yuz(MIRA, 'acik', 'gul')
koy(BS, -.12, -2.9, 3.12, .385, .06)
for o in ODA.children:                               # duvardaki süslerin yerine bez Pıtır'ın fotoğrafı
    if o.type == 'MESH':
        k = [o.matrix_world @ Vector(v) for v in o.bound_box]; m_ = sum(k, Vector())/8
        if m_.y > 4.6 and m_.z > 7 and m_.x > 1 and max(v.x for v in k)-min(v.x for v in k) < 3: o.hide_render = True
CR = bos('foto_c', ODA, (1.75,YD-.15,11.05)); FS = 2.75
birles([kutu(AH, (FS+.8,.3,.42), (0,0,s*(FS/2+.2)), bev=.1) for s in (-1, 1)] + [kutu(AH, (.42,.26,FS+.02), (s*(FS/2+.2),0,0), bev=.1) for s in (-1, 1)] + [kutu(CER, (FS+.1,.1,FS+.1), (0,.08,0), bev=0)], 'foto_cer', CR)
duzlem(resim_mat('pitir_foto', os.path.join(DOK, 'foto2.png'), .6), FS-.3, FS-.3, (0,0,0), CR); uv_ = CR.children[-1].data.uv_layers.active.data
for l in uv_: l.uv = (.5+(l.uv.x-.5)*.8, .5+(l.uv.y-.5)*.8)
CR.rotation_euler.y = .03
# havada süzülen dikişli kalpler ve düğmeler
IP = mat('ip', '#FFF1D8', 0, .4)
def dugme(m, loc, s, r): 
    o = birles([torna(m, [(0,-.12),(.9,-.12),(1.0,0),(.9,.14),(.74,.05),(0,.05)])] + [kure(KOYU, .13, (x,y,.06), (1,1,.4), seg=14) for x in (-.24,.24) for y in (-.24,.24)]); o.location = loc; o.scale = (s,)*3; o.rotation_euler = r
for n, (renk, x, y_, z, s, r) in enumerate((('#F26B2A',-4.05,-2,7.0,.042,.3),('#FFC24A',4.0,-1.2,9.0,.036,.2),('#D8433B',4.05,-2,6.6,.042,-.3),('#D8433B',-3.75,-1,10.6,.03,.25))):
    A, o, D = kalp(f'sus{n}', mat(f'sk{n}', renk, 0, .35, em=renk, guc=.15, Coat_Weight=.4), IP, False); A.location = (x,y_,z); A.scale = (s*1.15,)*3; A.rotation_euler = Euler((PI/2, r*.8, r), 'XYZ')
dugme(mat('dg1', '#2FBFA3', 0, .3, Coat_Weight=.5), (-4.2,-1.4,8.9), .33, (PI/2+.2,.3,.3)); dugme(mat('dg2', '#F2701F', 0, .3, Coat_Weight=.5), (4.05,-1,11.0), .28, (PI/2+.2,-.2,-.3))
for o, *_ in ZER: o.hide_render = o.location.y < 1.5
kamera((0,-1.5,6.3), 23.5, 0, 3, 5.6, (0,-1.5,5))
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
# başlıktaki yama
for o in sc.objects:
    if o.type in ('MESH', 'CURVE'): o.hide_render = True
A, o, D = kalp('bas_yama', mat('by1', KIR, 0, .35, em=KIR, guc=.12, Coat_Weight=.4), IP, False); A.location = (0,0,5); A.scale = (.1,)*3; A.rotation_euler = (PI/2-.08, .05, .1); nk.energy = 0; kamera((0,0,5), 2.4, 0, 0); cd.clip_start = .01
mod('sabah'); IS['ana'].energy = 2700; IS['dolgu'].energy = 900; IS['arka'].energy = 1500; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
sc.render.resolution_x = sc.render.resolution_y = 600; sc.render.filepath = os.path.join(OUT, 'yama.png'); bpy.ops.render.render(write_still=True)
