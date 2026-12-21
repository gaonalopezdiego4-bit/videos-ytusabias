# Motor común para los videos de terror 2D: línea de tiempo, voces, música por momentos, efectos y render.
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from arte import *

FPS, W, H, SR = 30, 720, 1280, 44100
FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fuentes", "fredoka-latin-600-normal.woff")
MUS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "musica") + os.sep
TRACKS = {"cuatro": "terror-01-cuatro-platos.mp3", "cajita": "terror-02-cajita.mp3",
          "pulso": "terror-03-pulso.mp3", "viento": "terror-04-viento.mp3"}
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache")
os.makedirs(CACHE, exist_ok=True)

def font(n): return ImageFont.truetype(FONT, n)

def load_wav(path, filt=None):
    tag = os.path.basename(os.path.dirname(os.path.dirname(path))) + "_" + os.path.basename(path) + ("_f%d" % (abs(hash(filt)) % 10 ** 8) if filt else "")
    tmp = os.path.join(CACHE, tag + ".wav")
    if not os.path.exists(tmp):
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", path]
        if filt: cmd += ["-af", filt]
        subprocess.run(cmd + ["-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0

class Story:
    """shots: [(escena, [(clave o '_', pausa o duración)], cola)]."""
    def __init__(self, D, shots, filters=None, stretch=None):
        self.D = D
        self.lines = {k: (who, txt) for k, who, txt in json.load(open(os.path.join(D, "lineas.json")))}
        filters = filters or {}; stretch = stretch or {}
        self.timeline = []; t = 0.0
        for scene, lines, tail in shots:
            st = t; items = []
            for k, pre in lines:
                if k == "_": t += pre; continue
                t += pre
                aud = load_wav(os.path.join(D, "audio", k + ".mp3"), filters.get(k))
                ws = self.words_of(k)
                f = stretch.get(k, 1.0)
                ws = [[w, a * f, b * f] for w, a, b in ws]
                items.append((k, t, ws, aud)); t += len(aud) / SR
            t += tail
            self.timeline.append((scene, st, t, items))
        self.total = t
        self.items = {k: (t0, ws, aud) for _, _, _, its in self.timeline for k, t0, ws, aud in its}
        self.mouth = {}
        hop = SR // FPS
        for k, (t0, ws, aud) in self.items.items():
            rms = np.array([np.sqrt(np.mean(aud[i:i + hop] ** 2)) for i in range(0, len(aud), hop)])
            self.mouth[k] = (t0, rms > max(0.02, rms.max() * 0.18))
        print("duración", round(t, 2)); print(" ".join(f"{s[0]}:{s[1]:.1f}" for s in self.timeline))

    def words_of(self, k):
        a = json.load(open(os.path.join(self.D, "audio", k + ".json")))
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

    def word(self, key, word, nth=0, end=False):
        t0, ws, _ = self.items[key]
        hits = [w for w in ws if w[0].strip(".,¡!¿?…:«»").lower() == word.lower()]
        return t0 + hits[nth][2 if end else 1]
    def start(self, key): return self.items[key][0]
    def end(self, key): t0, ws, aud = self.items[key]; return t0 + len(aud) / SR
    def scene(self, name): return [s for s in self.timeline if s[0] == name][0]

    def talking(self, keys, tt):
        for k in keys:
            if k in self.mouth:
                t0, env = self.mouth[k]; i = int((tt - t0) * FPS)
                if 0 <= i < len(env): return bool(env[i])
        return False

def blink(tt, seed=0): return (tt + seed * 1.37) % 3.7 < 0.12

# ---------------------------------------------------------------- sprites
_cache = {}
def cached(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]

def sprite(key, svg_body, w, h, s=1.0):
    return cached((key, s), lambda: svg_img(f'<g transform="scale({s})">{svg_body}</g>', int(w * s), int(h * s)))

def person_sprite(cfg_name, cfg, mouth="c", eyes="o", s=1.0, look=0.0, brows=0, extra=""):
    body = g(person(cfg, mouth, eyes, look, brows) + extra, 150, 170)
    return sprite(("p", cfg_name, mouth, eyes, look, brows), body, 300, 520, s)

def paste_c(base, spr, cx, cy, s=1.0, anchor=(150, 170)):
    base.alpha_composite(spr, (int(cx - anchor[0] * s), int(cy - anchor[1] * s)))

def blurred(img, r=10, dark=0.55):
    b = img.filter(ImageFilter.GaussianBlur(r))
    b.alpha_composite(Image.new("RGBA", b.size, (10, 12, 22, int(255 * (1 - dark))))); return b

def label(im, txt, y, size=54, fg=(255, 210, 90), bg=(15, 18, 30, 225), a=1.0):
    d = ImageDraw.Draw(im); f = font(size)
    bb = d.textbbox((BW / 2, y), txt, font=f, anchor="mm")
    d.rounded_rectangle((bb[0] - 30, bb[1] - 18, bb[2] + 30, bb[3] + 18), 30, fill=bg[:3] + (int(bg[3] * a),))
    d.text((BW / 2, y), txt, font=f, fill=fg + (int(255 * a),), anchor="mm")

class Scene:
    cam = (1.0, 1.0, (BW / 2, BH / 2), (BW / 2, BH / 2))
    def __init__(self, S, name, st, en, items):
        self.S, self.name, self.st, self.en, self.items = S, name, st, en, items
        self.keys = [k for k, *_ in items]
        self.setup()
    def setup(self): pass
    def k(self, tt, a=None, b=None):
        a = self.st if a is None else a; b = self.en if b is None else b
        x = min(1, max(0, (tt - a) / max(0.01, b - a))); return x * x * (3 - 2 * x)
    def camera(self, tt):
        z0, z1, c0, c1 = self.cam; k = self.k(tt)
        return z0 + (z1 - z0) * k, (c0[0] + (c1[0] - c0[0]) * k, c0[1] + (c1[1] - c0[1]) * k)

def final_cards(bg, a_card, b_card, tA, tB, tC, tt, cta="Comenta A o B", sub="Lo que gane pasa en la parte 2"):
    im = bg.copy(); d = ImageDraw.Draw(im)
    d.text((BW / 2, 260), "¿Qué haces?", font=font(96), fill="white", anchor="mm", stroke_width=8, stroke_fill=(20, 20, 30))
    for t0, card, x in ((tA, a_card, 60), (tB, b_card, 444)):
        if tt >= t0 - 0.1:
            k = min(1, (tt - t0 + 0.1) / 0.25); sc = 0.6 + 0.4 * k + 0.08 * math.sin(k * math.pi)
            cc = card.resize((int(360 * sc), int(520 * sc)), Image.BICUBIC)
            im.alpha_composite(cc, (int(x + 180 - cc.width / 2), int(700 - cc.height / 2)))
    if tt >= tC - 0.1:
        d.rounded_rectangle((120, 1040, BW - 120, 1130), 45, fill=(242, 194, 48))
        d.text((BW / 2, 1085), cta, font=font(52), fill=(27, 33, 48), anchor="mm")
        d.text((BW / 2, 1185), sub, font=font(38), fill="white", anchor="mm", stroke_width=5, stroke_fill=(20, 20, 30))
    return im

def card(letter, txt, icon_svg):
    c = Image.new("RGBA", (360, 520)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((4, 4, 356, 516), 30, fill=(239, 230, 207), outline=(27, 33, 48), width=8)
    d.text((180, 90), letter, font=font(90), fill=(192, 57, 43) if letter == "A" else (47, 93, 138), anchor="mm")
    c.alpha_composite(svg_img(icon_svg, 180, 240), (90, 150))
    for i, l in enumerate(txt.split("\n")): d.text((180, 420 + i * 46), l, font=font(38), fill=(27, 33, 48), anchor="mm")
    return c

# ---------------------------------------------------------------- música por momentos
class Music:
    def __init__(self, total):
        self.n = int(total * SR) + SR; self.buf = np.zeros(self.n); self.tr = {}
    def track(self, name):
        if name not in self.tr: self.tr[name] = load_wav(MUS + TRACKS[name])
        return self.tr[name]
    def seg(self, name, a, b): m = self.track(name); return m[int(a * SR):int(b * SR)].copy()
    def fill(self, name, a, b, la, lb, length):
        out = self.seg(name, a, b); xf = int(0.8 * SR)
        while len(out) < length * SR:
            loop = self.seg(name, la, lb); r = np.linspace(0, 1, xf)
            out[-xf:] = out[-xf:] * (1 - r) + loop[:xf] * r
            out = np.concatenate([out, loop[xf:]])
        return out[: max(1, int(length * SR))]
    def put(self, sig, t0, fade_in=0.0, fade_out=0.05, gain=1.0):
        i = int(t0 * SR); sig = sig.copy() * gain
        fi, fo = int(fade_in * SR), int(fade_out * SR)
        if fi: sig[:fi] *= np.linspace(0, 1, fi)
        if fo: sig[-fo:] *= np.linspace(1, 0, fo)
        j = min(self.n, i + len(sig)); self.buf[i:j] += sig[: j - i]
    def section(self, name, src_a, t0, t1, loop=None, fade_in=0.0, fade_out=0.05, gain=1.0):
        """Pone la pista `name` desde su segundo src_a entre t0 y t1 (con bucle si hace falta)."""
        L = t1 - t0
        la, lb = loop if loop else (src_a, src_a + L + 1)
        sig = self.fill(name, src_a, min(lb, src_a + L + 1) if not loop else lb, la, lb, L)
        self.put(sig, t0, fade_in, fade_out, gain)

# ---------------------------------------------------------------- efectos
rng = np.random.default_rng(5)
def _t(d): return np.arange(int(d * SR)) / SR
def tick(f=1800): t = _t(0.04); return np.sin(2 * np.pi * f * t) * np.exp(-t * 180)
def boom(f0=55, d=2.0): t = _t(d); return np.sin(2 * np.pi * (f0 * t - 12 * t ** 2)) * np.exp(-t * 2.5)
def buzz():
    t = _t(0.9); return np.sign(np.sin(2 * np.pi * 160 * t)) * (np.sin(2 * np.pi * 4 * t) > -0.2) * 0.3
def knock():
    t = _t(0.25); x = np.sin(2 * np.pi * 110 * t) * np.exp(-t * 30) + 0.5 * rng.standard_normal(len(t)) * np.exp(-t * 90)
    return x / np.abs(x).max()
def ding(warp=1.0):
    t = _t(2.5); x = sum(a * np.sin(2 * np.pi * f * warp * t * (1 - 0.04 * t * (warp < 1))) for f, a in ((880, 1), (1318, 0.5), (2200, 0.2)))
    return x * np.exp(-t * 2.2) / 1.7
def _pk(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p
def click(): t = _t(0.03); return _pk(rng.standard_normal(len(t)) * np.exp(-t * 300), 0.6)
def shuffle():
    t = _t(0.5); x = rng.standard_normal(len(t)); x = np.convolve(x, np.ones(40) / 40, "same")
    return _pk(x * np.sin(np.pi * t / 0.5) ** 2, 0.6)
def breath(d=1.6):
    t = _t(d); x = rng.standard_normal(len(t)); x = np.convolve(x, np.ones(25) / 25, "same")
    return _pk(x * np.sin(np.pi * t / d) ** 2, 0.6)
def engine(d):
    t = _t(d); f = 38 + 2 * np.sin(2 * np.pi * 0.2 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR)
    x += 0.4 * np.convolve(rng.standard_normal(len(t)), np.ones(60) / 60, "same") * 6
    return _pk(x, 0.5)
def brake():
    t = _t(1.4); x = np.sin(2 * np.pi * (2400 - 500 * t) * t) * 0.4 + 0.6 * rng.standard_normal(len(t)) * np.exp(-t * 2)
    return _pk(x * np.exp(-t * 1.8), 0.8)
def door_hiss():
    t = _t(1.2); x = rng.standard_normal(len(t)); x = np.diff(x, prepend=0)
    return _pk(x * np.exp(-t * 2.5), 0.5)

class Mix:
    def __init__(self, S, music, duck=0.62, duck_after=None, duck2=0.5, music_gain=0.55):
        self.S = S; n = music.n; self.n = n
        voice = np.zeros(n); speaking = np.zeros(n)
        for k, (t0, ws, aud) in S.items.items():
            i = int(t0 * SR); voice[i:i + len(aud)] += aud * 0.9; speaking[i:i + len(aud)] = 1
        sm = np.convolve(speaking, np.ones(int(0.35 * SR)) / int(0.35 * SR), mode="same")
        gain = 1.0 - duck * np.clip(sm, 0, 1)
        if duck_after is not None:
            after = np.arange(n) / SR > duck_after
            gain[after] = (1.0 - duck2 * np.clip(sm, 0, 1))[after]
        self.mix = voice + music.buf * gain * music_gain
    def place(self, sig, t0, g=1.0):
        i = int(t0 * SR); j = min(self.n, i + len(sig))
        if i < self.n: self.mix[i:j] += sig[: j - i] * g
    def write(self, path):
        m = self.mix / (np.percentile(np.abs(self.mix), 99.97) / 0.8)
        m = np.tanh(m * 1.1) / np.tanh(1.1) * 0.95  # limitador suave para los golpes
        with wave.open(path, "w") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
        return path

# ---------------------------------------------------------------- render
VIG = vignette((W, H), 210)
TINTS = {}  # escena -> capa de color según la tensión
TENSION = {1: None, 2: (10, 20, 45, 20), 3: (10, 20, 45, 40), 4: (10, 20, 45, 65), 5: (10, 20, 45, 85)}
def make_caps(S, colors):
    caps = []
    for k, (t0, ws, _) in S.items.items():
        col = colors.get(S.lines[k][0], (255, 211, 77))
        for i, (w, a, b) in enumerate(ws):
            nxt = t0 + ws[i + 1][1] if i + 1 < len(ws) else t0 + b + 0.35
            caps.append((w, t0 + a, min(nxt, t0 + b + 0.5), col))
    return caps

def render_frame(scenes, caps, hits, tt, speaker_tag=None):
    sc = next((s for s in scenes if s.st <= tt < s.en), scenes[-1])
    big = sc.frame(tt)
    z, (cx, cy) = sc.camera(tt)
    sx = sy = 0
    for t0, dur, amp, _ in hits:
        if t0 <= tt < t0 + dur:
            k = 1 - (tt - t0) / dur; sx += amp * k * math.sin(tt * 97); sy += amp * k * math.cos(tt * 71)
    zmin = 1.0 + 4 * (abs(sx) + abs(sy)) / BW
    if z < zmin: z = zmin
    vw, vh = BW / z, BH / z
    cx += sx; cy += sy
    cx = min(max(cx, vw / 2), BW - vw / 2); cy = min(max(cy, vh / 2), BH - vh / 2)
    fr = big.resize((W, H), Image.BICUBIC, box=(cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2))
    tint = TINTS.get(sc.name)
    if tint: fr.alpha_composite(cached(("tint", tint), lambda: Image.new("RGBA", (W, H), tint)))
    fr.alpha_composite(VIG)
    for t0, dur, amp, col in hits:
        if t0 <= tt < t0 + 0.25:
            fr.alpha_composite(Image.new("RGBA", (W, H), col + (int(150 * (1 - (tt - t0) / 0.25)),)))
    for w, a, b, col in caps:
        if a <= tt < b:
            ImageDraw.Draw(fr).text((W / 2, H * 0.80), w, font=font(64), fill=col, anchor="mm", stroke_width=9, stroke_fill=(15, 15, 25))
            break
    if speaker_tag:
        txt = speaker_tag(tt)
        if txt:
            d = ImageDraw.Draw(fr); f = font(34)
            d.text((W / 2, H * 0.80 - 62), txt, font=f, fill=(230, 230, 240), anchor="mm", stroke_width=6, stroke_fill=(15, 15, 25))
    return fr.convert("RGB")

def run(S, scenes, caps, hits, build_audio, out, speaker_tag=None):
    if "--frames" in sys.argv:
        os.makedirs(os.path.join(S.D, "test"), exist_ok=True)
        for x in sys.argv[sys.argv.index("--frames") + 1:]:
            render_frame(scenes, caps, hits, float(x), speaker_tag).save(os.path.join(S.D, "test", f"f_{float(x):06.2f}.png"))
        return
    audio = build_audio()
    if "--audio" in sys.argv: print("audio", audio); return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                          "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(S.total * FPS)
    for i in range(nf):
        p.stdin.write(render_frame(scenes, caps, hits, i / FPS, speaker_tag).tobytes())
        if i % 600 == 0: print("fotograma", i, "/", nf, flush=True)
    p.stdin.close(); p.wait(); print("listo", out)
