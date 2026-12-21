# Arma "La novena": línea de tiempo, audio (voces + música + efectos) y video 2D.
import json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from arte import *

D = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 720, 1280
SR = 44100
FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fuentes", "fredoka-latin-600-normal.woff")
MUSIC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "musica", "terror-01-cuatro-platos.mp3")
PREVIEW = "--preview" in sys.argv

LINES = {k: (who, txt) for k, who, txt in json.load(open(os.path.join(D, "lineas.json")))}
CHAR_COLOR = {"nar": "white"}

def words_of(k):
    a = json.load(open(os.path.join(D, "audio", k + ".json")))
    c, s, e = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
    out, w, st = [], "", None
    for i, ch in enumerate(c):
        if ch == " ":
            if w: out.append([w, st, e[i - 1]]); w = ""
        else:
            if not w: st = s[i]
            w += ch
    if w: out.append([w, st, e[-1]])
    return out

def load_wav(path_mp3, filt=None):
    tmp = path_mp3 + ".wav"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", path_mp3]
    if filt: cmd += ["-af", filt]
    subprocess.run(cmd + ["-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0

# ---------------------------------------------------------------- línea de tiempo
SHOTS = [
    ("pesebre1", [("n1", 0.7)], 0.7),
    ("abuela", [("a1", 0.3)], 1.9),
    ("exterior", [("n2", 0.4)], 0.5),
    ("mesa", [("n3", 0.2)], 0.5),
    ("sala_cuenta", [("n4", 0.3), ("n5", 0.7)], 1.9),
    ("arbol_reloj", [("n6", 0.3)], 1.0),
    ("andres", [("an1", 0.2), ("an2", 0.2)], 0.6),
    ("sala_fondo", [("n7", 0.3), ("r1", 0.5)], 2.0),
    ("pesebre2", [("n8", 0.3)], 2.2),
    ("telefono", [("n9", 0.3), ("m1", 0.5)], 0.7),
    ("mama", [("n10", 0.3), ("m2", 0.5)], 1.2),
    ("sombras", [("n11", 0.3)], 1.4),
    ("ruana", [("n12", 0.6)], 1.6),
    ("final", [("n13", 0.6), ("n14", 0.7)], 1.6),
]
VOICE_FILTER = {"r1": "asetrate=44100*0.8,aresample=44100,atempo=0.9,aecho=0.8:0.7:120|260:0.35|0.25",
                "m1": "highpass=f=250,lowpass=f=5000"}

timeline = []  # (scene, start, end, [ (key, t0, words, audio) ])
t = 0.0
for scene, lines, tail in SHOTS:
    st = t; items = []
    for k, pre in lines:
        t += pre
        aud = load_wav(os.path.join(D, "audio", k + ".mp3"), VOICE_FILTER.get(k))
        ws = words_of(k)
        if k == "r1": ws = [[w, s / 0.72, e / 0.72] for w, s, e in ws]  # el filtro alarga la voz
        items.append((k, t, ws, aud)); t += len(aud) / SR
    t += tail
    timeline.append((scene, st, t, items))
TOTAL = t
print("duración", round(TOTAL, 2))

def scene_at(tt):
    for sc in timeline:
        if sc[1] <= tt < sc[2]: return sc
    return timeline[-1]

def word_time(scene, key, word, nth=0):
    for s, st, en, items in timeline:
        if s != scene: continue
        for k, t0, ws, _ in items:
            if k != key: continue
            hits = [w for w in ws if w[0].strip(".,¡!¿?…:").lower() == word.lower()]
            return t0 + hits[nth][1]
    raise KeyError((scene, key, word))

R_CATORCE = word_time("sala_cuenta", "n5", "Catorce")
R_ROJO = word_time("arbol_reloj", "n6", "rojo")
R_RELOJ = word_time("arbol_reloj", "n6", "reloj")
R_USTEDES_END = None
for k, t0, ws, _ in [i for s in timeline if s[0] == "pesebre2" for i in s[3]]:
    R_USTEDES_END = t0 + [w for w in ws if w[0].startswith("ustedes")][0][2]
    R_TUYA = t0 + [w for w in ws if w[0] == "tuya"][0][1]
R_VENTANA = word_time("pesebre2", "n8", "ventana")
R_MSG = [i for s in timeline if s[0] == "telefono" for i in s[3]][1][1]
R_TIENE = word_time("sombras", "n11", "Tiene", 0) if False else None
for k, t0, ws, _ in [i for s in timeline if s[0] == "sombras" for i in s[3]]:
    R_TIENE = t0 + [w for w in ws if w[0] == "Tiene"][0][1]
    R_DETRAS = t0 + [w for w in ws if w[0] == "detrás"][0][1]
R_VUELTA = word_time("ruana", "n12", "vuelta")
R_A = word_time("final", "n13", "A")
R_B = word_time("final", "n13", "B")
R_COMENTA = word_time("final", "n14", "Comenta")
print("revelaciones", [round(x, 2) for x in (R_CATORCE, R_VENTANA, R_TIENE, R_VUELTA)])

# ---------------------------------------------------------------- audio
def build_audio():
    n = int(TOTAL * SR) + SR
    voice = np.zeros(n); speaking = np.zeros(n)
    for s, st, en, items in timeline:
        for k, t0, ws, aud in items:
            i = int(t0 * SR); voice[i:i + len(aud)] += aud * (0.9 if k != "m1" else 0.75)
            speaking[i:i + len(aud)] = 1
    # música: piezas de la pista original
    with wave.open(load_wav.__globals__["D"] + "/_m.wav", "w") if False else open(os.devnull) as _: pass
    m = load_wav(MUSIC)
    def seg(a, b): return m[int(a * SR):int(b * SR)].copy()
    def fill(a, b, la, lb, length):
        out = seg(a, b)
        while len(out) < length * SR:
            loop = seg(la, lb); xf = int(0.8 * SR)
            ramp = np.linspace(0, 1, xf)
            out[-xf:] = out[-xf:] * (1 - ramp) + loop[:xf] * ramp
            out = np.concatenate([out, loop[xf:]])
        return out[: int(length * SR)]
    music = np.zeros(n)
    def put(sig, t0, fade_out=0.05):
        i = int(t0 * SR); sig = sig.copy(); fo = int(fade_out * SR)
        if fo: sig[-fo:] *= np.linspace(1, 0, fo)
        music[i:i + len(sig)] += sig[: n - i]
    put(fill(4.0, 25.0, 12.0, 24.5, R_CATORCE - 0.8), 0.0)                 # subida hasta antes de "Catorce"
    put(fill(25.9, 50.0, 30.0, 48.5, R_USTEDES_END + 0.15 - R_CATORCE), R_CATORCE)  # golpe en "Catorce"
    put(fill(81.0, 100.0, 88.0, 99.5, R_TIENE - 0.1 - R_VENTANA), R_VENTANA)        # golpe en "ventana"
    c0 = R_VUELTA - (59.0 - 55.6)
    put(seg(55.6, min(78.0, 55.6 + TOTAL - c0)), c0, 0.02)              # crescendo -> golpe al darse vuelta
    # nivel: baja bajo la voz, protagonista en las pausas
    sm = np.convolve(speaking, np.ones(int(0.35 * SR)) / int(0.35 * SR), mode="same")
    gain = 1.0 - 0.62 * np.clip(sm, 0, 1)
    after = np.arange(n) / SR > R_CATORCE
    gain[after] = (1.0 - 0.5 * np.clip(sm, 0, 1))[after]  # en la parte de suspenso la música pesa más
    mix = voice + music * gain * 0.55
    # efectos
    rng = np.random.default_rng(5)
    def place(sig, t0, g=1.0):
        i = int(t0 * SR); j = min(n, i + len(sig)); mix[i:j] += sig[: j - i] * g
    def tick():
        tt = np.arange(int(0.04 * SR)) / SR
        return np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 180)
    def boom(f0=55, d=2.0):
        tt = np.arange(int(d * SR)) / SR
        return np.sin(2 * np.pi * (f0 * tt - 12 * tt ** 2)) * np.exp(-tt * 2.5)
    def maraca():
        tt = np.arange(int(0.12 * SR)) / SR; x = rng.standard_normal(len(tt))
        x = np.diff(x, prepend=0) * np.exp(-tt * 35); return x / np.abs(x).max()
    def buzz():
        tt = np.arange(int(0.9 * SR)) / SR
        x = np.sign(np.sin(2 * np.pi * 160 * tt)) * (np.sin(2 * np.pi * 4 * tt) > -0.2)
        return x * 0.3
    def cricket():
        tt = np.arange(int(0.25 * SR)) / SR
        return np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 30 * tt) > 0.3) * np.exp(-tt * 6)
    # conteo: un tic por número
    for i in range(13): place(tick(), COUNT1_T[i], 0.25)
    for i in range(13): place(tick(), COUNT2_T[i], 0.25)
    place(boom(48, 2.5), R_CATORCE, 0.7)
    sc = [s for s in timeline if s[0] == "exterior"][0]
    for k in np.arange(sc[1], sc[2], 0.6): place(cricket(), k + rng.uniform(0, 0.3), 0.06)
    sc = [s for s in timeline if s[0] == "mesa"][0]
    for k in np.arange(sc[1] + 2.5, sc[1] + 3.6, 0.13): place(maraca(), k, 0.12)
    sc = [s for s in timeline if s[0] == "andres"][0]
    for k in np.arange(sc[1] + 0.2, sc[2] - 0.2, 0.16): place(maraca(), k, 0.16)
    for k in np.arange(R_RELOJ, [s for s in timeline if s[0] == "arbol_reloj"][0][2], 0.18): place(tick(), k, 0.35)
    place(buzz(), R_MSG - 0.5, 0.25)
    place(boom(50, 2.0), R_VENTANA, 0.6)
    place(boom(42, 3.0), R_VUELTA, 0.8)
    mix /= np.abs(mix).max() / 0.95
    p = os.path.join(D, "mezcla.wav")
    with wave.open(p, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return p

# envolventes para mover la boca
MOUTH = {}
for s, st, en, items in timeline:
    for k, t0, ws, aud in items:
        if LINES[k][0] == "nar": continue
        hop = SR // FPS
        rms = np.array([np.sqrt(np.mean(aud[i:i + hop] ** 2)) for i in range(0, len(aud), hop)])
        MOUTH[k] = (t0, rms > max(0.02, rms.max() * 0.18))

def talking(keys, tt):
    for k in keys:
        if k in MOUTH:
            t0, env = MOUTH[k]; i = int((tt - t0) * FPS)
            if 0 <= i < len(env): return bool(env[i])
    return False

def blink(tt, seed=0):
    p = (tt + seed * 1.37) % 3.7
    return p < 0.12

# ---------------------------------------------------------------- sprites
_cache = {}
def sprite(key, svg_body, w, h, s):
    k = (key, s)
    if k not in _cache:
        body = f'<g transform="scale({s})">{svg_body}</g>'
        _cache[k] = svg_img(body, int(w * s), int(h * s))
    return _cache[k]

def person_sprite(name, mouth="c", eyes="o", s=1.0, look=0.0, brows=0):
    body = g(person(FAM[name], mouth, eyes, look, brows), 150, 170)
    return sprite(("p", name, mouth, eyes, look, brows), body, 300, 520, s)

def paste_c(base, spr, cx, cy, s_anchor=(150, 170), s=1.0):
    base.alpha_composite(spr, (int(cx - s_anchor[0] * s), int(cy - s_anchor[1] * s)))

def paste_center(base, spr, cx, cy):
    base.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))

# ---------------------------------------------------------------- escenarios (estáticos)
def bg_sala_parts():
    back = svg_img(wall("#2b374b", "#303e54") + floor() + window(40, 180, 220, 330) + clock_face(470, 260, 70)
                   + tree(660, 360, 210, 640), BW, BH)
    back.alpha_composite(radial((BW, BH), (430, 760), 520, (255, 196, 110), 70))
    for x, nm in zip((300, 400, 500, 600), ("marta", "tio", "prima", "papa")):
        paste_c(back, person_sprite(nm, "c", "o", 0.34), x, 610, s=0.34)
    sofa = f'''<g stroke="{INK}" stroke-width="8" stroke-linejoin="round">
<rect x="130" y="730" width="610" height="190" rx="40" fill="#7a2f3a"/>'''
    front = svg_img(sofa + "</g>", BW, BH)
    for x, nm in zip((200, 310, 420, 530, 640), ("abuelo", "mama", "abuela", "tia2", "tio2")):
        paste_c(front, person_sprite(nm, "c", "c" if nm in ("abuela",) else "o", 0.34), x, 775, s=0.34)
    seat = svg_img(f'''<g stroke="{INK}" stroke-width="8" stroke-linejoin="round">
<rect x="120" y="860" width="630" height="150" rx="30" fill="#8a3542"/>
<rect x="95" y="770" width="80" height="240" rx="34" fill="#7a2f3a"/><rect x="695" y="770" width="80" height="240" rx="34" fill="#7a2f3a"/>
<rect x="150" y="1008" width="24" height="40" fill="#3a281d"/><rect x="696" y="1008" width="24" height="40" fill="#3a281d"/></g>''', BW, BH)
    front.alpha_composite(seat)
    for x, nm in zip((170, 350, 530, 700), ("nino", "andres", "primo2", "nina")):
        paste_c(front, person_sprite(nm, "c", "o", 0.40), x, 1120, s=0.40)
    cush = svg_img(f'''<g stroke="{INK}" stroke-width="7">''' + "".join(
        f'<ellipse cx="{x}" cy="1275" rx="88" ry="34" fill="{c}"/>' for x, c in ((170, "#3f6a8a"), (350, "#a0533a"), (530, "#5a7a3a"), (700, "#6a4c86"))) + "</g>", BW, BH)
    front.alpha_composite(cush)
    return back, front

HEADS = [(300, 610), (400, 610), (500, 610), (600, 610), (200, 775), (310, 775), (420, 775), (530, 775), (640, 775),
         (170, 1120), (350, 1120), (530, 1120), (700, 1120)]
RUANA_XY = (180, 600)
TREE_PTS = tree_bulbs(660, 380, 210, 600)

def bulbs_state(tt, pts, r=7):
    red = tt >= R_ROJO
    phase = int(tt * 3)
    key = ("bulbs", id(pts), "red" if red else phase % 5, r)
    if key not in _cache:
        _cache[key] = glow_layer(bulbs_layer(pts, phase % 5, red, r), radius=10)
    return _cache[key]

def draw_hands(img, cx, cy, r, tt):
    d = ImageDraw.Draw(img)
    if tt < R_RELOJ: minutes = 50 + (tt - 0) * 0.02
    else: minutes = 50 + 3 * min(1, (tt - R_RELOJ) / 4) + max(0, tt - R_RELOJ) * 0.25
    hh = 11 + minutes / 60
    for ang, ln, wd in ((hh / 12 * 360, r * 0.55, 10), (minutes / 60 * 360, r * 0.82, 7)):
        a = math.radians(ang)
        d.line((cx, cy, cx + math.sin(a) * ln, cy - math.cos(a) * ln), fill=(27, 33, 48), width=wd)
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(27, 33, 48))

def pesebre_bg(variant):
    body = f'<rect width="{BW}" height="{BH}" fill="#1b2232"/>'
    body += f'<path d="M0 980 Q200 900 432 940 Q650 980 {BW} 920 L{BW} {BH} L0 {BH} Z" fill="#2f4a2a"/>'
    random.seed(4)
    for i in range(60):
        x, y = random.uniform(0, BW), random.uniform(990, BH)
        body += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(18, 40):.0f}" ry="{random.uniform(8, 16):.0f}" fill="#3b5a32" opacity="0.8"/>'
    body += f'<path d="M0 700 L140 560 L260 690 L380 520 L520 700 L640 560 L{BW} 700 L{BW} 940 L0 940 Z" fill="#26314a" stroke="{INK}" stroke-width="6"/>'
    body += stable(432, 1040, 0.95)
    body += manger(432, 930, 0.95)
    if variant == 1:
        body += animal(250, 880, 0.7, "buey") + animal(615, 880, 0.7, "mula")
        for x, c in ((130, "#c46a3a"), (740, "#3a6ac4"), (330, "#7a9a3a")):
            body += clay(x, 1180, 1.1, False, c)
    return svg_img(body, BW, BH)

PES_LIGHTS = [(40 + i * 40, 330 + 60 * math.sin(i / 21 * math.pi) * -1 + 40) for i in range(21)]

def clay_fig(cx, y, s, body_col, head_col, turned=False, faceless=False):
    t = f'<g stroke="{INK}" stroke-width="{6 * s}" stroke-linejoin="round">'
    t += f'<path d="M{cx - 38 * s} {y + 120 * s} Q{cx - 40 * s} {y + 30 * s} {cx} {y + 28 * s} Q{cx + 40 * s} {y + 30 * s} {cx + 38 * s} {y + 120 * s} Z" fill="{body_col}"/>'
    t += f'<circle cx="{cx}" cy="{y}" r="{32 * s}" fill="{head_col}"/>'
    if faceless: pass
    elif turned: t += f'<circle cx="{cx + 22 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/><path d="M{cx + 28 * s} {y + 6 * s} l8 3" />'
    else: t += f'<circle cx="{cx - 11 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/><circle cx="{cx + 11 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/>'
    return t + "</g>"

def blurred(img, r=10, dark=0.55):
    b = img.filter(ImageFilter.GaussianBlur(r))
    ov = Image.new("RGBA", b.size, (10, 12, 22, int(255 * (1 - dark)))); b.alpha_composite(ov); return b

# ---------------------------------------------------------------- escenas
class Scene:
    cam = (1.0, 1.0, (BW / 2, BH / 2), (BW / 2, BH / 2))
    def __init__(self, name, st, en, items):
        self.name, self.st, self.en, self.items = name, st, en, items
        self.keys = [k for k, *_ in items]
    def camera(self, tt):
        z0, z1, c0, c1 = self.cam
        k = (tt - self.st) / max(0.01, self.en - self.st); k = k * k * (3 - 2 * k)
        return z0 + (z1 - z0) * k, (c0[0] + (c1[0] - c0[0]) * k, c0[1] + (c1[1] - c0[1]) * k)

SALA_BACK, SALA_FRONT = bg_sala_parts()
SALA_FULL = SALA_BACK.copy(); SALA_FULL.alpha_composite(SALA_FRONT)
SALA_BLUR = blurred(SALA_FULL, 12, 0.5)

def sala_frame(tt, ruana_front=False, numbers=None):
    im = SALA_BACK.copy()
    spr = sprite(("ruana", ruana_front), g(ruana_front() if ruana_front else ruana_back(), 150, 170), 300, 520, 0.36)
    sway = 3 * math.sin(tt * 1.1)
    paste_c(im, spr, RUANA_XY[0] + sway, RUANA_XY[1], s=0.36)
    im.alpha_composite(SALA_FRONT)
    im = add_glow(im, bulbs_state(tt, TREE_PTS))
    draw_hands(im, 470, 260, 70, tt)
    if tt >= R_ROJO:
        im.alpha_composite(Image.new("RGBA", im.size, (120, 0, 0, 40)))
    if numbers:
        d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 46)
        for (x, y), num, col in numbers:
            d.text((x, y - 95), str(num), font=f, fill=col, anchor="mm", stroke_width=6, stroke_fill=(20, 20, 30))
    return im

# tiempos del conteo
sc = [s for s in timeline if s[0] == "sala_cuenta"][0]
n4 = [i for i in sc[3] if i[0] == "n4"][0]; n5 = [i for i in sc[3] if i[0] == "n5"][0]
t_trece = n4[1] + [w for w in n4[2] if w[0].startswith("Trece")][0][1]
COUNT1_T = [n4[1] + 0.2 + (t_trece - n4[1] - 0.25) * i / 12 for i in range(13)]
t_v = n5[1] + n5[2][-2][2]  # fin de "contar."
COUNT2_T = [t_v + 0.05 + (R_CATORCE - t_v - 0.25) * i / 12 for i in range(13)]

class SalaCuenta(Scene):
    cam = (1.0, 1.06, (BW / 2, 820), (BW / 2, 800))
    def frame(self, tt):
        nums = []
        if tt < COUNT2_T[0] - 0.05:
            for i, t0 in enumerate(COUNT1_T):
                if tt >= t0: nums.append((HEADS[i], i + 1, (255, 255, 255)))
        else:
            for i, t0 in enumerate(COUNT2_T):
                if tt >= t0: nums.append((HEADS[i], i + 1, (255, 255, 255)))
            if tt >= R_CATORCE: nums.append(((RUANA_XY[0], RUANA_XY[1]), 14, (255, 60, 50)))
        return sala_frame(tt, False, nums)

class SalaFondo(Scene):
    cam = (1.05, 2.0, (BW / 2, 800), (RUANA_XY[0] + 40, RUANA_XY[1] + 60))
    def frame(self, tt): return sala_frame(tt)

class Pesebre1(Scene):
    cam = (1.0, 1.5, (BW / 2, 900), (560, 1150))
    def __init__(self, *a):
        super().__init__(*a)
        self.bg = pesebre_bg(1)
        self.bg.alpha_composite(svg_img(clay_fig(560, 1150, 1.1, "#1e1612", "#3a2b24", faceless=True), BW, BH))
    def frame(self, tt):
        return add_glow(self.bg.copy(), bulbs_state(0, PES_LIGHTS, 9) if False else glow_cycle(PES_LIGHTS, tt))

def glow_cycle(pts, tt, r=9):
    phase = int(tt * 2.5) % 5; key = ("pes", phase)
    if key not in _cache: _cache[key] = glow_layer(bulbs_layer(pts, phase, False, r), radius=10)
    return _cache[key]

class Pesebre2(Scene):
    cam = (1.0, 1.0, (BW / 2, 900), (BW / 2, 900))
    def __init__(self, *a):
        super().__init__(*a)
        self.bg = pesebre_bg(2)
        body = ""
        cols = [FAM[n]["shirt"] for n in ("marta", "tio", "prima", "papa", "abuelo", "mama", "abuela", "tia2", "tio2", "nino", "andres", "primo2", "nina")]
        skins = [FAM[n]["skin"] for n in ("marta", "tio", "prima", "papa", "abuelo", "mama", "abuela", "tia2", "tio2", "nino", "andres", "primo2", "nina")]
        pos = [(110 + i * 92, 1120) for i in range(7)] + [(150 + i * 100, 1270) for i in range(6)]
        for (x, y), c, sk in zip(pos, cols, skins): body += clay_fig(x, y, 0.85, c, sk)
        body += clay_fig(770, 1250, 0.85, "#1e1612", "#3a2b24", faceless=True)
        body += f'<rect x="700" y="1330" width="120" height="110" fill="#101a33" stroke="{INK}" stroke-width="7"/><circle cx="790" cy="1355" r="12" fill="#f1ecd6"/>'
        body += clay_fig(640, 1400, 1.0, "#2f5d8a", "#c98e6a", turned=True)
        self.bg.alpha_composite(svg_img(body, BW, BH))
    def camera(self, tt):
        if tt < R_TUYA: k = (tt - self.st) / (R_TUYA - self.st); return 1.0 + 0.08 * k, (BW / 2, 1000 + 100 * k)
        k = min(1, (tt - R_TUYA) / 2.0); k = k * k * (3 - 2 * k)
        return 1.08 + 1.1 * k, (BW / 2 + (680 - BW / 2) * k, 1100 + (1390 - 1100) * k)
    def frame(self, tt): return add_glow(self.bg.copy(), glow_cycle(PES_LIGHTS, tt))

class Abuela(Scene):
    cam = (1.0, 1.12, (BW / 2, 800), (BW / 2, 760))
    def __init__(self, *a):
        super().__init__(*a)
        b = svg_img(wall("#3a2c27", "#40312b", 1100) + floor(1100, "#2e2019", "#352419")
                    + f'<rect x="560" y="180" width="200" height="260" fill="#5a3a26" stroke="{INK}" stroke-width="8"/><rect x="585" y="205" width="150" height="210" fill="#d9c28a" stroke="{INK}" stroke-width="5"/><path d="M660 240 L660 380 M615 290 L705 290" stroke="#6b4a32" stroke-width="14"/>', BW, BH)
        b.alpha_composite(radial((BW, BH), (200, 1250), 700, (255, 180, 90), 120))
        self.bg = b
    def frame(self, tt):
        im = self.bg.copy()
        tk = talking(self.keys, tt)
        eyes = "c" if blink(tt) else "h"
        s = 2.15
        paste_c(im, person_sprite("abuela", "o" if tk else "f", eyes, s), BW / 2, 700, s=s)
        cand = sprite(("cand",), candle(80, 300, 220, 70), 160, 320, 1.0)
        im.alpha_composite(cand, (110, 1215))
        fl = svg_img(flame(190, 1300, 1.4, tt), BW, BH) if ("fl", int(tt * 10) % 8) not in _cache else _cache[("fl", int(tt * 10) % 8)]
        _cache[("fl", int(tt * 10) % 8)] = fl
        im.alpha_composite(fl)
        return im

class Exterior(Scene):
    cam = (1.0, 1.1, (BW / 2, 800), (BW / 2, 760))
    def __init__(self, *a):
        super().__init__(*a)
        body = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1022"/><stop offset="1" stop-color="#22305a"/></linearGradient></defs>'
        body += f'<rect width="{BW}" height="{BH}" fill="url(#sk)"/>'
        random.seed(9)
        for i in range(70): body += f'<circle cx="{random.uniform(0, BW):.0f}" cy="{random.uniform(0, 700):.0f}" r="{random.uniform(1, 2.6):.1f}" fill="#dfe6ff"/>'
        body += '<circle cx="680" cy="210" r="62" fill="#f1ecd6"/>'
        body += f'<path d="M0 820 L150 640 L300 780 L470 600 L640 790 L{BW} 650 L{BW} 1000 L0 1000 Z" fill="#141c30"/>'
        body += f'<rect y="1180" width="{BW}" height="{BH - 1180}" fill="#2a2a33"/>'
        body += f'<g stroke="{INK}" stroke-width="9" stroke-linejoin="round"><rect x="120" y="760" width="624" height="430" fill="#6f6a7d"/>'
        body += f'<path d="M80 770 L432 520 L784 770 Z" fill="#7a3b2a"/>'
        for x in (170, 560):
            body += f'<rect x="{x}" y="850" width="140" height="150" fill="#f3c96b"/><path d="M{x + 70} 850 L{x + 70} 1000 M{x} 925 L{x + 140} 925" stroke-width="7"/>'
        body += '<rect x="370" y="900" width="124" height="290" fill="#4a3426"/><circle cx="472" cy="1050" r="8" fill="#f2c230"/></g>'
        for x in (200, 245, 600, 645):
            body += f'<circle cx="{x}" cy="905" r="20" fill="#2a1d17"/><rect x="{x - 22}" y="922" width="44" height="40" rx="12" fill="#2a1d17"/>'
        self.bg = svg_img(body, BW, BH)
        self.bg.alpha_composite(radial((BW, BH), (432, 950), 480, (255, 200, 110), 60))
        self.pts = [(100 + i * 33, 770 - (i * 33 + 20 if i < 11 else (21 - i) * 33 + 20) * 0.7) for i in range(22)]
    def frame(self, tt):
        im = add_glow(self.bg.copy(), glow_cycle(self.pts, tt, 8))
        d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 54)
        a = min(1, (tt - self.st) / 0.5)
        txt = "24 DIC · 11:50 p. m."
        bb = d.textbbox((BW / 2, 400), txt, font=f, anchor="mm")
        d.rounded_rectangle((bb[0] - 30, bb[1] - 18, bb[2] + 30, bb[3] + 18), 30, fill=(15, 18, 30, int(220 * a)))
        d.text((BW / 2, 400), txt, font=f, fill=(255, 210, 90, int(255 * a)), anchor="mm")
        return im

class Mesa(Scene):
    cam = (1.0, 1.15, (BW / 2, 800), (BW / 2, 860))
    def __init__(self, *a):
        super().__init__(*a)
        body = f'<rect width="{BW}" height="{BH}" fill="#5a3a26"/>'
        for y in range(0, BH, 120): body += f'<line x1="0" y1="{y}" x2="{BW}" y2="{y}" stroke="#4a2f1e" stroke-width="5"/>'
        body += f'<rect x="60" y="260" width="744" height="1100" rx="20" fill="#8e2a2a" stroke="{INK}" stroke-width="8"/><rect x="90" y="290" width="684" height="1040" fill="none" stroke="#e0b040" stroke-width="6" stroke-dasharray="20 12"/>'
        body += f'<g stroke="{INK}" stroke-width="7"><circle cx="290" cy="620" r="190" fill="#efe6cf"/>'
        random.seed(2)
        for i in range(7):
            a = i / 7 * 2 * math.pi; x, y = 290 + 95 * math.cos(a) * (i > 0), 620 + 95 * math.sin(a) * (i > 0)
            body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="56" fill="#d9973a"/><circle cx="{x - 16:.0f}" cy="{y - 18:.0f}" r="14" fill="#f1c26a" stroke="none"/>'
        body += '<circle cx="600" cy="980" r="170" fill="#efe6cf"/>'
        for i in range(3):
            for j in range(3):
                x, y = 510 + i * 62, 890 + j * 62
                body += f'<rect x="{x}" y="{y}" width="56" height="56" rx="6" fill="#e8d3a0"/><circle cx="{x + 18}" cy="{y + 20}" r="3" fill="#7a4a2a" stroke="none"/><circle cx="{x + 36}" cy="{y + 34}" r="3" fill="#7a4a2a" stroke="none"/>'
        body += '<circle cx="600" cy="480" r="95" fill="#efe6cf"/><circle cx="600" cy="480" r="72" fill="#4a2a1a"/><path d="M695 470 q50 10 0 40" fill="none" stroke-width="14"/>'
        body += '<g transform="rotate(-25 250 1120)"><ellipse cx="250" cy="1060" rx="70" ry="90" fill="#c0392b"/><rect x="238" y="1145" width="24" height="150" fill="#d9b070"/></g>'
        body += '<g transform="rotate(25 420 1120)"><ellipse cx="420" cy="1060" rx="70" ry="90" fill="#2f7a4a"/><rect x="408" y="1145" width="24" height="150" fill="#d9b070"/></g></g>'
        self.bg = svg_img(body, BW, BH)
        self.bg.alpha_composite(radial((BW, BH), (432, 760), 600, (255, 190, 100), 50))
    def frame(self, tt):
        im = self.bg.copy(); d = ImageDraw.Draw(im)
        for i in range(3):
            pts = [(560 + i * 40 + 12 * math.sin(tt * 3 + y / 30 + i), 380 - y) for y in range(0, 160, 8)]
            d.line(pts, fill=(240, 240, 240, 120), width=6)
        return im

class ArbolReloj(Scene):
    def __init__(self, *a):
        super().__init__(*a)
        self.tree = svg_img(wall("#2b374b", "#303e54") + floor(1250) + tree(90, 330, 690, 1000), BW, BH)
        self.pts = tree_bulbs(90, 380, 690, 900, n=60, seed=5)
        self.clock = svg_img(wall("#2b374b", "#303e54", BH) + clock_face(BW / 2, 720, 300), BW, BH)
    def camera(self, tt):
        if tt < R_RELOJ: k = (tt - self.st) / (R_RELOJ - self.st); return 1.0 + 0.1 * k, (BW / 2, 800)
        k = (tt - R_RELOJ) / (self.en - R_RELOJ); return 1.0 + 0.12 * k, (BW / 2, 760)
    def frame(self, tt):
        if tt < R_RELOJ:
            red = tt >= R_ROJO; ph = int(tt * 3) % 5
            key = ("tb", "r" if red else ph)
            if key not in _cache: _cache[key] = glow_layer(bulbs_layer(self.pts, ph, red, 13), radius=14)
            im = add_glow(self.tree.copy(), _cache[key])
            if red: im.alpha_composite(Image.new("RGBA", im.size, (120, 0, 0, 40)))
            return im
        im = self.clock.copy(); draw_hands(im, BW / 2, 720, 300, tt)
        d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 64)
        mins = 50 + 3 * min(1, (tt - R_RELOJ) / 4)
        d.text((BW / 2, 1180), f"11:{int(mins):02d}", font=f, fill=(255, 210, 90), anchor="mm", stroke_width=6, stroke_fill=(20, 20, 30))
        return im

class Andres(Scene):
    cam = (1.0, 1.08, (BW / 2, 800), (BW / 2, 780))
    def frame(self, tt):
        im = SALA_BLUR.copy()
        tk = talking(self.keys, tt)
        mouth = "w" if tk else "s"
        eyes = "c" if (tk and int(tt * 4) % 3 == 0) else "o"
        s = 2.1
        bob = 8 * math.sin(tt * 14)
        paste_c(im, person_sprite("andres", mouth, eyes, s), BW / 2, 690 + bob, s=s)
        for x, c, ph in ((170, "#c0392b", 0), (700, "#2f7a4a", 1.5)):
            m = sprite(("mar", c), f'<g stroke="{INK}" stroke-width="7"><ellipse cx="60" cy="80" rx="55" ry="72" fill="{c}"/><rect x="50" y="148" width="20" height="120" fill="#d9b070"/><circle cx="60" cy="280" r="28" fill="#d49d76"/></g>', 130, 320, 1.0)
            dy = 14 * math.sin(tt * 22 + ph)
            im.alpha_composite(m.rotate(12 * math.sin(tt * 20 + ph), resample=Image.BICUBIC, expand=False), (int(x - 65), int(980 + dy)))
        return im

class Telefono(Scene):
    cam = (1.0, 1.1, (BW / 2, 820), (BW / 2, 800))
    def __init__(self, *a):
        super().__init__(*a)
        self.before = self.phone(False); self.after = self.phone(True)
    def phone(self, msg):
        ph = Image.new("RGBA", (420, 820), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, 419, 819), 50, fill=(20, 22, 28), outline=(27, 33, 48), width=8)
        d.rounded_rectangle((18, 18, 401, 801), 38, fill=(235, 229, 220))
        d.rectangle((18, 60, 401, 150), fill=(38, 92, 80))
        f = ImageFont.truetype(FONT, 30); fs = ImageFont.truetype(FONT, 24); fb = ImageFont.truetype(FONT, 27)
        d.text((40, 30), "11:56", font=fs, fill=(40, 40, 40))
        d.ellipse((36, 78, 96, 138), fill=(200, 170, 120)); d.text((66, 108), "F", font=f, fill=(60, 40, 20), anchor="mm")
        d.text((112, 88), "Familia", font=f, fill="white"); d.text((112, 122), "14 miembros", font=fs, fill=(200, 230, 220))
        def bubble(y, who, txt, col):
            lines, cur = [], ""
            for w in txt.split():
                if fb.getlength(cur + " " + w) > 300: lines.append(cur); cur = w
                else: cur = (cur + " " + w).strip()
            lines.append(cur)
            h = 50 + 34 * len(lines)
            d.rounded_rectangle((34, y, 386, y + h), 18, fill="white")
            d.text((52, y + 10), who, font=fs, fill=col)
            for i, l in enumerate(lines): d.text((52, y + 42 + i * 34), l, font=fb, fill=(30, 30, 30))
            return y + h + 18
        y = bubble(180, "Tía Marta", "¿Ya van a acostar al Niño?", (190, 80, 60))
        y = bubble(y, "Abuela", "A las doce, mijos.", (100, 70, 160))
        if msg: bubble(y, "Mamá", "Ya casi llegamos, hay un trancón horrible. Guárdennos natilla.", (40, 120, 90))
        return ph
    def frame(self, tt):
        im = SALA_BLUR.copy()
        ph = self.after if tt >= R_MSG - 0.4 else self.before
        sh = 0
        if R_MSG - 0.5 <= tt < R_MSG + 0.3: sh = 8 * math.sin(tt * 90)
        hand = sprite(("mano",), f'<g stroke="{INK}" stroke-width="8"><path d="M60 300 Q40 120 120 60 L300 60 Q380 120 360 300 Z" fill="#c98e6a"/><ellipse cx="70" cy="80" rx="40" ry="70" fill="#c98e6a"/></g>', 420, 360, 1.0)
        im.alpha_composite(ph.rotate(-4, expand=True, resample=Image.BICUBIC), (int(BW / 2 - 225 + sh), 420))
        im.alpha_composite(hand, (int(BW / 2 - 210 + sh), 1100))
        return im

class Mama(Scene):
    cam = (1.0, 1.15, (BW / 2, 800), (BW / 2, 740))
    def frame(self, tt):
        im = SALA_BLUR.copy()
        im.alpha_composite(radial((BW, BH), (150, 1300), 600, (255, 180, 90), 90))
        m2 = [i for i in self.items if i[0] == "m2"][0][1]
        awake = tt >= m2 - 0.3
        tk = talking(self.keys, tt)
        eyes = ("c" if blink(tt, 2) else "o") if awake else "c"
        mouth = ("o" if tk else "s") if awake else "c"
        s = 2.1
        paste_c(im, person_sprite("mama", mouth, eyes, s, 0.0, -2 if awake else 0), BW / 2, 690, s=s)
        book = sprite(("libro",), f'<g stroke="{INK}" stroke-width="7"><rect x="10" y="10" width="200" height="140" rx="10" fill="#6a1f2a"/><path d="M110 40 L110 120 M80 70 L140 70" stroke="#e0b040" stroke-width="10"/></g>', 220, 160, 1.0)
        im.alpha_composite(book, (int(BW / 2 - 110), 1180))
        if awake:
            hand = sprite(("mano2",), f'<g stroke="{INK}" stroke-width="7"><path d="M20 40 Q60 0 140 20 L220 60 Q240 90 210 100 L120 90 Q60 130 20 100 Z" fill="#c98e6a"/></g>', 260, 140, 1.0)
            k = min(1, (tt - m2) / 0.4)
            im.alpha_composite(hand, (int(-120 + 150 * k), 1380))
        return im

class Sombras(Scene):
    cam = (1.0, 1.12, (BW / 2, 760), (560, 700))
    def __init__(self, *a):
        super().__init__(*a)
        b = Image.new("RGBA", (BW, BH), (0, 0, 0, 255))
        grad = Image.linear_gradient("L").resize((BW, BH)).point(lambda v: int(40 + v * 0.75))
        warm = Image.new("RGBA", (BW, BH), (190, 130, 70, 255)); b = Image.composite(warm, b, grad)
        self.bg = b
    def frame(self, tt):
        im = self.bg.copy()
        sh = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
        sway = 10 * math.sin(tt * 2.3) + 4 * math.sin(tt * 7.1)
        heads = [(80, 560, 70), (230, 520, 80), (380, 540, 75), (560, 600, 85), (720, 520, 75), (860, 560, 70)]
        for i, (x, y, r) in enumerate(heads):
            x += sway * (1 + i * 0.1)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(25, 15, 12, 200))
            d.rounded_rectangle((x - r * 1.6, y + r * 0.6, x + r * 1.6, y + 700), 60, fill=(25, 15, 12, 200))
        mx = 380 + sway * 1.2
        if tt >= R_TIENE:
            k = min(1, (tt - R_TIENE) / max(0.3, (R_DETRAS - R_TIENE + 0.6)))
            ang = math.radians(170 - 120 * k)
            ex, ey = mx + 60, 640
            hx, hy = ex + math.cos(ang) * 230, ey - math.sin(ang) * 230
            d.line((ex, ey, hx, hy), fill=(25, 15, 12, 220), width=46)
            d.line((hx, hy, hx + math.cos(ang - 0.6) * 300, hy - math.sin(ang - 0.6) * 300), fill=(25, 15, 12, 230), width=24)
        else:
            d.rounded_rectangle((mx - 60, 700, mx + 60, 790), 10, fill=(25, 15, 12, 220))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        im.alpha_composite(sh)
        for i, x in enumerate((180, 432, 690)):
            key = ("cs", i)
            if key not in _cache: _cache[key] = sprite(("cand",), candle(80, 300, 220, 70), 160, 320, 1.0)
            im.alpha_composite(_cache[key], (int(x - 80), 1240))
            fk = ("fl2", i, int(tt * 10) % 8)
            if fk not in _cache: _cache[fk] = svg_img(flame(x, 1325, 1.4, tt + i), BW, BH)
            im.alpha_composite(_cache[fk])
        im.alpha_composite(radial((BW, BH), (432, 1300), 700, (255, 170, 80), 70))
        return im

class Ruana(Scene):
    cam = (1.0, 1.25, (BW / 2, 820), (BW / 2, 760))
    def frame(self, tt):
        im = SALA_BLUR.copy()
        im.alpha_composite(Image.new("RGBA", im.size, (90, 0, 0, 70)))
        front = tt >= R_VUELTA
        s = 2.3
        spr = sprite(("ruanaG", front), g(ruana_front() if front else ruana_back(), 150, 170), 300, 520, s)
        paste_c(im, spr, BW / 2 + 4 * math.sin(tt * 1.3), 720, s=s)
        d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 58)
        txt = "11:59"
        d.rounded_rectangle((BW / 2 - 120, 150, BW / 2 + 120, 240), 24, fill=(15, 18, 30, 230))
        d.text((BW / 2, 195), txt, font=f, fill=(255, 70, 60), anchor="mm")
        return im

class Final(Scene):
    def __init__(self, *a):
        super().__init__(*a)
        body = f'<rect width="{BW}" height="{BH}" fill="#3a281d"/>'
        for y in range(0, BH, 110): body += f'<line x1="0" y1="{y}" x2="{BW}" y2="{y}" stroke="#2c1e16" stroke-width="6"/>'
        self.bg = svg_img(body, BW, BH)
        self.bg.alpha_composite(radial((BW, BH), (BW / 2, 700), 700, (255, 190, 100), 60))
        self.cardA = self.card("A", "Cantas con todos", f'<g stroke="{INK}" stroke-width="7"><ellipse cx="90" cy="70" rx="45" ry="58" fill="#c0392b"/><rect x="82" y="125" width="16" height="90" fill="#d9b070"/></g>')
        self.cardB = self.card("B", "Soplas las velas", candle(90, 215, 150, 50) + flame(90, 65, 1.0, 0))
    def card(self, letter, txt, icon):
        c = Image.new("RGBA", (360, 520)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((4, 4, 356, 516), 30, fill=(239, 230, 207), outline=(27, 33, 48), width=8)
        f = ImageFont.truetype(FONT, 90); fs = ImageFont.truetype(FONT, 38)
        d.text((180, 90), letter, font=f, fill=(192, 57, 43) if letter == "A" else (47, 93, 138), anchor="mm")
        c.alpha_composite(svg_img(icon, 180, 240), (90, 150))
        for i, l in enumerate(txt.split(" ", 1)): d.text((180, 420 + i * 46), l, font=fs, fill=(27, 33, 48), anchor="mm")
        return c
    def frame(self, tt):
        im = self.bg.copy(); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 96)
        d.text((BW / 2, 260), "¿Qué haces?", font=f, fill="white", anchor="mm", stroke_width=8, stroke_fill=(20, 20, 30))
        for t0, card, x in ((R_A, self.cardA, 60), (R_B, self.cardB, 444)):
            if tt >= t0 - 0.1:
                k = min(1, (tt - t0 + 0.1) / 0.25); sc = 0.6 + 0.4 * k + 0.08 * math.sin(k * math.pi)
                cc = card.resize((int(360 * sc), int(520 * sc)), Image.BICUBIC)
                im.alpha_composite(cc, (int(x + 180 - cc.width / 2), int(700 - cc.height / 2)))
        if tt >= R_COMENTA - 0.1:
            fb = ImageFont.truetype(FONT, 52)
            d.rounded_rectangle((120, 1040, BW - 120, 1130), 45, fill=(242, 194, 48))
            d.text((BW / 2, 1085), "Comenta A o B", font=fb, fill=(27, 33, 48), anchor="mm")
            fs = ImageFont.truetype(FONT, 38)
            d.text((BW / 2, 1185), "Lo que gane pasa en la parte 2", font=fs, fill="white", anchor="mm", stroke_width=5, stroke_fill=(20, 20, 30))
        return im

CLASSES = dict(pesebre1=Pesebre1, abuela=Abuela, exterior=Exterior, mesa=Mesa, sala_cuenta=SalaCuenta, arbol_reloj=ArbolReloj,
               andres=Andres, sala_fondo=SalaFondo, pesebre2=Pesebre2, telefono=Telefono, mama=Mama, sombras=Sombras,
               ruana=Ruana, final=Final)
SCENES = [CLASSES[s](s, st, en, items) for s, st, en, items in timeline]

# ---------------------------------------------------------------- subtítulos, golpes y render
CAPS = []
for s, st, en, items in timeline:
    for k, t0, ws, _ in items:
        col = (255, 255, 255) if LINES[k][0] == "nar" else (255, 211, 77)
        for i, (w, a, b) in enumerate(ws):
            nxt = t0 + ws[i + 1][1] if i + 1 < len(ws) else t0 + b + 0.35
            CAPS.append((w, t0 + a, min(nxt, t0 + b + 0.5), col))
FONT_CAP = ImageFont.truetype(FONT, 64)
HITS = [(R_CATORCE, 0.5, 14, (255, 255, 255)), (R_VENTANA, 0.4, 10, (255, 255, 255)), (R_VUELTA, 0.8, 26, (255, 40, 30))]
VIG = vignette((W, H), 210)

def render_frame(tt):
    sc = next((s for s in SCENES if s.st <= tt < s.en), SCENES[-1])
    big = sc.frame(tt)
    z, (cx, cy) = sc.camera(tt)
    sx, sy = 0, 0
    for t0, dur, amp, _ in HITS:
        if t0 <= tt < t0 + dur:
            k = 1 - (tt - t0) / dur; sx += amp * k * math.sin(tt * 97); sy += amp * k * math.cos(tt * 71)
    vw, vh = BW / z, BH / z
    if z < 1.0 + 2 * (abs(sx) + abs(sy)) / BW * 2:
        z = 1.0 + 2 * (abs(sx) + abs(sy)) / BW * 2; vw, vh = BW / z, BH / z
    cx += sx; cy += sy
    cx = min(max(cx, vw / 2), BW - vw / 2); cy = min(max(cy, vh / 2), BH - vh / 2)
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    fr = big.resize((W, H), Image.BICUBIC, box=box)
    fr.alpha_composite(VIG)
    for t0, dur, amp, col in HITS:
        if t0 <= tt < t0 + 0.25:
            fr.alpha_composite(Image.new("RGBA", (W, H), col + (int(150 * (1 - (tt - t0) / 0.25)),)))
    for w, a, b, col in CAPS:
        if a <= tt < b:
            k = min(1, (tt - a) / 0.08); f = FONT_CAP
            d = ImageDraw.Draw(fr)
            d.text((W / 2, H * 0.80), w, font=f, fill=col, anchor="mm", stroke_width=9, stroke_fill=(15, 15, 25))
            break
    return fr.convert("RGB")

if __name__ == "__main__":
    if "--frames" in sys.argv:
        os.makedirs(os.path.join(D, "test"), exist_ok=True)
        for x in sys.argv[sys.argv.index("--frames") + 1:]:
            render_frame(float(x)).save(os.path.join(D, "test", f"f_{float(x):06.2f}.png"))
        sys.exit()
    audio = build_audio()
    out = os.path.join(D, "la-novena.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(TOTAL * FPS)
    for i in range(nf):
        p.stdin.write(render_frame(i / FPS).tobytes())
        if i % 300 == 0: print("fotograma", i, "/", nf, flush=True)
    p.stdin.close(); p.wait()
    print("listo", out)
