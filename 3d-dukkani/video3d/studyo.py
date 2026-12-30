"""3B bilgi videolarının stüdyosu: sonsuz fon, terazi, tabla, nozul, etiket noktaları (anc.json). Birim 10 mm."""
from gkod import *
from bpy_extras.object_utils import world_to_camera_view
for o in list(sc.objects):
    if o.type not in ('LIGHT', 'CAMERA'): o.hide_render = True
G = os.path.join(DOK, 'g'); FON = mat('fon', '#E4DFD4', 0, .95); INK = mat('ink', '#2E2D2B', 0, .5); BYZ = mat('byz', '#F4F1EA', 0, .35); MTL = mat('mtl', '#B9BBBE', .9, .32); PRN = mat('prn', '#C9923A', .85, .3); TBL = mat('tbl', '#6B6862', 0, .75)
def fon():                                                    # duvarla birleşen kavisli zemin
    p = [(-40,-.23),(14,-.23)]+[(14+8*math.sin(a), 7.77-8*math.cos(a)) for a in [math.pi/2*i/16 for i in range(1, 17)]]+[(22,60)]; v = [(x,y,z) for y, z in p for x in (-70,70)]; f = [(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(p)-1)]
    me = bpy.data.meshes.new('fon'); me.from_pydata(v, [], f); me.materials.append(FON); me.shade_smooth(); o = bpy.data.objects.new('fon', me); sc.collection.objects.link(o); return o
fon()
def isik(ana=2300, dolgu=1050, arka=1500, bg=.62):
    for k, e, c in (('ana',ana,'#FFF1DE'),('dolgu',dolgu,'#E8EEFF'),('arka',arka,'#FFF4E4')): IS[k].energy = e; IS[k].color = srgb(c)[:3]
    BG.inputs[0].default_value = srgb('#FFF6EA'); BG.inputs[1].default_value = bg
isik()
class Terazi:
    def __init__(s, ad, loc=(0,0,0), w=7.4):
        s.o = bos(ad, None, loc); birles([kutu(BYZ, (w,6.4,1.0), (0,0,.55), bev=.22), koni(MTL, w*.42, w*.42, .16, (0,.35,1.16), v=96), koni(INK, w*.30, w*.33, .2, (0,.35,1.04), v=64), kutu(mat(ad+'e', '#1F2320', 0, .2), (3.3,.12,.72), (0,-3.2,.56), bev=.05)], ad+'_g', s.o)
        cu = bpy.data.curves.new('lcd', 'FONT'); cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True); cu.size = .56; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(mat(ad+'y', '#111111', 0, .6, em='#DFF7E6', guc=1.6)); s.y = bpy.data.objects.new(ad+'lcd', cu); sc.collection.objects.link(s.y); s.y.parent = s.o; s.y.location = (0,-3.275,.55); s.y.rotation_euler = (PI/2,0,0)
    def yaz(s, v): s.y.data.body = f'{v:.1f}'.replace('.', ',')+' g'
UST = 1.24
def tabla(w=9.6, d=8.4): return birles([kutu(TBL, (w,d,.22), (0,0,-.11), bev=.06), kutu(mat('tk', '#F26B2A', 0, .5), (w,.06,.07), (0,-d/2-.01,-.11), bev=.02)], 'tabla')
def nozul_yap(): return birles([koni(PRN, .10, .46, .55, (0,0,.30), v=32), koni(PRN, .035, .10, .05, (0,0,.025), v=24), koni(PRN, .46, .46, .3, (0,0,.72), v=6), kutu(mat('blk', '#4A4B4E', .6, .4), (1.9,1.5,.95), (0,0,1.32), bev=.1), koni(MTL, .28, .28, .8, (0,0,2.1), v=24), kutu(mat('kp', '#F26B2A', 0, .4), (2.1,1.7,1.5), (0,0,3.1), bev=.22)], 'nozul')
ANC = {}
def nokta_(ad, p): bpy.context.view_layer.update() if os.environ.get('ANCY') else None; v = world_to_camera_view(sc, cam, Vector(p)); ANC[ad] = [round(v.x*1080,1), round((1-v.y)*1920,1), round(v.z,2)]
def cek(durum, N):                                            # kareleri çiz; ANC=1 ise yalnız etiket noktalarını yaz
    if os.environ.get('ANCY'):
        sc.render.resolution_x, sc.render.resolution_y = 720, 1280
        R = []
        for i in range(N): ANC.clear(); durum(i); bpy.context.view_layer.update(); R.append(json.loads(json.dumps(ANC)))
        json.dump(R, open(os.path.join(OUT, '..', 'anc.json'), 'w')); return
    uret(durum, N)
