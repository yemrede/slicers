"""Kareler + Nil sesi + sentez muzik/efekt + altyazi + logo -> mp4.
Kullanim: python montaj.py <kare_dizini> <cikti.mp4> [--jl|--ikili|--finalden] [--taslak]"""
import sys, os, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..')
FR, OUT = sys.argv[1], sys.argv[2]; FPS = 24; FN = '--finalden' in sys.argv; N = 888 if FN else 240; W, HT = 1080, 1920; SR = 48000; D = N / FPS
TMP = OUT + '.wav'; IK = FN or '--ikili' in sys.argv; JL = IK or '--jl' in sys.argv; SES, SON = ('final_oncesi', 36.5) if FN else ('bitirince', 7.72) if JL else ('felipe', 8.18)
# ---- ses ----
n = int(SR * D); mix = np.zeros((n, 2)); rng = np.random.default_rng(1)
def add(t, x, g=1., pan=0.):
    i = int(t * SR); x = x[:max(0, n - i)]; mix[i:i + len(x), 0] += x * g * (1 - max(0, pan)); mix[i:i + len(x), 1] += x * g * (1 + min(0, pan))
def T(d): return np.arange(int(SR * d)) / SR
def lp(x, fc):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(f / (1 + (q / fc) ** 4), len(x))
def hp(x, fc): return x - lp(x, fc)
def noise(d): return rng.standard_normal(int(SR * d))
music = np.zeros(n)
def ma(t, x, g):
    i = int(t * SR); x = x[:max(0, n - i)]; music[i:i + len(x)] += x * g
bpm = 108; b = 60 / bpm; ch = [(57, 60, 64, 67), (53, 57, 60, 64), (48, 55, 60, 64), (55, 59, 62, 67)]
f0 = lambda m: 440 * 2 ** ((m - 69) / 12)
for k in range(int(D / b) + 1):
    c = ch[(k // 4) % 4]; t = T(.32); ma(k * b, np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 11), .55)
    if k % 2: ma(k * b, hp(noise(.16), 1200) * np.exp(-T(.16) * 26), .13)
    for h in range(4): ma((k + h / 4) * b, hp(noise(.04), 7000) * np.exp(-T(.04) * 90), .05 if h % 2 else .03)
    for h in (0, .5):
        t = T(b * .45); f = f0(c[0] - 24); s = np.sign(np.sin(2 * np.pi * f * t)) * .5 + np.sin(2 * np.pi * f * t); ma((k + h) * b, lp(s, 420) * np.exp(-t * 3.5), .24)
    for h in range(4):
        t = T(.28); f = f0(c[(k + h) % 4] + 12); ma((k + h / 4) * b, lp(2 * ((f * t) % 1) - 1, 2600) * np.exp(-t * 12), .075)
    if k % 4 == 0:
        t = T(4 * b); pad = sum(2 * ((f0(m) * dt * t) % 1) - 1 for m in c for dt in (.996, 1.004)); ma(k * b, lp(pad, 900) * np.minimum(1, t * 6) * np.minimum(1, (4 * b - t) * 6), .035)
def whoosh(d=.4): t = T(d); return lp(hp(noise(d), 500), 4500) * np.sin(np.pi * t / d) ** 2
def bell(fs, d=.7, k=6): t = T(d); return sum(np.sin(2 * np.pi * f * t) for f in fs) / len(fs) * np.exp(-t * k)
def fx_felipe():
    for t in (2.1, 3.42, 5.0, 6.15, 8.1): add(max(0, t - .16), whoosh(.36), .20)
    for i in range(4): add(.27 + i * .5715 / 1, lp(noise(.06), 900) * np.exp(-T(.06) * 70), .5)                   # adim
    add(1.45, hp(noise(.03), 2500) * np.exp(-T(.03) * 120), .35); add(1.53, hp(noise(.04), 1800) * np.exp(-T(.04) * 90), .4)  # klik
    t = T(.5); add(2.14, np.sin(2 * np.pi * np.cumsum(620 + 260 * np.sin(2 * np.pi * 13 * t)) / SR) * np.exp(-t * 5), .16)       # komik titreme
    add(3.46, bell((2093, 3136), .09, 25), .35); add(3.54, bell((2637, 3951, 5274), .9, 5), .38)                             # kasa
    for i in range(9): add(3.6 + i * .14, hp(noise(.07), 3000) * np.sin(np.pi * T(.07) / .07), .07, (-1) ** i * .5)
    t = T(.55); add(5.45, np.sin(2 * np.pi * np.cumsum(700 - 520 * t / .55) / SR) * np.exp(-t * 3), .10)                       # rahatlama
    t = T(.85); e = np.minimum(1, t * 2.5) * (1 - t / .85) ** .5; add(6.0, lp(2 * ((np.cumsum(70 + 90 * np.sin(np.pi * t / .85)) / SR) % 1) - 1, 700) * e, .34, .4)
    t = T(.42); add(6.42, np.sin(2 * np.pi * np.cumsum(1150 + 160 * np.sin(2 * np.pi * 37 * t) - 500 * t) / SR) * np.sin(np.pi * t / .42) * .6, .17)
    for i in range(4): add(7.0 + i * .13, bell((3300 + 500 * (i % 2), 5200), .16, 28), .12)
    add(7.6, bell((2637, 3520, 5274), .5, 9), .22)
    for t0 in (8.62, 8.86):
        t = T(.17); add(t0, lp(sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (415, 523)), 2600) * np.minimum(1, (.17 - t) * 40), .10)
    t = T(1.9); add(8.1, lp(2 * ((np.cumsum(95 + 45 * t) / SR) % 1) - 1, 520) * np.minimum(1, t * 6), .20)
def fx_jl():
    for t in (1.86, 2.84, 5.48, 7.80): add(max(0, t - .16), whoosh(.36), .22)
    for i in range(4): add(.22 + i * .628, lp(noise(.07), 700) * np.exp(-T(.07) * 60), .55)                              # iskelede adim
    t = T(1.95); add(0, lp(noise(1.95), 260) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 11 * t))) * np.minimum(1, (1.95 - t) * 4), .55, -.4)   # helikopter
    add(.30, hp(noise(.03), 2500) * np.exp(-T(.03) * 120), .30); add(.38, hp(noise(.04), 1800) * np.exp(-T(.04) * 90), .35)
    t = T(.35); add(1.92, np.sin(2 * np.pi * (52 * t + 6 * (1 - np.exp(-t * 20)))) * np.exp(-t * 8), .55)                 # durdurma vurusu
    add(4.42, bell((1568, 2349), .4, 9), .30); add(4.50, bell((2093, 3136), .5, 8), .26)                                 # 5
    add(5.56, hp(noise(.03), 2200) * np.exp(-T(.03) * 110), .45); add(5.62, hp(noise(.05), 1500) * np.exp(-T(.05) * 80), .45)   # canta kilidi
    add(6.12, bell((2093, 3136), .09, 25), .32); add(6.20, bell((2637, 3951, 5274), .9, 5), .36)
    for i in range(12): add(5.85 + i * .15, hp(noise(.07), 3000) * np.sin(np.pi * T(.07) / .07), .07, (-1) ** i * .5)
    t = T(2.2); add(7.8, lp(2 * ((np.cumsum(120 + 28 * np.sin(2 * np.pi * .83 * t)) / SR) % 1) - 1, 620) * np.minimum(1, t * 7), .24)        # tekne
    add(7.8, lp(hp(noise(2.2), 700), 5200) * (.6 + .4 * np.sin(2 * np.pi * 1.66 * t)) * np.minimum(1, t * 6), .13)
    add(7.8, lp(np.sign(np.sin(2 * np.pi * np.cumsum(900 + 330 * np.sin(2 * np.pi * 1.5 * t)) / SR)), 2400) * np.minimum(1, t * 3), .055, .35)   # siren
    add(7.8, lp(noise(2.2), 240) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 11 * t))), .32, .4)
def fx_ikili():
    for t in (1.86, 2.84, 5.48, 7.80): add(max(0, t - .16), whoosh(.36), .22)
    for i in range(3): add(.30 + i * .604, lp(noise(.06), 900) * np.exp(-T(.06) * 70), .45)                              # adim
    t = T(.35); add(1.92, np.sin(2 * np.pi * (52 * t + 6 * (1 - np.exp(-t * 20)))) * np.exp(-t * 8), .55)                 # durdurma vurusu
    add(4.42, bell((1568, 2349), .4, 9), .30); add(4.50, bell((2093, 3136), .5, 8), .26); add(4.95, bell((3136, 4699), .3, 14), .18)   # 5 + goz kirpma
    add(6.12, bell((2093, 3136), .09, 25), .32); add(6.20, bell((2637, 3951, 5274), .9, 5), .36)                           # kasa
    for i in range(14): add(5.55 + i * .15, hp(noise(.07), 3000) * np.sin(np.pi * T(.07) / .07), .07, (-1) ** i * .5)      # banknot
    for t0 in (8.30, 8.54):
        t = T(.17); add(t0, lp(sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (415, 523)), 2600) * np.minimum(1, (.17 - t) * 40), .10)      # korna
    t = T(2.2); add(7.8, lp(2 * ((np.cumsum(95 + 40 * t) / SR) % 1) - 1, 520) * np.minimum(1, t * 6), .20)                # motor
def fx_finalden():
    for t in (3.60, 6.92, 10.64, 12.60, 16.28, 22.36, 28.56, 33.38, 34.92): add(max(0, t - .16), whoosh(.36), .20)
    buzz = lambda t0, g=.16: add(t0, lp(sum(np.sign(np.sin(2 * np.pi * f * T(.28))) for f in (147, 196)), 1500) * np.minimum(1, (.28 - T(.28)) * 30), g)
    ding = lambda t0, f=2093, g=.26: add(t0, bell((f, f * 1.5), .5, 8), g)
    thud = lambda t0, g=.55: add(t0, np.sin(2 * np.pi * (52 * T(.35) + 6 * (1 - np.exp(-T(.35) * 20)))) * np.exp(-T(.35) * 8), g)
    cash = lambda t0: (add(t0, bell((2093, 3136), .09, 25), .30), add(t0 + .08, bell((2637, 3951, 5274), .9, 5), .34))
    for i in range(4): add(.55 + i * .45, bell((880,), .10, 30), .16)                                                     # gerilim
    thud(2.34); buzz(2.40, .10); ding(3.94); ding(4.02, 2637)
    add(10.22, hp(noise(.04), 1800) * np.exp(-T(.04) * 90), .45); thud(10.24, .45); ding(10.34, 1760); buzz(11.14)        # kayit
    for i in range(15): add(14.80 + i * .045, lp(noise(.05), 1400) * np.exp(-T(.05) * 80), .30, (i % 5 - 2) * .2)
    cash(14.66)
    for i, t0 in enumerate((17.3, 18.0, 18.7, 19.44)): ding(t0, (1047, 1319, 1568, 2093)[i], .24)
    ding(21.22, 2637, .22)
    for t0 in (25.70, 27.38): thud(t0, .6); add(t0, hp(noise(.03), 1500) * np.exp(-T(.03) * 100), .35)                    # damga
    for i in range(20):
        t0 = 30.55 + i * .145
        if t0 < 33.3: add(t0, bell((3300 + 500 * (i % 3), 5200), .14, 30), .09, (-1) ** i * .3)
    cash(31.88); add(33.50, bell((3136, 4699), .4, 10), .16); buzz(34.18); cash(35.0)
    for i in range(12): add(34.95 + i * .15, bell((3300 + 500 * (i % 3), 5200), .14, 30), .08, (-1) ** i * .4)
fx_finalden() if FN else fx_ikili() if IK else fx_jl() if JL else fx_felipe()
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(R, f'referans_paketi/{SES}/ses_nil_raw.mp3'), '-t', str(SON), '-af', f'afade=t=out:st={SON - .08}:d=0.08', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
vo = np.frombuffer(raw, np.float32).astype(float); vo = vo / np.abs(vo).max() * .92
env = lp(np.abs(np.pad(vo, (0, max(0, n - len(vo))))[:n]), 6); duck = 1 - .55 * np.clip(env / .10, 0, 1)
music *= .62 * duck * np.minimum(1, (D - np.arange(n) / SR) * 3)
mix += music[:, None]; add(0, vo, 1.05); mix = np.tanh(mix * .9)
w = wave.open(TMP, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32000).astype('<i2').tobytes()); w.close()
# ---- goruntu ----
F = lambda s: ImageFont.truetype(os.path.join(R, 'fonts/Anton-Regular.ttf'), s)
ws = [x for x in json.load(open(os.path.join(R, f'referans_paketi/{SES}/words.json'))) if x['start'] < SON - .08]
if JL and not FN:   # sayi ekranda rakamla
    k = next(i for i, x in enumerate(ws) if x['text'].startswith('altm')); ws = ws[:k] + [dict(text='67.000$', start=ws[k]['start'], end=ws[k + 3]['end'])]
G = []; g = []
for x in ws:
    g.append(x)
    if len(g) == 3 or x['text'][-1] in ('.,?;:!' if FN else '.,?;') and not x['text'].endswith('000') or x['text'] in ('öldürürsen', "bırakırsan"): G.append(g); g = []
if g: G.append(g)
EN = {'Protective': 'PROTECTIVE', 'Lucia\'nın': "LUCIA'NIN", 'Professional': 'PROFESSIONAL'}
up = lambda s: EN[s] if s in EN else s.replace('i', 'İ').replace('ı', 'I').upper().rstrip('.,;')
def caption(im, t):
    for i, g in enumerate(G):
        end = G[i + 1][0]['start'] if i + 1 < len(G) else g[-1]['end'] + .15
        if g[0]['start'] <= t < end:
            k = min(1, (t - g[0]['start']) / .12); sz = 104
            tx = [up(x['text']) for x in g]
            while sum(F(sz).getlength(a) for a in tx) + 26 * (len(tx) - 1) > 940: sz -= 4
            f = F(int(sz * (.80 + .20 * k))); wd = sum(f.getlength(a) for a in tx) + 26 * (len(tx) - 1); x0 = (W - wd) / 2; y = 1415
            sh = Image.new('RGBA', im.size); d = ImageDraw.Draw(sh); x = x0
            for a in tx: d.text((x, y + 8), a, font=f, fill=(0, 0, 0, 190), stroke_width=13, stroke_fill=(0, 0, 0, 190), anchor='lm'); x += f.getlength(a) + 26
            box = (0, y - 140, W, y + 150); im.alpha_composite(sh.crop(box).filter(ImageFilter.GaussianBlur(7)), box[:2]); d = ImageDraw.Draw(im); x = x0
            for a, q in zip(tx, g):
                on = q['start'] - .03 <= t; act = on and t < q['end'] + .10
                d.text((x, y), a, font=f, fill='#FFD23F' if act or '$' in a and on else 'white', stroke_width=9, stroke_fill='#1B0B33', anchor='lm'); x += f.getlength(a) + 26
            return
logo = Image.open(os.path.join(R, 'artozlab_logo.png')).convert('RGBA'); logo.thumbnail((190, 190), Image.LANCZOS)
RZ = [(6.95, '1/5'), (12.62, '2/5'), (16.30, '3/5'), (22.38, '4/5'), (28.58, '5/5')]
def rozet(im, t):
    k = [x for x in RZ if x[0] <= t]
    if not k: return
    u = min(1, (t - k[-1][0]) / .25); s = 1 + .35 * np.sin(np.pi * u) * (1 - u * .3) if u < 1 else 1; f = F(int(78 * s)); w, h = 118 * s, 58 * s; d = ImageDraw.Draw(im); y = 190
    d.rounded_rectangle((W / 2 - w - 7, y - h - 7, W / 2 + w + 7, y + h + 7), h, fill='#1B0B33'); d.rounded_rectangle((W / 2 - w, y - h, W / 2 + w, y + h), h, fill='#FFD23F'); d.text((W / 2, y), k[-1][1], font=f, fill='#1B0B33', anchor='mm')
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HT}', '-r', str(FPS), '-i', '-', '-i', TMP, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000',
                      '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(D), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(N):
    im = Image.open(os.path.join(FR, f'{i - i % 2 if "--taslak" in sys.argv else i:04d}.png')).convert('RGB').resize((W, HT), Image.LANCZOS)
    if '--taslak' not in sys.argv: im = im.filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    if JL: im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.18 if IK else 1.38)).enhance(1.06 if IK else 1.10)
    im = im.convert('RGBA'); caption(im, i / FPS); FN and rozet(im, i / FPS); im.alpha_composite(logo, ((W - logo.width) // 2, 1700)); p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; os.remove(TMP); print('TAMAM', OUT)
