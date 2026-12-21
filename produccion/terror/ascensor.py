# "El ascensor": terror interactivo 2D.
import math, os, random
from motor import *

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ascensor")
SHOTS = [
    ("llegada", [("n1", 0.6)], 0.9),
    ("citofono1", [("c1", 0.3)], 0.8),
    ("porteria", [("n2", 0.4)], 0.4),
    ("panel7", [("n3", 0.2)], 0.4),
    ("pantalla", [("n4", 0.3)], 0.5),
    ("mateo_risa", [("mt1", 0.2)], 0.5),
    ("pasillo", [("n5", 0.4)], 0.4),
    ("gloria_lejos", [("n6", 0.3)], 1.6),
    ("gloria_cerca", [("g1", 0.2)], 0.7),
    ("tapar", [("n7", 0.3)], 0.6),
    ("foto", [("n8", 1.0)], 1.5),
    ("mateo_quieto", [("n9", 0.4)], 0.6),
    ("citofono2", [("c2", 0.4)], 0.4),
    ("mateo_brazo", [("mt2", 0.3)], 0.4),
    ("espejo", [("n10", 0.4)], 1.4),
    ("pie", [("n11", 0.3)], 0.3),
    ("gloria2", [("g2", 0.2)], 1.0),
    ("final", [("n12", 0.6), ("n13", 0.6)], 1.6),
]
CITO = "highpass=f=450,lowpass=f=3000,acrusher=bits=10:mix=0.25,volume=2.4,alimiter=limit=0.9"
S = Story(D, SHOTS, filters={"c1": CITO, "c2": CITO})

R_CERO1 = S.word("n1", "cero")
R_MIN = S.word("n4", "minutos")
R_BAJAR = S.word("n4", "bajar")
R_GLORIA = S.word("n6", "doña")
R_SOLO = S.word("n8", "Solo")
R_SIETE = S.word("n10", "siete")
R_CERO2 = S.word("n10", "cero")
R_PIE = S.word("n11", "pie")
R_TREINTA = S.word("n11", "treinta")
R_G2 = S.start("g2")
R_A, R_B, R_COMENTA = S.word("n12", "A"), S.word("n12", "B"), S.word("n13", "Comenta")
RATE = 90 / (R_TREINTA - R_MIN)
def T(tt): return 120 - RATE * max(0, tt - R_MIN)
print("reloj en la palabra cero del celador:", round(T(S.word("c2", "cero")), 1))
print("revelaciones", [round(x, 2) for x in (R_CERO1, R_GLORIA, R_SOLO, R_CERO2, R_G2)])

MATEO = dict(skin="#c98e6a", hair="short", hair_color="#2a1d17", shirt="#34507a", collar="#d0d0d0")
CAP = f'<g stroke="{INK}" stroke-width="7" stroke-linejoin="round"><path d="M-96 -18 Q-96 -112 0 -114 Q96 -112 96 -18 Q50 -44 0 -44 Q-50 -44 -96 -18 Z" fill="#3f6e5a"/><path d="M20 -36 Q90 -48 150 -22 Q90 -8 20 -22 Z" fill="#2f5545"/></g>'
GLORIA = dict(skin="#c48a64", hair="bun", hair_color="#bfc0c8", shirt="#d98fa8", collar="#f3d0dc", old=True)
ROLLERS = f'<g stroke="{INK}" stroke-width="5">' + "".join(f'<rect x="{x - 16}" y="-120" width="32" height="44" rx="10" fill="#7ab0d9"/>' for x in (-50, 0, 50)) + "</g>"

def mateo(mouth="c", eyes="o", s=1.0, look=0.0, brows=0): return person_sprite("mateo", MATEO, mouth, eyes, s, look, brows, CAP)
ARMS = f'<g stroke="{INK}" stroke-width="7"><rect x="-150" y="130" width="40" height="190" rx="18" fill="#d98fa8"/><rect x="110" y="130" width="40" height="190" rx="18" fill="#d98fa8"/></g>'
def gloria(mouth="s", eyes="w", s=1.0, dark=0.0):
    def mk():
        spr = person_sprite("gloria", GLORIA, mouth, eyes, s, 0, 0, ROLLERS)
        arms = sprite(("brazosG",), g(ARMS, 150, 170), 300, 520, s)
        out = Image.new("RGBA", spr.size); out.alpha_composite(arms); out.alpha_composite(spr)
        out = out.rotate(7, resample=Image.BICUBIC, center=(150 * s, 170 * s))
        if dark:
            sh = Image.new("RGBA", out.size, (8, 10, 16, 0)); a = out.getchannel("A").point(lambda v: int(v * dark))
            sh.putalpha(a); out.alpha_composite(sh)
        return out
    return cached(("gl", mouth, eyes, round(s, 3), dark), mk)

STEEL = "#7d848e"
def steel_wall(c1=STEEL, c2="#737a84"):
    s = f'<rect width="{BW}" height="{BH}" fill="{c1}"/>'
    for x in range(0, BW, 144): s += f'<rect x="{x}" width="72" height="{BH}" fill="{c2}"/><line x1="{x}" y1="0" x2="{x}" y2="{BH}" stroke="#5d636b" stroke-width="4"/>'
    return s

DX0, DX1, DY0, DY1 = 252, 612, 360, 1290
def corridor(lit=True):
    vx, vy = 432, 760
    far = (392, 690, 472, 830)
    wall_c, floor_c, ceil_c = ("#5c6b5a", "#4a4036", "#3c443c") if lit else ("#1c2220", "#16130f", "#121612")
    s = f'<rect width="{BW}" height="{BH}" fill="{ceil_c}"/>'
    s += f'<path d="M{DX0} {DY1} L{far[0]} {far[3]} L{far[2]} {far[3]} L{DX1} {DY1} Z" fill="{floor_c}"/>'
    s += f'<path d="M{DX0} {DY0} L{far[0]} {far[1]} L{far[0]} {far[3]} L{DX0} {DY1} Z" fill="{wall_c}"/>'
    s += f'<path d="M{DX1} {DY0} L{far[2]} {far[1]} L{far[2]} {far[3]} L{DX1} {DY1} Z" fill="{wall_c}"/>'
    s += f'<rect x="{far[0]}" y="{far[1]}" width="{far[2] - far[0]}" height="{far[3] - far[1]}" fill="{"#2a2f2a" if lit else "#0a0c0a"}"/>'
    def lerp(a, b, k): return a + (b - a) * k
    for side in (0, 1):
        x0, xf = (DX0, far[0]) if side == 0 else (DX1, far[2])
        for i, (k0, k1) in enumerate(((0.08, 0.30), (0.42, 0.58), (0.66, 0.76))):
            xa, xb = lerp(x0, xf, k0), lerp(x0, xf, k1)
            ta, tb = lerp(DY0, far[1], k0) + (lerp(DY1, far[3], k0) - lerp(DY0, far[1], k0)) * 0.25, lerp(DY0, far[1], k1) + (lerp(DY1, far[3], k1) - lerp(DY0, far[1], k1)) * 0.25
            ba, bb = lerp(DY1, far[3], k0), lerp(DY1, far[3], k1)
            s += f'<path d="M{xa} {ta} L{xb} {tb} L{xb} {bb} L{xa} {ba} Z" fill="{"#6a4a32" if lit else "#1e1610"}" stroke="{INK}" stroke-width="4"/>'
    for k in (0.2, 0.5, 0.75):
        y = lerp(DY0, far[1], k); xl, xr = lerp(DX0, far[0], k), lerp(DX1, far[2], k)
        s += f'<rect x="{(xl + xr) / 2 - 30 * (1 - k * 0.7)}" y="{y + 4}" width="{60 * (1 - k * 0.7)}" height="8" fill="{"#e8f0d0" if lit else "#2a2a22"}"/>'
    return svg_img(s, BW, BH)
COR_LIT, COR_DARK = corridor(True), corridor(False)
# placas de las puertas (posiciones en pantalla, de cerca a lejos)
PLATES = [((DX0 + 30, 650), "710"), ((DX1 - 30, 650), "709"), ((338, 712), "708"), ((526, 712), "707"), ((370, 742), "706"), ((494, 742), "705")]

def cabin_layer():
    s = steel_wall()
    s += f'<path fill-rule="evenodd" d="M0 0 H{BW} V{BH} H0 Z M{DX0} {DY0} H{DX1} V{DY1} H{DX0} Z" fill="none"/>'
    img = svg_img(s, BW, BH)
    hole = Image.new("L", (BW, BH), 255); ImageDraw.Draw(hole).rectangle((DX0, DY0, DX1, DY1), fill=0)
    img.putalpha(hole)
    fr = svg_img(f'<rect x="{DX0 - 22}" y="{DY0 - 22}" width="{DX1 - DX0 + 44}" height="{DY1 - DY0 + 22}" fill="none" stroke="#b9bec6" stroke-width="22"/>'
                 f'<rect x="{DX0 - 34}" y="{DY0 - 34}" width="{DX1 - DX0 + 68}" height="{DY1 - DY0 + 34}" fill="none" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="372" y="200" width="120" height="84" rx="10" fill="#120707" stroke="{INK}" stroke-width="7"/>'
                 f'<rect y="{DY1}" width="{BW}" height="{BH - DY1}" fill="#3a3d42"/><line x1="0" y1="{DY1}" x2="{BW}" y2="{DY1}" stroke="{INK}" stroke-width="6"/>'
                 f'<rect x="670" y="560" width="120" height="380" rx="12" fill="#a9afb8" stroke="{INK}" stroke-width="7"/>', BW, BH)
    img.alpha_composite(fr)
    d = ImageDraw.Draw(img); f = font(30)
    for i, n in enumerate(["7", "6", "5", "4", "3", "2", "1", "0"]):
        y = 600 + i * 42
        d.ellipse((712, y - 16, 748, y + 20), fill=(60, 64, 70), outline=(27, 33, 48), width=4)
        d.text((730, y + 2), n, font=font(22), fill=(230, 230, 230), anchor="mm")
    return img
CABIN = cabin_layer()

def doors(open_k):
    w = (DX1 - DX0) / 2 * (1 - open_k)
    s = ""
    for x0 in (DX0, DX1 - w):
        s += f'<rect x="{x0}" y="{DY0}" width="{w}" height="{DY1 - DY0}" fill="#9aa1ab" stroke="{INK}" stroke-width="6"/>'
    return svg_img(s, BW, BH) if w > 1 else None

def led(im, txt, box=(372, 200, 492, 284), size=58):
    d = ImageDraw.Draw(im); cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    d.text((cx, cy), txt, font=font(size), fill=(255, 50, 40), anchor="mm")

def timer_txt(v):
    v = max(0, int(math.ceil(v))); return f"{v // 60}:{v % 60:02d}"

def cabin_view(tt, open_k=1.0, lit=False, display="0", gl=None):
    im = (COR_LIT if lit else COR_DARK).copy()
    if gl: gl(im)
    dr = doors(open_k)
    if dr: im.alpha_composite(dr)
    im.alpha_composite(CABIN)
    led(im, display)
    return im

def panel_close(lit7=False, lit0=True, press=None, tt=0):
    key = ("panel7" if press == "recuerdo" else "panel", lit7, lit0)
    def mk():
        im = svg_img(steel_wall() + f'<rect x="170" y="140" width="524" height="1260" rx="30" fill="#a9afb8" stroke="{INK}" stroke-width="10"/>', BW, BH)
        d = ImageDraw.Draw(im)
        labels = ["7", "6", "5", "4", "3", "2", "1"]
        for i, n in enumerate(labels):
            cx, cy = (330 if i % 2 == 0 else 534), 280 + (i // 2) * 210
            on = lit7 and n == "7"
            d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(255, 196, 80) if on else (64, 68, 76), outline=(27, 33, 48), width=8)
            d.text((cx, cy), n, font=font(76), fill=(40, 30, 10) if on else (235, 235, 235), anchor="mm")
        cx, cy = 534, 280 + 3 * 210
        if not lit0 and lit7 is not None and key[0] == "panel7": return im
        d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(255, 40, 30) if lit0 else (64, 68, 76), outline=(27, 33, 48), width=8)
        d.text((cx, cy), "0", font=font(76), fill=(255, 255, 255), anchor="mm")
        if lit0: im = add_glow(im, glow_layer([(cx, cy, 70, (255, 40, 30))], radius=24))
        return im
    return cached(key, mk)

HAND = '<g stroke="%s" stroke-width="8" stroke-linejoin="round"><path d="M40 420 L60 180 Q62 120 95 118 Q128 120 130 180 L132 250 Q200 230 210 290 L200 420 Z" fill="#c98e6a"/><path d="M95 118 L95 30 Q95 0 120 0 Q145 0 145 30 L140 200" fill="#c98e6a"/></g>' % INK

class Llegada(Scene):
    def camera(self, tt):
        if tt < R_CERO1: return 1.15 + 0.15 * self.k(tt, self.st, R_CERO1), (534, 900)
        return 1.0 + 0.12 * self.k(tt, R_CERO1, self.en), (BW / 2, 780)
    def frame(self, tt):
        if tt < R_CERO1:
            return panel_close(False, True)
        k = min(1, (tt - R_CERO1) / 1.3)
        return cabin_view(tt, k, False, "0")

class Citofono(Scene):
    cam = (1.0, 1.1, (BW / 2, 760), (BW / 2, 740))
    def setup(self):
        im = svg_img(steel_wall() + f'<rect x="132" y="300" width="600" height="900" rx="40" fill="#a9afb8" stroke="{INK}" stroke-width="10"/>'
                     f'<circle cx="432" cy="640" r="200" fill="#7d848e" stroke="{INK}" stroke-width="8"/>', BW, BH)
        d = ImageDraw.Draw(im)
        for r in range(30, 190, 34):
            for a in range(0, 360, int(360 / max(6, r // 6))):
                x, y = 432 + r * math.cos(math.radians(a)), 640 + r * math.sin(math.radians(a))
                d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(30, 34, 42))
        d.rounded_rectangle((242, 930, 622, 1020), 20, fill=(40, 44, 52), outline=(27, 33, 48), width=6)
        d.text((432, 975), "PORTERÍA", font=font(48), fill=(230, 230, 230), anchor="mm")
        self.bg = im
        self.anchor = None
        if self.name == "citofono2":
            self.anchor = (S.word("c2", "cero"), 45)
    def frame(self, tt):
        im = self.bg.copy()
        on = self.S.talking(self.keys, tt) or int(tt * 4) % 2 == 0
        col = (255, 60, 40) if on else (90, 30, 30)
        d = ImageDraw.Draw(im); d.ellipse((610, 1090, 660, 1140), fill=col, outline=(27, 33, 48), width=5)
        if on: im = add_glow(im, cached(("ledg",), lambda: glow_layer([(635, 1115, 25, (255, 60, 40))], radius=18)))
        if self.anchor:
            v = T(tt)
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((312, 120, 552, 240), 16, fill=(18, 7, 7), outline=(27, 33, 48), width=7)
            d.text((432, 180), timer_txt(v), font=font(80), fill=(255, 50, 40), anchor="mm")
        return im

class Porteria(Scene):
    cam = (1.0, 1.12, (BW / 2, 800), (560, 760))
    def setup(self):
        s = f'<rect width="{BW}" height="1050" fill="#4f5a6a"/>' + "".join(f'<rect x="{x}" y="0" width="6" height="1050" fill="#465060"/>' for x in range(0, BW, 96))
        s += f'<rect y="1050" width="{BW}" height="{BH - 1050}" fill="#8f8676"/>' + "".join(f'<line x1="{x}" y1="1050" x2="{x - 200}" y2="{BH}" stroke="#7a7262" stroke-width="4"/>' for x in range(-100, BW + 300, 140))
        s += f'<g stroke="{INK}" stroke-width="8" stroke-linejoin="round"><rect x="40" y="760" width="420" height="330" fill="#5a3a26"/><rect x="20" y="740" width="460" height="40" fill="#6e4a2e"/>'
        s += f'<rect x="90" y="610" width="170" height="125" fill="#1a1f28"/><rect x="280" y="610" width="150" height="125" fill="#1a1f28"/>'
        s += f'<path d="M150 760 L150 700 Q150 660 200 660 L260 660" fill="none"/></g>'
        s += f'<g stroke="{INK}" stroke-width="7"><rect x="50" y="180" width="300" height="200" fill="#2b3340"/></g>'
        self.bg = svg_img(s, BW, BH)
        d = ImageDraw.Draw(self.bg)
        for i, (x, y) in enumerate(((95, 615), (285, 615))):
            for j in range(4):
                d.rectangle((x + (j % 2) * 75 + 4, y + (j // 2) * 58 + 4, x + (j % 2) * 75 + 70, y + (j // 2) * 58 + 54), fill=(60, 70, 80) if j != 2 else (40, 46, 52))
        d.text((200, 280), "EDIFICIO\nLOS CEDROS", font=font(40), fill=(220, 200, 140), anchor="mm", align="center")
        self.bg.alpha_composite(radial((BW, BH), (300, 650), 500, (160, 200, 255), 40))
    def frame(self, tt):
        im = self.bg.copy()
        tk = self.S.talking(self.keys, tt)
        paste_c(im, mateo("s", "c" if blink(tt) else "o", 1.45, -0.6), 650, 700, s=1.45)
        a = min(1, (tt - self.st) / 0.5)
        label(im, "2:14 a. m.", 120, 58, a=a)
        return im

class Panel7(Scene):
    cam = (1.0, 1.25, (BW / 2, 800), (330, 400))
    def frame(self, tt):
        t7 = S.word("n3", "séptimo")
        im = panel_close(tt >= t7 - 0.15, False, "recuerdo").copy()
        k = min(1, max(0, (tt - (t7 - 0.8)) / 0.6))
        hand = sprite(("mano",), HAND, 220, 430, 1.0)
        im.alpha_composite(hand, (int(330 - 120 + 60 * (1 - k)), int(280 + 40 + 300 * (1 - k))))
        return im

class Pantalla(Scene):
    cam = (1.0, 1.2, (BW / 2, 700), (BW / 2, 640))
    def setup(self):
        im = svg_img(steel_wall() + f'<rect x="132" y="430" width="600" height="420" rx="30" fill="#120707" stroke="#b9bec6" stroke-width="26"/>', BW, BH)
        self.bg = im
    def frame(self, tt):
        im = self.bg.copy(); d = ImageDraw.Draw(im)
        txt = "0" if tt < R_MIN - 0.1 else timer_txt(T(tt))
        d.text((432, 640), txt, font=font(230), fill=(255, 50, 40), anchor="mm")
        im = add_glow(im, cached(("pg",), lambda: glow_layer([(432, 640, 150, (120, 10, 5))], radius=60)))
        if tt >= R_BAJAR:
            d = ImageDraw.Draw(im); d.polygon([(432, 1000), (372, 930), (492, 930)], fill=(255, 50, 40))
        return im

def back_wall():
    # pared del fondo de la cabina, con el espejo (pista sembrada desde el principio)
    im = svg_img(steel_wall() + f'<rect x="470" y="160" width="360" height="1100" rx="18" fill="#5d6873" stroke="#d0d6dd" stroke-width="18"/>'
                 f'<path d="M520 220 L590 220 L500 360 Z" fill="#ffffff" opacity="0.18"/><rect y="1290" width="{BW}" height="{BH - 1290}" fill="#3a3d42"/>'
                 f'<rect x="0" y="880" width="{BW}" height="26" rx="12" fill="#c9ced5" stroke="{INK}" stroke-width="5"/>', BW, BH)
    return blurred(im, 10, 0.62)
CAB_BLUR = back_wall()

class MateoRisa(Scene):
    cam = (1.0, 1.08, (BW / 2, 800), (BW / 2, 780))
    def frame(self, tt):
        im = CAB_BLUR.copy()
        tk = self.S.talking(self.keys, tt)
        paste_c(im, mateo("w" if tk else "s", "c" if blink(tt) else "o", 2.0, 0.8), 380, 700, s=2.0)
        hand = sprite(("mano",), HAND, 220, 430, 0.9)
        dy = 40 * abs(math.sin(tt * 11))
        im.alpha_composite(hand.rotate(-70, expand=True), (int(560), int(980 - dy)))
        return im

class Pasillo(Scene):
    cam = (1.0, 1.55, (BW / 2, 800), (BW / 2, 740))
    def frame(self, tt):
        lit_k = min(1, (tt - self.st) / 0.8)
        flick = lit_k < 1 and int(tt * 20) % 3 == 0
        im = cabin_view(tt, 1.0, not flick, timer_txt(T(tt)))
        d = ImageDraw.Draw(im)
        t0 = S.start("n5")
        for i, ((x, y), num) in enumerate(PLATES):
            # las placas aparecen cuando el narrador las nombra
            tw = [S.word("n5", "diez"), S.word("n5", "nueve"), S.word("n5", "ocho")]
            show = tt >= (tw[i] - 0.1 if i < 3 else tw[2] + 0.4 + 0.2 * (i - 3))
            if not show: continue
            sz = int(30 - i * 3)
            d.rounded_rectangle((x - sz * 1.3, y - sz * 0.55, x + sz * 1.3, y + sz * 0.55), 6, fill=(210, 190, 120), outline=(27, 33, 48), width=3)
            d.text((x, y), num, font=font(sz), fill=(27, 33, 48), anchor="mm")
        return im

def gloria_in(im, s, cx, base, tt, walk=True):
    bob = 6 * abs(math.sin(tt * 4)) if walk else 0
    spr = gloria("s", "w", round(s, 2), 0.85 if s < 0.5 else 0.55)
    paste_c(im, spr, cx, base - bob, s=s)

class GloriaLejos(Scene):
    cam = (1.3, 1.6, (BW / 2, 760), (BW / 2, 800))
    def frame(self, tt):
        k = self.k(tt, R_GLORIA - 0.3, self.en)
        s = 0.14 + 0.42 * k
        feet = 840 + 230 * k
        def gl(im): gloria_in(im, s, 432, feet - 330 * s, tt) if tt >= R_GLORIA - 0.3 else None
        return cabin_view(tt, 1.0, True, timer_txt(T(tt)), gl)

class GloriaCerca(Scene):
    cam = (1.0, 1.12, (BW / 2, 760), (BW / 2, 720))
    def frame(self, tt):
        im = COR_LIT.copy()
        tk = self.S.talking(self.keys, tt)
        paste_c(im, gloria("o" if tk else "s", "w", 1.5, 0.45), 432, 700, s=1.5)
        im.alpha_composite(radial((BW, BH), (432, 1250), 520, (120, 170, 255), 70))
        im.alpha_composite(CABIN)
        led(im, timer_txt(T(tt)))
        return im

class Tapar(Scene):
    cam = (1.0, 1.15, (BW / 2, 800), (BW / 2, 760))
    def frame(self, tt):
        im = CAB_BLUR.copy()
        t_boca = S.word("n7", "boca"); t_tap = S.word("n7", "tapas")
        paste_c(im, mateo("o" if tt >= t_boca else "c", "o", 2.2, 0.0), BW / 2, 700, s=2.2)
        if tt >= t_tap - 0.15:
            k = min(1, (tt - t_tap + 0.15) / 0.2)
            hs = sprite(("palma",), f'<g stroke="{INK}" stroke-width="9"><ellipse cx="160" cy="110" rx="150" ry="95" fill="#d9a582"/>' + "".join(f'<rect x="{-10 + i * 6}" y="{30 + i * 40}" width="120" height="34" rx="17" fill="#d9a582"/>' for i in range(4)) + "</g>", 330, 230, 1.0)
            im.alpha_composite(hs, (int(BW / 2 - 140 + 400 * (1 - k)), int(700 + 70 * 2.2 - 150)))
        return im

class Foto(Scene):
    cam = (1.0, 1.1, (BW / 2, 820), (BW / 2, 790))
    def setup(self):
        self.before = self.phone(False); self.after = self.phone(True)
        self.t_msg = S.word("n8", "WhatsApp")
    def phone(self, msg):
        ph = Image.new("RGBA", (440, 880), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, 439, 879), 50, fill=(20, 22, 28), outline=(27, 33, 48), width=8)
        d.rounded_rectangle((18, 18, 421, 861), 38, fill=(235, 229, 220))
        d.rectangle((18, 60, 421, 150), fill=(38, 92, 80))
        f, fs = font(32), font(24)
        d.text((40, 30), "2:19", font=fs, fill=(40, 40, 40))
        d.ellipse((36, 78, 96, 138), fill=(120, 140, 170)); d.text((66, 108), "J", font=f, fill="white", anchor="mm")
        d.text((112, 88), "Don Jairo", font=f, fill="white"); d.text((112, 122), "celador", font=fs, fill=(200, 230, 220))
        if msg:
            d.rounded_rectangle((40, 190, 400, 640), 18, fill="white")
            cam = Image.new("RGB", (330, 380), (70, 70, 70)); cd = ImageDraw.Draw(cam)
            cd.polygon([(0, 0), (330, 0), (270, 80), (60, 80)], fill=(110, 110, 110))
            cd.polygon([(60, 80), (270, 80), (330, 380), (0, 380)], fill=(90, 90, 90))
            cd.rectangle((95, 300, 240, 380), fill=(40, 40, 40))
            # una sola persona, vista desde la esquina del techo
            cd.ellipse((140, 150, 210, 215), fill=(30, 30, 30)); cd.rounded_rectangle((115, 200, 235, 330), 40, fill=(55, 55, 55))
            cd.text((10, 10), "CAM 2  02:19", font=font(22), fill=(230, 230, 230))
            cam = cam.filter(ImageFilter.GaussianBlur(1.2))
            ph.paste(cam, (55, 205))
            d.text((380, 615), "2:19", font=font(20), fill=(120, 120, 120), anchor="rm")
        return ph
    def frame(self, tt):
        im = CAB_BLUR.copy()
        ph = self.after if tt >= self.t_msg - 0.2 else self.before
        sh = 8 * math.sin(tt * 90) if self.t_msg - 0.7 <= tt < self.t_msg else 0
        im.alpha_composite(ph.rotate(-3, expand=True, resample=Image.BICUBIC), (int(BW / 2 - 235 + sh), 360))
        return im
    def camera(self, tt):
        if tt < R_SOLO - 0.9: return 1.0 + 0.1 * self.k(tt, self.st, R_SOLO - 0.9), (BW / 2, 820)
        if tt < R_SOLO: return 1.1, (BW / 2, 820)
        return 1.8 + 0.1 * self.k(tt, R_SOLO, self.en), (BW / 2, 610)

class MateoQuieto(Scene):
    cam = (1.0, 1.25, (BW / 2, 800), (BW / 2, 700))
    def frame(self, tt):
        im = CAB_BLUR.copy()
        br = 1 + 0.012 * math.sin(tt * 3)
        s = 2.2 * br
        paste_c(im, mateo("f", "w", round(s, 3), 0.0, 0), BW / 2, 720, s=s)
        im.alpha_composite(Image.new("RGBA", im.size, (20, 40, 80, 50)))
        return im

class MateoBrazo(Scene):
    cam = (1.0, 1.1, (BW / 2, 800), (BW / 2, 780))
    def frame(self, tt):
        im = CAB_BLUR.copy()
        tk = self.S.talking(self.keys, tt)
        paste_c(im, mateo("o" if tk else "f", "h", 2.1, 0.0, -3), BW / 2, 680, s=2.1)
        arm = sprite(("brazo",), f'<g stroke="{INK}" stroke-width="9"><rect x="0" y="40" width="700" height="190" rx="60" fill="#2b2b33"/><ellipse cx="380" cy="110" rx="120" ry="70" fill="#c98e6a"/>' + "".join(f'<rect x="{290 + i * 45}" y="130" width="36" height="120" rx="18" fill="#c98e6a"/>' for i in range(4)) + "</g>", 720, 280, 1.0)
        im.alpha_composite(arm, (160, 1180))
        return im

class Espejo(Scene):
    cam = (1.0, 1.0, (BW / 2, 768), (BW / 2, 768))
    def setup(self):
        s = steel_wall()
        s += f'<rect x="440" y="150" width="400" height="1150" rx="20" fill="#5d6873" stroke="#d0d6dd" stroke-width="20"/>'
        self.bg = svg_img(s, BW, BH)
        refl = svg_img(f'<rect width="400" height="1150" fill="#56616c"/><rect x="40" y="380" width="110" height="360" rx="10" fill="#9aa1ab" stroke="{INK}" stroke-width="6"/>', 400, 1150)
        d = ImageDraw.Draw(refl)
        self.btns = {}
        for i, n in enumerate(["7", "6", "5", "4", "3", "2", "1", "0"]):
            y = 410 + i * 42; self.btns[n] = (95, y)
            d.ellipse((77, y - 16, 113, y + 20), fill=(60, 64, 70), outline=(27, 33, 48), width=4)
            d.text((95, y + 2), n, font=font(22), fill=(230, 230, 230), anchor="mm")
        self.refl = refl
    def frame(self, tt):
        im = self.bg.copy()
        r = self.refl.copy()
        target = "7" if tt < R_CERO2 else "0"
        bx, by = self.btns[target]
        if target == "0":
            d = ImageDraw.Draw(r); d.ellipse((bx - 18, by - 16, bx + 18, by + 20), fill=(255, 40, 30), outline=(27, 33, 48), width=4)
            d.text((bx, by + 2), "0", font=font(22), fill="white", anchor="mm")
        paste_c(r, mateo("s", "h", 1.25, -1.0), 250, 520, s=1.25)
        d = ImageDraw.Draw(r)
        sx, sy = 180, 650
        d.line((sx, sy, bx + 24, by + 2), fill=(27, 33, 48), width=52)
        d.line((sx, sy, bx + 24, by + 2), fill=(52, 80, 122), width=38)
        d.ellipse((bx - 2, by - 20, bx + 40, by + 22), fill=(201, 142, 106), outline=(27, 33, 48), width=5)
        if target == "0": r = add_glow(r, cached(("g0",), lambda: glow_layer([(95, 410 + 7 * 42, 26, (255, 40, 30))], (400, 1150), 14)))
        im.alpha_composite(r, (440, 150))
        im.alpha_composite(svg_img(f'<rect x="440" y="150" width="400" height="1150" rx="20" fill="none" stroke="#d0d6dd" stroke-width="20"/><path d="M500 200 L560 200 L470 330 Z" fill="#ffffff" opacity="0.18"/>', BW, BH))
        paste_c(im, mateo("f", "o", 1.25, 0.0), 220, 670, s=1.25)
        return im
    def camera(self, tt):
        if tt < R_CERO2 - 1.3:  # acercamiento lento
            k = self.k(tt, R_SIETE, R_CERO2 - 1.3); return 1.0 + 0.15 * k, (BW / 2 + 40 * k, 768)
        if tt < R_CERO2: return 1.15, (BW / 2 + 40, 768)  # silencio visual
        return 1.75, (600, 790)  # golpe: corte al dedo en el cero

class Pie(Scene):
    cam = (1.0, 1.12, (BW / 2, 900), (BW / 2, 900))
    def setup(self):
        s = f'<rect width="{BW}" height="{BH}" fill="#4a4036"/>'
        s += f'<rect y="900" width="{BW}" height="{BH - 900}" fill="#3a3d42"/><rect y="880" width="{BW}" height="40" fill="#b9bec6" stroke="{INK}" stroke-width="6"/>'
        s += f'<rect x="0" y="0" width="120" height="900" fill="#9aa1ab" stroke="{INK}" stroke-width="6"/><rect x="744" y="0" width="120" height="900" fill="#9aa1ab" stroke="{INK}" stroke-width="6"/>'
        self.bg = svg_img(s, BW, BH)
    def frame(self, tt):
        im = self.bg.copy()
        k = self.k(tt, R_PIE - 0.4, R_PIE + 0.8)
        foot = sprite(("chancla",), f'<g transform="translate(0,400)" stroke="{INK}" stroke-width="8" stroke-linejoin="round"><ellipse cx="200" cy="230" rx="190" ry="70" fill="#e86f9a"/><rect x="160" y="0" width="90" height="200" fill="#c48a64"/><path d="M60 225 Q200 70 345 215" fill="#f7a8c4"/><path d="M110 -400 L300 -400 L320 40 L90 40 Z" fill="#d98fa8"/></g>', 420, 720, 1.0)
        im.alpha_composite(foot, (int(222), int(20 + 420 * k)))
        v = T(tt)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((292, 120, 572, 250), 16, fill=(18, 7, 7), outline=(27, 33, 48), width=7)
        d.text((432, 185), timer_txt(v), font=font(90), fill=(255, 50, 40), anchor="mm")
        return im

class Gloria2(Scene):
    cam = (1.0, 1.35, (BW / 2, 760), (BW / 2, 640))
    def frame(self, tt):
        im = COR_LIT.copy()
        tk = self.S.talking(self.keys, tt)
        paste_c(im, gloria("o" if tk else "s", "w", 2.3), 432, 640, s=2.3)
        im.alpha_composite(CABIN)
        led(im, timer_txt(T(tt)))
        im.alpha_composite(Image.new("RGBA", im.size, (110, 0, 0, 60)))
        return im

class Final(Scene):
    def setup(self):
        self.bg = blurred(cabin_view(0, 1.0, True, "0"), 14, 0.45)
        b7 = f'<g stroke="{INK}" stroke-width="8"><circle cx="90" cy="110" r="80" fill="#ffc450"/></g>'
        self.cA = card("A", 'Dices\n"séptimo"', b7)
        self.cB = card("B", "Escaleras\ny dejas a Mateo",
                       f'<g stroke="{INK}" stroke-width="7"><rect x="10" y="40" width="160" height="140" rx="12" fill="#2f9a4a"/><path d="M30 160 L60 160 L60 130 L90 130 L90 100 L120 100 L120 70 L150 70" fill="none" stroke="#ffffff" stroke-width="10"/></g>')
        d = ImageDraw.Draw(self.cA); d.text((180, 260), "7", font=font(110), fill=(40, 30, 10), anchor="mm")
    def frame(self, tt):
        return final_cards(self.bg, self.cA, self.cB, R_A, R_B, R_COMENTA, tt)

CLASSES = dict(llegada=Llegada, citofono1=Citofono, porteria=Porteria, panel7=Panel7, pantalla=Pantalla, mateo_risa=MateoRisa,
               pasillo=Pasillo, gloria_lejos=GloriaLejos, gloria_cerca=GloriaCerca, tapar=Tapar, foto=Foto, mateo_quieto=MateoQuieto,
               citofono2=Citofono, mateo_brazo=MateoBrazo, espejo=Espejo, pie=Pie, gloria2=Gloria2, final=Final)
SCENES = [CLASSES[s](S, s, st, en, items) for s, st, en, items in S.timeline]

# ---------------------------------------------------------------- música por momentos y efectos
def build_audio():
    M = Music(S.total)
    # 1) llegada al piso cero: el golpe de la pista principal cae en "cero"; la subida acompaña el recuerdo
    M.section("cuatro", 0.0, max(0, R_CERO1 - 4.0), R_MIN + 1.5, loop=(12.0, 24.5), fade_out=1.5)
    # 2) empieza la cuenta regresiva: latidos y reloj
    M.section("pulso", 18.0, R_MIN, R_GLORIA + 0.8, fade_in=1.5, fade_out=0.8)
    # 3) aparece doña Gloria: la música manda (golpe de la pista principal)
    M.section("cuatro", 25.9, R_GLORIA, R_SOLO - 0.9, loop=(30.0, 48.5), fade_out=0.3)
    # 4) silencio y golpe en "Solo tú"
    M.section("cuatro", 81.0, R_SOLO, S.end("n9") + 1.5, fade_out=2.0)
    # 5) el celador explica: latido rápido
    M.section("pulso", 64.0, S.start("n9"), R_CERO2 - 1.3, fade_in=2.0, fade_out=0.4)
    # 6) silencio y golpe en "cero"; subida que estalla en la segunda pregunta de doña Gloria
    c0 = R_G2 - (59.0 - 55.6)
    M.section("cuatro", 25.9, R_CERO2, c0 + 0.6, fade_out=0.6)
    M.section("cuatro", 55.6, c0, S.total, loop=(60.0, 77.5), fade_in=0.4, fade_out=2.0)
    X = Mix(S, M, duck=0.62, duck_after=R_GLORIA, duck2=0.45)
    X.place(ding(0.92), 0.15, 0.35); X.place(door_hiss(), R_CERO1, 0.5); X.place(boom(52, 2.0), R_CERO1, 0.45)
    for k in ("c1", "c2"):
        t0, e = S.start(k), S.end(k)
        cr = rng.standard_normal(int((e - t0 + 0.6) * SR)) * 0.025 * (rng.random(int((e - t0 + 0.6) * SR)) > 0.97)
        X.place(cr, t0 - 0.3)
    t7 = S.word("n3", "séptimo"); X.place(click(), t7 - 0.15, 0.6)
    X.place(tick(1200), R_MIN - 0.1, 0.4)
    for i in range(10): X.place(click(), S.start("mt1") + 0.05 + i * 0.16, 0.5)
    for t in np.arange(R_GLORIA + 0.4, S.scene("gloria_lejos")[2], 0.62): X.place(shuffle(), t, 0.35)
    X.place(buzz(), S.word("n8", "WhatsApp") - 0.7, 0.25)
    X.place(boom(46, 2.6), R_SOLO, 0.75)
    X.place(breath(1.8), S.word("n9", "Respirando") - 0.2, 0.12)
    X.place(boom(42, 3.0), R_CERO2, 0.8)
    X.place(shuffle(), R_PIE, 0.5)
    X.place(boom(48, 2.0), R_G2, 0.5)
    return X.write(os.path.join(D, "mezcla.wav"))

TENS = dict(llegada=3, citofono1=3, porteria=1, panel7=2, pantalla=3, mateo_risa=2, pasillo=3, gloria_lejos=4, gloria_cerca=4,
            tapar=4, foto=4, mateo_quieto=4, citofono2=4, mateo_brazo=4, espejo=5, pie=5, gloria2=5, final=3)
import motor
for k, v in TENS.items():
    if TENSION[v]: motor.TINTS[k] = TENSION[v]
COLORS = {"nar": (255, 255, 255), "celador": (150, 205, 255), "mateo": (255, 211, 77), "gloria": (255, 150, 190)}
NAMES = {"celador": "CELADOR (citófono)", "mateo": "MATEO", "gloria": "DOÑA GLORIA"}
def tag(tt):
    for k, (t0, ws, aud) in S.items.items():
        if t0 <= tt < t0 + len(aud) / SR + 0.3 and S.lines[k][0] in NAMES: return NAMES[S.lines[k][0]]
    return None
CAPS = make_caps(S, COLORS)
HITS = [(R_CERO1, 0.35, 8, (255, 255, 255)), (R_SOLO, 0.5, 14, (255, 255, 255)),
        (R_CERO2, 0.8, 24, (255, 40, 30)), (R_G2, 0.5, 12, (255, 40, 30))]

if __name__ == "__main__":
    run(S, SCENES, CAPS, HITS, build_audio, os.path.join(D, "el-ascensor.mp4"), tag)
