# "La excursión" (parte 1): terror solo con diálogos, 2D.
import math, os, random
from motor import *
import motor

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "excursion")
SHOTS = [
    ("titulo", [("_", 2.4)], 0.0),
    ("kevin_cel", [("k1", 0.2)], 0.4),
    ("sofi_ventana", [("s1", 0.2)], 0.4),
    ("retrovisor", [("h1", 0.2)], 0.3),
    ("juanes_ventana", [("j1", 0.2), ("h2", 0.15)], 0.6),
    ("techo", [("_", 3.0)], 0.6),
    ("profe_pie", [("p1", 0.2)], 0.3),
    ("conteo", [("p2", 0.2)], 1.6),
    ("kevin_nadie", [("k2", 0.2)], 0.3),
    ("profe_baja", [("p3", 0.2)], 0.6),
    ("parabrisas", [("h3", 0.3)], 1.2),
    ("cuarenta", [("_", 2.6)], 0.0),
    ("kevin_bajando", [("k3", 0.3)], 0.3),
    ("sofi_hora", [("s2", 0.2)], 0.4),
    ("cel_mama", [("k4", 0.2)], 0.8),
    ("sofi_nunca", [("s3", 0.2)], 0.8),
    ("risita", [("j0", 0.3)], 0.5),
    ("sofi_pregunta", [("s4", 0.2)], 0.4),
    ("juanes_nuevo", [("j2", 0.3), ("j3", 0.5)], 0.8),
    ("frenazo", [("_", 2.8)], 0.0),
    ("hernando_grita", [("h4", 0.1)], 0.9),
    ("tu_ventana", [("_", 3.4)], 0.0),
    ("juanes_final", [("j4", 0.2)], 1.8),
    ("cierre", [("_", 4.0)], 0.0),
]
S = Story(D, SHOTS, filters={"h3": "volume=0.8,lowpass=f=6000"})

R_32 = S.word("p2", "dos")
R_CURVA = S.word("h3", "curva")
R_LLAMADA = S.start("k4")
R_MENSAJE = S.word("k4", "mensaje")
R_CONTO = S.word("j2", "contó")
R_FRENO = S.scene("frenazo")[1] + 0.3
R_DOOR = R_FRENO + 1.3
T_KNOCKS = [S.scene("techo")[1] + 0.6 + i * 0.75 for i in range(3)]
W_KNOCKS = [S.scene("tu_ventana")[1] + 0.9 + i * 0.8 for i in range(3)]
R_J4 = S.start("j4")
R_CARD = S.scene("cuarenta")[1]
print("revelaciones", [round(x, 2) for x in (R_32, R_FRENO, W_KNOCKS[2], R_J4)])

NAVY, WHITE = "#24365a", "#eef0f2"
CH = {
    "profe": dict(skin="#c98e6a", hair="long", hair_color="#3b2a20", shirt="#5a6e8a", collar="#e9e2d0", glasses=True),
    "hernando": dict(skin="#a8704e", hair="short", hair_color="#8d8d8d", shirt="#7a6a48", collar="#d8cfa8", mustache="#6a6a6a", old=True),
    "kevin": dict(skin="#d49d76", hair="short", hair_color="#2a1d17", shirt=NAVY, collar=WHITE),
    "sofi": dict(skin="#c48a64", hair="long", hair_color="#1d1512", shirt=NAVY, collar=WHITE),
    "juanes": dict(skin="#d6a07a", hair="curly", hair_color="#3b2a20", shirt=NAVY, collar=WHITE),
}
OTHERS = [dict(skin=sk, hair=h, hair_color=hc, shirt=NAVY, collar=WHITE) for sk, h, hc in
          (("#b07a55", "short", "#1a1210"), ("#d9a582", "long", "#6b3f22"), ("#8f5b3e", "curly", "#1a1210"), ("#cf9670", "bun", "#3b2a20"),
           ("#c98e6a", "short", "#3b2a20"), ("#a86d4c", "long", "#1d1512"))]
def who(name, mouth="c", eyes="o", s=1.0, look=0.0, brows=0):
    return person_sprite(name, CH[name], mouth, eyes, s, look, brows)

# ---------------------------------------------------------------- bus
def bus(view="front", light="warm"):
    """Pasillo del bus en perspectiva. view: front (hacia el conductor) o back (hacia la última fila)."""
    vx, vy = 432, 640
    seat_c = "#2f4f7a" if light != "red" else "#3a2f4a"
    wall = {"warm": "#8a7d66", "cold": "#5a6470", "red": "#4a3438"}[light]
    s = f'<rect width="{BW}" height="{BH}" fill="{wall}"/>'
    s += f'<path d="M0 0 L{BW} 0 L{vx + 150} {vy - 170} L{vx - 150} {vy - 170} Z" fill="{"#d8d0bc" if light == "warm" else "#8e98a4" if light == "cold" else "#5a4044"}"/>'
    s += f'<path d="M260 {BH} L{vx - 60} {vy + 140} L{vx + 60} {vy + 140} L604 {BH} Z" fill="#3c3a38"/>'
    # ventanas laterales con niebla
    for side in (-1, 1):
        for i in range(4):
            k0, k1 = 0.05 + i * 0.22, 0.05 + i * 0.22 + 0.17
            def X(k): return (0 if side < 0 else BW) + (vx - (0 if side < 0 else BW)) * k + side * 150 * k
            def Y(k, top): return (110 if top else 640) + (vy - (110 if top else 640)) * k * (0.75 if top else 0.4)
            x0, x1 = X(k0), X(k1)
            s += f'<path d="M{x0} {Y(k0, 1)} L{x1} {Y(k1, 1)} L{x1} {Y(k1, 0)} L{x0} {Y(k0, 0)} Z" fill="#9aa3ad" stroke="{INK}" stroke-width="6" opacity="0.95"/>'
    end = (vx - 150, vy - 170, vx + 150, vy + 140)
    if view == "front":
        s += f'<rect x="{end[0]}" y="{end[1]}" width="300" height="200" fill="#a7afb8" stroke="{INK}" stroke-width="8"/>'
        s += f'<rect x="{end[0]}" y="{end[1] + 200}" width="300" height="110" fill="#2a2a2e" stroke="{INK}" stroke-width="6"/>'
        s += f'<rect x="{vx - 50}" y="{end[1] - 6}" width="100" height="34" rx="8" fill="#3a3a40" stroke="{INK}" stroke-width="5"/>'
    else:
        s += f'<rect x="{end[0]}" y="{end[1]}" width="300" height="180" fill="#9aa3ad" stroke="{INK}" stroke-width="8"/>'
        s += f'<rect x="{end[0] - 30}" y="{end[1] + 180}" width="360" height="130" rx="14" fill="{seat_c}" stroke="{INK}" stroke-width="6"/>'
    # filas de sillas (respaldo)
    rows = [(0.15, 1.0), (0.38, 0.72), (0.58, 0.52), (0.74, 0.38)]
    seats = ""
    for k, sc in reversed(rows):
        y = 1300 + (vy + 140 - 1300) * k
        for side in (-1, 1):
            xc = vx + side * (300 * sc + 70 * sc)
            w, h = 360 * sc, 260 * sc
            seats += f'<rect x="{xc - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="{30 * sc}" fill="{seat_c}" stroke="{INK}" stroke-width="{7 * sc + 2}"/>'
    lights = "".join(f'<rect x="{vx - 40 + (1 - k) * 0}" y="{60 + k * 300}" width="{80 * (1 - k * 0.6)}" height="10" fill="{"#fff3c4" if light == "warm" else "#cfe0ff" if light == "cold" else "#ff6a5a"}"/>' for k in (0, 0.3, 0.55, 0.75))
    return svg_img(s + lights, BW, BH), svg_img(seats, BW, BH), rows

def fog_layer(alpha=150, seed=1):
    random.seed(seed); im = Image.new("RGBA", (BW, BH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(40):
        x, y, r = random.uniform(-100, BW + 100), random.uniform(0, BH), random.uniform(80, 220)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(210, 215, 222, random.randint(20, 50)))
    return im.filter(ImageFilter.GaussianBlur(30))

BUS = {(v, l): bus(v, l) for v in ("front", "back") for l in ("warm", "cold", "red")}
def bus_img(view, light, people=None):
    key = ("busimg", view, light, bool(people))
    def mk():
        back, seats, rows = BUS[(view, light)]
        im = back.copy()
        if people: people(im, rows)
        im.alpha_composite(seats); return im
    return cached(key, mk)

def kids_front(im, rows):
    vx, vy = 432, 640
    random.seed(3); i = 0
    for k, sc in reversed(rows):
        y = 1300 + (vy + 140 - 1300) * k
        for side in (-1, 1):
            if random.random() < 0.8:
                xc = vx + side * (300 * sc + 70 * sc) + random.uniform(-40, 40) * sc
                cfg = OTHERS[i % len(OTHERS)]; i += 1
                paste_c(im, person_sprite(("o", i % 6), cfg, "c", "o", round(0.42 * sc, 3), 0, 0), xc, y - 300 * sc, s=0.42 * sc)

def blurbg(view, light):
    return cached(("blur", view, light), lambda: blurred(bus_img(view, light, kids_front if view == "front" else None), 11, 0.6))

def seat_front(im, sc=1.0, y=1250):
    im.alpha_composite(sprite(("seatf",), f'<rect x="20" y="20" width="824" height="320" rx="60" fill="#2f4f7a" stroke="{INK}" stroke-width="10"/><rect x="60" y="60" width="744" height="40" rx="20" fill="#3d5f8e"/>', 864, 360, 1.0), (0, y))

def medium(name, view, light, tt, keys, mouth_idle="c", eyes=None, look=0.0, brows=0, s=2.0, y=700, x=BW / 2, talk="o"):
    im = blurbg(view, light).copy()
    tk = S.talking(keys, tt)
    e = eyes or ("c" if blink(tt, hash(name) % 5) else "o")
    paste_c(im, who(name, talk if tk else mouth_idle, e, s, look, brows), x, y, s=s)
    seat_front(im)
    return im

# ---------------------------------------------------------------- escenas
class Titulo(Scene):
    cam = (1.0, 1.08, (BW / 2, 768), (BW / 2, 740))
    def frame(self, tt):
        im = bus_img("front", "warm", kids_front).copy()
        a = min(1, (tt - self.st - 0.2) / 0.5)
        if a > 0: label(im, "PARTE 1", 300, 90, (255, 255, 255), (15, 18, 30, 210), a)
        return im

class KevinCel(Scene):
    cam = (1.0, 1.08, (BW / 2, 780), (BW / 2, 760))
    def frame(self, tt):
        im = medium("kevin", "front", "warm", tt, self.keys, "c", look=0.6)
        ph = cached(("ph_k",), lambda: self.phone())
        im.alpha_composite(ph, (520, 830 + int(10 * math.sin(tt * 3))))
        return im
    def phone(self):
        p = Image.new("RGBA", (220, 400)); d = ImageDraw.Draw(p)
        d.rounded_rectangle((0, 0, 219, 399), 30, fill=(20, 22, 28), outline=(27, 33, 48), width=6)
        d.rounded_rectangle((12, 12, 207, 387), 22, fill=(225, 230, 236))
        d.text((110, 150), "Sin\nseñal", font=font(40), fill=(60, 60, 70), anchor="mm", align="center")
        d.line((70, 260, 150, 260), fill=(150, 150, 160), width=6)
        return p

class SofiVentana(Scene):
    cam = (1.0, 1.1, (BW / 2, 780), (560, 760))
    def frame(self, tt):
        im = blurbg("front", "warm").copy()
        # ventana grande con niebla que se pega al vidrio
        win = Image.new("RGBA", (BW, BH)); d = ImageDraw.Draw(win)
        d.rounded_rectangle((430, 260, 830, 900), 30, fill=(20, 26, 34, 255), outline=(27, 33, 48), width=10)
        im.alpha_composite(win)
        fog = cached(("fog", 1), lambda: fog_layer(140, 1))
        k = self.k(tt)
        crop = fog.crop((0, int(200 * (1 - k)), BW, int(200 * (1 - k)) + 640)).resize((400, 640))
        mask = Image.new("L", (400, 640), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 399, 639), 30, fill=int(255 * (0.5 + 0.5 * k)))
        fogw = Image.new("RGBA", (400, 640), (200, 206, 214, 255)); fogw.putalpha(ImageChops.multiply(mask, crop.getchannel("A").point(lambda v: min(255, v * 4))))
        im.alpha_composite(fogw, (430, 260))
        tk = S.talking(self.keys, tt)
        paste_c(im, who("sofi", "o" if tk else "c", "c" if blink(tt, 1) else "o", 1.9, 0.9), 250, 720, s=1.9)
        seat_front(im)
        return im

class Retrovisor(Scene):
    cam = (1.0, 1.12, (BW / 2, 700), (BW / 2, 680))
    def setup(self):
        self.bg = blurred(bus_img("front", "warm", kids_front), 14, 0.45)
    def frame(self, tt):
        im = self.bg.copy()
        m = Image.new("RGBA", (700, 300)); d = ImageDraw.Draw(m)
        d.rounded_rectangle((0, 0, 699, 299), 60, fill=(30, 32, 38), outline=(27, 33, 48), width=10)
        d.rounded_rectangle((22, 22, 677, 277), 46, fill=(150, 140, 120))
        face = who("hernando", "c", "h" if not blink(tt) else "c", 2.6, 0.0, -3)
        f2 = Image.new("RGBA", (700, 300)); f2.alpha_composite(face, (int(350 - 150 * 2.6), int(150 - 170 * 2.6 + 30)))
        mk = Image.new("L", (700, 300), 0); ImageDraw.Draw(mk).rounded_rectangle((22, 22, 677, 277), 46, fill=255)
        m.paste(f2, (0, 0), ImageChops.multiply(mk, f2.getchannel("A")))
        im.alpha_composite(m, (82, 420))
        im.alpha_composite(sprite(("brazoret",), f'<rect x="0" y="0" width="30" height="140" fill="#2a2a30" stroke="{INK}" stroke-width="6"/>', 30, 140, 1.0), (417, 290))
        return im

class JuanesVentana(Scene):
    cam = (1.0, 1.1, (BW / 2, 760), (BW / 2, 760))
    def frame(self, tt):
        im = blurbg("back", "warm").copy()
        d = ImageDraw.Draw(im)
        # ventana de la última fila y la silla vacía al lado de Juanes (pista sembrada)
        closed = tt >= S.start("h2") + 0.6
        d.rounded_rectangle((40, 240, 824, 760), 24, fill=(18, 22, 30), outline=(27, 33, 48), width=10)
        gap = 0 if closed else 120 + 20 * math.sin(tt * 9)
        d.rectangle((60, 260, 60 + gap, 740), fill=(120, 128, 138))
        d.line((420, 240, 420, 760), fill=(27, 33, 48), width=10)
        im.alpha_composite(cached(("fogwin",), lambda: fog_layer(120, 4).crop((0, 400, BW, 920))), (0, 240))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 860, BW, 1320), 40, fill=(47, 79, 122), outline=(27, 33, 48), width=10)
        tk = S.talking(["j1"], tt)
        strain = 0 if closed else 10 * math.sin(tt * 12)
        paste_c(im, who("juanes", "o" if tk else ("f" if not closed else "c"), "c" if tk else "o", 1.6, -0.8, 2 if not closed else 0), 230 + strain, 650, s=1.6)
        # silla vacía, nadie
        d.rounded_rectangle((470, 520, 790, 900), 40, fill=(52, 86, 130), outline=(27, 33, 48), width=8)
        return im

class Techo(Scene):
    cam = (1.0, 1.0, (BW / 2, 768), (BW / 2, 768))
    def frame(self, tt):
        im = bus_img("front", "warm", kids_front).copy()
        hit = [t for t in T_KNOCKS if t <= tt < t + 0.12]
        if hit: im.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, 120)))
        return im
    def camera(self, tt):
        sh = sum(6 * math.sin(tt * 80) for t in T_KNOCKS if t <= tt < t + 0.2)
        return 1.05, (BW / 2, 700 + sh - 40 * self.k(tt))

class ProfePie(Scene):
    cam = (1.0, 1.08, (BW / 2, 760), (BW / 2, 740))
    def frame(self, tt): return medium("profe", "front", "warm", tt, self.keys, "c", look=0.0, s=2.0)

# conteo: cabezas desde la fila del medio hasta la última
COUNT_POS = [(175, 875, 0.55), (640, 815, 0.45), (300, 770, 0.36)]
JUANES_XY = (385, 640); EMPTY = (500, 650)
class Conteo(Scene):
    cam = (1.0, 1.12, (BW / 2, 820), (BW / 2, 760))
    def setup(self):
        back, seats, rows = BUS[("back", "warm")]
        im = back.copy()
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((300, 600, 564, 700), 16, fill=(60, 96, 140), outline=(27, 33, 48), width=5)
        paste_c(im, who("juanes", "c", "o", 0.4, 0.6), *JUANES_XY, s=0.4)
        for i, (x, y, sc) in enumerate(COUNT_POS):
            paste_c(im, person_sprite(("o", i), OTHERS[i], "c", "o", sc), x, y, s=sc)
        im.alpha_composite(seats)
        self.bg = im
        ws = ["Veintiocho", "veintinueve", "treinta", "uno"]
        self.tn = [S.word("p2", w) for w in ws]
    def frame(self, tt):
        im = self.bg.copy(); d = ImageDraw.Draw(im); f = font(54)
        pos = [(x, y - 150 * sc) for x, y, sc in COUNT_POS] + [(JUANES_XY[0], JUANES_XY[1] - 70), (EMPTY[0], EMPTY[1] - 70)]
        items = list(zip(pos, (28, 29, 30, 31, 32), self.tn + [R_32]))
        for (x, y), n, t0 in items:
            if tt >= t0:
                col = (255, 255, 255) if n != 32 else (255, 70, 60)
                d.text((x, y), str(n), font=font(54 if y > 700 else 44), fill=col, anchor="mm", stroke_width=7, stroke_fill=(20, 20, 30))
        # la mano de la profe señala cada número
        tgt = [p for p, n, t0 in items if tt >= t0]
        hx, hy = (tgt[-1] if tgt else (BW / 2, 1100)); hy += 150
        hand = sprite(("dedo",), f'<g stroke="{INK}" stroke-width="8" stroke-linejoin="round"><path d="M40 420 L60 180 Q62 120 95 118 Q128 120 130 180 L132 250 Q200 230 210 290 L200 420 Z" fill="#c98e6a"/><path d="M95 118 L95 30 Q95 0 120 0 Q145 0 145 30 L140 200" fill="#c98e6a"/></g>', 220, 430, 0.8)
        im.alpha_composite(hand, (int(hx - 95), int(max(hy + 60, 980))))
        return im
    def camera(self, tt):
        if tt < R_32 - 0.6: return 1.0 + 0.06 * self.k(tt, self.st, R_32 - 0.6), (BW / 2, 820)
        if tt < R_32: return 1.06, (BW / 2, 820)
        return 1.9, (450, 660)

class KevinNadie(Scene):
    cam = (1.0, 1.1, (BW / 2, 780), (BW / 2, 750))
    def frame(self, tt): return medium("kevin", "back", "warm", tt, self.keys, "f", eyes="w" if not S.talking(self.keys, tt) else "o", look=-0.7, brows=-2)

class ProfeBaja(Scene):
    cam = (1.0, 1.15, (BW / 2, 760), (BW / 2, 700))
    def frame(self, tt):
        im = medium("profe", "back", "warm", tt, self.keys, "f", eyes="o", brows=-2, s=2.0)
        k = self.k(tt)
        im.alpha_composite(sprite(("brazoP",), f'<g stroke="{INK}" stroke-width="9"><rect x="0" y="0" width="90" height="360" rx="40" fill="#5a6e8a"/><circle cx="45" cy="0" r="48" fill="#c98e6a"/></g>', 100, 380, 1.0), (640, int(560 + 420 * k)))
        return im

class Parabrisas(Scene):
    cam = (1.0, 1.1, (BW / 2, 760), (BW / 2, 740))
    def setup(self):
        s = f'<rect width="{BW}" height="{BH}" fill="#14171c"/>'
        s += f'<path d="M-200 1536 L380 760 L484 760 L1064 1536 Z" fill="#2c2c30"/>'
        s += f'<path d="M422 1536 L428 760 L436 760 L442 1536" fill="#d9d2a0" opacity="0.6"/>'
        self.road = svg_img(s, BW, BH)
        self.frame_ = svg_img(f'<path fill-rule="evenodd" d="M0 0 H{BW} V{BH} H0 Z M60 300 Q432 240 804 300 L780 1000 Q432 1040 84 1000 Z" fill="#2a2a30" stroke="{INK}" stroke-width="10"/>'
                              f'<rect x="0" y="1060" width="{BW}" height="480" fill="#1c1c22"/><circle cx="432" cy="1400" r="240" fill="none" stroke="#3a3a44" stroke-width="40"/>', BW, BH)
        self.fog = fog_layer(150, 7)
    def sign(self):
        s = f'<g stroke="{INK}" stroke-width="8"><rect x="-6" y="120" width="12" height="260" fill="#6b5a4a"/><rect x="-120" y="0" width="240" height="140" rx="10" fill="#b8892e"/>'
        s += '<path d="M-60 110 Q-60 40 0 40 Q60 40 60 -10" fill="none" stroke="#1b2130" stroke-width="18"/></g>'
        s += '<circle cx="-70" cy="30" r="14" fill="#7a3e1a" opacity="0.8"/><circle cx="80" cy="100" r="18" fill="#7a3e1a" opacity="0.8"/>'
        return sprite(("valla",), g(s, 130, 10), 260, 400, 1.0)
    def frame(self, tt):
        im = self.road.copy()
        # la misma valla oxidada pasa justo cuando dice "curva"
        k = (tt - (R_CURVA - 0.9)) / 1.6
        if 0 <= k <= 1:
            sc = 0.3 + 2.2 * k ** 2
            sp = self.sign().resize((int(260 * sc), int(400 * sc)))
            im.alpha_composite(sp, (int(560 + 380 * k ** 2 - 130 * sc), int(700 - 120 * sc)))
        im.alpha_composite(self.fog)
        hl = radial((BW, BH), (432, 820), 380, (230, 225, 190), 70); im.alpha_composite(hl)
        im.alpha_composite(self.frame_)
        return im

class Cuarenta(Scene):
    cam = (1.0, 1.06, (BW / 2, 768), (BW / 2, 768))
    def frame(self, tt):
        im = blurbg("front", "cold").copy()
        a = min(1, (tt - self.st) / 0.4)
        label(im, "40 MINUTOS DESPUÉS", 768, 64, (255, 255, 255), (15, 18, 30, 220), a)
        return im

class KevinBajando(Scene):
    cam = (1.0, 1.08, (BW / 2, 780), (BW / 2, 760))
    def frame(self, tt): return medium("kevin", "front", "cold", tt, self.keys, "f", eyes="h", look=0.3)

class SofiHora(Scene):
    cam = (1.0, 1.08, (BW / 2, 780), (BW / 2, 760))
    def frame(self, tt): return medium("sofi", "front", "cold", tt, self.keys, "f", eyes="h", look=-0.3)

class CelMama(Scene):
    cam = (1.0, 1.12, (BW / 2, 800), (BW / 2, 760))
    def setup(self):
        self.p0 = self.phone("pre"); self.p1 = self.phone(False); self.p2 = self.phone(True)
        self.t_ll = S.word("k4", "llamada")
    def phone(self, msg):
        ph = Image.new("RGBA", (460, 880)); d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, 459, 879), 50, fill=(20, 22, 28), outline=(27, 33, 48), width=8)
        d.rounded_rectangle((18, 18, 441, 861), 38, fill=(232, 234, 238))
        d.text((230, 70), "8:47 p. m.", font=font(26), fill=(70, 70, 80), anchor="mm")
        d.ellipse((165, 160, 295, 290), fill=(150, 120, 170)); d.text((230, 225), "M", font=font(60), fill="white", anchor="mm")
        d.text((230, 330), "Mamá", font=font(44), fill=(30, 30, 40), anchor="mm")
        if msg != "pre": d.text((230, 385), "Llamada fallida", font=font(30), fill=(200, 60, 50), anchor="mm")
        if msg is True:
            d.rounded_rectangle((36, 470, 424, 800), 24, fill="white", outline=(200, 200, 210), width=3)
            d.text((60, 490), "Mamá", font=font(28), fill=(40, 120, 90))
            txt = "¿Por qué no contestas? El colegio dice que el bus nunca salió del parque"
            lines, cur = [], ""
            for w in txt.split():
                if font(30).getlength(cur + " " + w) > 340: lines.append(cur); cur = w
                else: cur = (cur + " " + w).strip()
            lines.append(cur)
            for i, l in enumerate(lines): d.text((60, 535 + i * 40), l, font=font(30), fill=(30, 30, 30))
        return ph
    def frame(self, tt):
        im = blurbg("front", "cold").copy()
        ph = self.p2 if tt >= R_MENSAJE - 0.1 else (self.p1 if tt >= self.t_ll - 0.1 else self.p0)
        sh = 8 * math.sin(tt * 90) if R_MENSAJE - 0.4 <= tt < R_MENSAJE + 0.1 else 0
        im.alpha_composite(ph.rotate(-3, expand=True, resample=Image.BICUBIC), (int(BW / 2 - 240 + sh), 340))
        return im
    def camera(self, tt):
        if tt < R_MENSAJE: return 1.0 + 0.05 * self.k(tt, self.st, R_MENSAJE), (BW / 2, 800)
        return 1.35 + 0.1 * self.k(tt, R_MENSAJE, self.en), (BW / 2, 1000)

class SofiNunca(Scene):
    cam = (1.0, 1.2, (BW / 2, 780), (BW / 2, 720))
    def frame(self, tt): return medium("sofi", "front", "cold", tt, self.keys, "o", eyes="w", look=0.0, brows=2)

class Risita(Scene):
    cam = (1.0, 1.25, (BW / 2, 760), (BW / 2 + 60, 700))
    def frame(self, tt):
        im = blurbg("back", "cold").copy()
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((470, 520, 790, 900), 40, fill=(52, 86, 130), outline=(27, 33, 48), width=8)
        tk = S.talking(self.keys, tt)
        paste_c(im, who("juanes", "s" if not tk else "o", "h", 1.6, 1.0), 300, 650, s=1.6)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 960, BW, 1400), 40, fill=(47, 79, 122), outline=(27, 33, 48), width=10)
        return im

class SofiPregunta(Scene):
    cam = (1.0, 1.1, (BW / 2, 780), (BW / 2, 760))
    def frame(self, tt): return medium("sofi", "back", "cold", tt, self.keys, "f", eyes="o", look=-0.5, brows=2)

class JuanesNuevo(Scene):
    cam = (1.0, 1.2, (BW / 2, 760), (BW / 2, 720))
    def frame(self, tt):
        im = blurbg("back", "cold").copy()
        d = ImageDraw.Draw(im)
        # la ventana empañada junto a la silla vacía: aparece una mano pequeña en "contó"
        d.rounded_rectangle((470, 200, 840, 500), 20, fill=(150, 158, 168), outline=(27, 33, 48), width=8)
        if tt >= R_CONTO:
            a = min(1, (tt - R_CONTO) / 0.4)
            hp = cached(("mano_niebla",), lambda: handprint(0.8))
            hp2 = hp.copy(); hp2.putalpha(hp.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(hp2, (590, 250))
        d.rounded_rectangle((470, 520, 790, 900), 40, fill=(52, 86, 130), outline=(27, 33, 48), width=8)
        tk = S.talking(self.keys, tt)
        paste_c(im, who("juanes", "o" if tk else "s", "o", 1.7, 1.0), 280, 640, s=1.7)
        # señala la silla vacía
        d = ImageDraw.Draw(im)
        d.line((380, 900, 520, 760), fill=(27, 33, 48), width=44); d.line((380, 900, 520, 760), fill=(36, 54, 90), width=30)
        d.ellipse((500, 730, 552, 782), fill=(214, 160, 122), outline=(27, 33, 48), width=5)
        d.rounded_rectangle((0, 960, BW, 1400), 40, fill=(47, 79, 122), outline=(27, 33, 48), width=10)
        return im

def handprint(s=1.0):
    im = Image.new("RGBA", (int(160 * s), int(200 * s))); d = ImageDraw.Draw(im)
    col = (40, 46, 56, 200)
    d.ellipse((30 * s, 80 * s, 130 * s, 180 * s), fill=col)
    for i, (x, l) in enumerate(((28, 60), (55, 80), (82, 84), (108, 72))):
        d.rounded_rectangle((x * s, (80 - l) * s, (x + 20) * s, 110 * s), 10 * s, fill=col)
    d.rounded_rectangle((0, 110 * s, 34 * s, 130 * s), 10 * s, fill=col)
    return im.filter(ImageFilter.GaussianBlur(2.5))

class Frenazo(Scene):
    def setup(self):
        self.base = bus_img("front", "red", kids_front)
    def frame(self, tt):
        im = self.base.copy()
        d = ImageDraw.Draw(im)
        # la puerta de adelante se abre sola y entra la niebla
        k = min(1, max(0, (tt - R_DOOR) / 0.8))
        x0 = 600; w = 120
        d.rectangle((x0, 470, x0 + w, 780), fill=(25, 25, 30))
        d.rectangle((x0, 470, x0 + w * (1 - k), 780), fill=(130, 110, 112), outline=(27, 33, 48), width=5)
        if k > 0:
            fg = cached(("fogdoor",), lambda: fog_layer(160, 9))
            a = fg.copy(); a.putalpha(a.getchannel("A").point(lambda v: int(v * k * 1.4)))
            im.alpha_composite(a)
        lamp = (tt * 3) % 1 < 0.5
        if lamp: im = add_glow(im, cached(("lampR",), lambda: glow_layer([(432, 470, 22, (255, 40, 30))], radius=20)))
        return im
    def camera(self, tt):
        if tt < R_FRENO: return 1.0, (BW / 2, 768)
        k = min(1, (tt - R_FRENO) / 0.5)
        return 1.0 + 0.3 * k, (BW / 2 + 60 * k, 700)

class HernandoGrita(Scene):
    cam = (1.0, 1.1, (BW / 2, 760), (BW / 2, 720))
    def frame(self, tt):
        im = blurbg("front", "red").copy()
        tk = S.talking(self.keys, tt)
        paste_c(im, who("hernando", "w" if tk else "o", "w", 2.1, -0.4, 3), BW / 2, 700, s=2.1)
        im.alpha_composite(sprite(("volante",), f'<circle cx="432" cy="320" r="300" fill="none" stroke="#3a3a44" stroke-width="44"/><circle cx="432" cy="320" r="300" fill="none" stroke="{INK}" stroke-width="6"/>', BW, 640, 1.0), (0, 1080))
        return im

class TuVentana(Scene):
    cam = (1.0, 1.0, (BW / 2, 768), (BW / 2, 768))
    def setup(self):
        s = f'<rect width="{BW}" height="{BH}" fill="#3a2c30"/><rect x="70" y="180" width="724" height="980" rx="40" fill="#8e8f96" stroke="{INK}" stroke-width="14"/>'
        self.bg = svg_img(s, BW, BH)
        self.bg.alpha_composite(cached(("fogY",), lambda: fog_layer(170, 12)))
        self.hp = handprint(1.2)
    def frame(self, tt):
        im = self.bg.copy()
        for i, (t0, (x, y)) in enumerate(zip(W_KNOCKS, ((210, 420), (470, 640), (330, 820)))):
            if tt >= t0: im.alpha_composite(self.hp, (x, y))
        im.alpha_composite(Image.new("RGBA", im.size, (90, 0, 0, 50)))
        return im
    def camera(self, tt):
        sh = sum(7 * math.sin(tt * 80) for t in W_KNOCKS if t <= tt < t + 0.2)
        return 1.0 + 0.04 * self.k(tt), (BW / 2 + sh, 740)

class JuanesFinal(Scene):
    cam = (1.0, 1.3, (BW / 2, 760), (BW / 2, 690))
    def frame(self, tt):
        im = blurbg("back", "red").copy()
        tk = S.talking(self.keys, tt)
        paste_c(im, who("juanes", "o" if tk else "s", "o", 2.3, 0.0), BW / 2, 720, s=2.3)
        return im

class Cierre(Scene):
    def setup(self):
        self.bg = blurred(bus_img("back", "red"), 14, 0.4)
    def frame(self, tt):
        im = self.bg.copy(); d = ImageDraw.Draw(im)
        d.text((BW / 2, 520), "¿Quién se baja\ncon él?", font=font(92), fill="white", anchor="mm", align="center", stroke_width=8, stroke_fill=(20, 20, 30))
        if tt >= self.st + 0.8:
            d.rounded_rectangle((170, 760, BW - 170, 860), 50, fill=(242, 194, 48))
            d.text((BW / 2, 810), "Comenta", font=font(58), fill=(27, 33, 48), anchor="mm")
        if tt >= self.st + 1.6:
            label(im, "PARTE 2 MAÑANA", 1000, 56, (255, 255, 255), (15, 18, 30, 220))
        return im

CLASSES = dict(titulo=Titulo, kevin_cel=KevinCel, sofi_ventana=SofiVentana, retrovisor=Retrovisor, juanes_ventana=JuanesVentana, techo=Techo,
               profe_pie=ProfePie, conteo=Conteo, kevin_nadie=KevinNadie, profe_baja=ProfeBaja, parabrisas=Parabrisas, cuarenta=Cuarenta,
               kevin_bajando=KevinBajando, sofi_hora=SofiHora, cel_mama=CelMama, sofi_nunca=SofiNunca, risita=Risita, sofi_pregunta=SofiPregunta,
               juanes_nuevo=JuanesNuevo, frenazo=Frenazo, hernando_grita=HernandoGrita, tu_ventana=TuVentana, juanes_final=JuanesFinal, cierre=Cierre)
SCENES = [CLASSES[s](S, s, st, en, items) for s, st, en, items in S.timeline]

TENS = dict(titulo=1, kevin_cel=1, sofi_ventana=2, retrovisor=2, juanes_ventana=2, techo=3, profe_pie=3, conteo=4, kevin_nadie=4, profe_baja=4,
            parabrisas=4, cuarenta=4, kevin_bajando=3, sofi_hora=4, cel_mama=4, sofi_nunca=4, risita=4, sofi_pregunta=4, juanes_nuevo=5,
            frenazo=5, hernando_grita=5, tu_ventana=5, juanes_final=5, cierre=3)
for k, v in TENS.items():
    if TENSION[v]: motor.TINTS[k] = TENSION[v]

# ---------------------------------------------------------------- música por momentos y efectos
def build_audio():
    M = Music(S.total)
    # 1) carretera de noche con niebla: viento y campana lejana
    M.section("viento", 0.0, 0.0, T_KNOCKS[0] - 0.5, fade_in=1.0, fade_out=0.4)
    # 2) silencio: tres golpes en el techo. 3) la profe cuenta: latidos
    M.section("pulso", 8.0, S.start("p1"), R_32 - 0.5, fade_in=1.5, fade_out=0.3)
    # 4) "treinta y dos": golpe de la pista principal, que sigue hasta "40 minutos después"
    M.section("cuatro", 25.9, R_32, R_CARD + 0.3, loop=(30.0, 48.5), fade_out=0.3)
    # 5) 40 minutos después: el golpe del pulso cae en la tarjeta y sigue el latido rápido
    M.section("pulso", 58.0, R_CARD, S.start("j0") + 0.2, fade_in=0.0, fade_out=1.0)
    # 6) Juanes habla con el puesto vacío: cajita de música
    M.section("cajita", 45.0, S.start("j0") - 0.3, R_FRENO - 0.2, fade_in=0.8, fade_out=0.2)
    # 7) frenazo: silencio; entra el viento por la puerta
    M.section("viento", 40.0, R_DOOR, S.scene("tu_ventana")[1] + 0.4, fade_in=0.8, fade_out=0.6, gain=0.8)
    # 8) los golpes en tu ventana sobre la subida, que estalla cuando Juanes te mira
    c0 = R_J4 - (59.0 - 55.6)
    M.section("cuatro", 55.6, c0, S.total, loop=(60.0, 77.5), fade_out=2.5)
    X = Mix(S, M, duck=0.6, duck_after=R_32, duck2=0.45)
    X.place(engine(S.total), 0, 0.05)
    for t in T_KNOCKS: X.place(knock(), t, 0.5)
    for t in W_KNOCKS: X.place(knock(), t, 0.55)
    X.place(click(), S.start("h2") + 0.6, 0.9); X.place(boom(70, 0.4), S.start("h2") + 0.6, 0.5)
    X.place(boom(46, 2.4), R_32, 0.7)
    X.place(buzz(), R_MENSAJE - 0.4, 0.25)
    X.place(brake(), R_FRENO, 0.9); X.place(boom(44, 2.0), R_FRENO, 0.6)
    X.place(door_hiss(), R_DOOR, 0.6)
    X.place(boom(40, 3.0), R_J4, 0.6)
    return X.write(os.path.join(D, "mezcla.wav"))

COLORS = {"profe": (170, 215, 255), "hernando": (255, 200, 140), "kevin": (255, 211, 77), "sofi": (255, 160, 200), "juanes": (170, 255, 170)}
NAMES = {"profe": "PROFE PATRICIA", "hernando": "DON HERNANDO", "kevin": "KEVIN", "sofi": "SOFI", "juanes": "JUANES"}
def tag(tt):
    for k, (t0, ws, aud) in S.items.items():
        if t0 <= tt < t0 + len(aud) / SR + 0.3: return NAMES[S.lines[k][0]]
    return None
CAPS = make_caps(S, COLORS)
HITS = [(R_32, 0.5, 14, (255, 255, 255)), (R_FRENO, 0.6, 18, (255, 40, 30)), (W_KNOCKS[2], 0.4, 12, (255, 40, 30)), (R_J4, 0.7, 22, (255, 40, 30))]

if __name__ == "__main__":
    run(S, SCENES, CAPS, HITS, build_audio, os.path.join(D, "la-excursion.mp4"), tag)
