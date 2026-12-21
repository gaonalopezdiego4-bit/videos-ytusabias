# Dibujos 2D (SVG -> PIL) para "La novena". Lienzo grande 864x1536 (1.2x de 720x1280).
import io, math, random
import cairosvg
from PIL import Image, ImageDraw, ImageFilter, ImageChops

BW, BH = 864, 1536
INK = "#1b2130"

def svg_img(body, w=BW, h=BH, bg=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    if bg: s += f'<rect width="{w}" height="{h}" fill="{bg}"/>'
    s += body + "</svg>"
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")

def g(body, x=0, y=0, s=1.0, rot=0, flip=False):
    fx = -s if flip else s
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({fx},{s})">{body}</g>'

# ------------------------------------------------------------------ personas
def person(c, mouth="c", eyes="o", look=0.0, brows=0):
    sk, sh = c.get("skin", "#c98e6a"), c.get("shirt", "#4a6a8a")
    hc = c.get("hair_color", "#2a1d17")
    sw = 7
    o = [f'<g stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">']
    hair = c.get("hair", "short")
    if hair == "long":
        o.append(f'<path d="M-98 -10 Q-112 120 -78 165 L78 165 Q112 120 98 -10 Z" fill="{hc}"/>')
    o.append(f'<rect x="-24" y="55" width="48" height="60" fill="{sk}"/>')
    o.append(f'<path d="M-125 330 L-125 178 Q-122 106 -46 98 L46 98 Q122 106 125 178 L125 330 Z" fill="{sh}"/>')
    if c.get("sweater"):
        pts = " ".join(f"{-110 + i * 20},{170 + (12 if i % 2 else -12)}" for i in range(12))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#f4efe6" stroke-width="9"/>')
        pts = " ".join(f"{-110 + i * 20},{215 + (10 if i % 2 else -10)}" for i in range(12))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#2f7a4a" stroke-width="8"/>')
    if c.get("collar"):
        o.append(f'<path d="M-46 98 L0 150 L46 98" fill="{c["collar"]}"/>')
    if c.get("shawl"):
        o.append(f'<path d="M-130 180 Q-118 102 -44 96 L0 190 L44 96 Q118 102 130 180 L130 236 L0 270 L-130 236 Z" fill="{c["shawl"]}"/>')
        for i in range(-120, 131, 20):
            yy = 236 + (270 - 236) * (1 - abs(i) / 130)
            o.append(f'<line x1="{i}" y1="{yy}" x2="{i}" y2="{yy + 22}" stroke-width="4"/>')
    if c.get("rosary"):
        o.append('<path d="M-40 110 Q0 230 40 110" fill="none" stroke="#e8d9b0" stroke-width="5" stroke-dasharray="2 9"/>')
        o.append('<path d="M0 205 L0 240 M-11 220 L11 220" stroke="#e8d9b0" stroke-width="6"/>')
    # cabeza
    o.append(f'<circle cx="-88" cy="8" r="17" fill="{sk}"/><circle cx="88" cy="8" r="17" fill="{sk}"/>')
    o.append(f'<ellipse cx="0" cy="0" rx="92" ry="96" fill="{sk}"/>')
    if hair == "bun":
        o.append(f'<circle cx="0" cy="-102" r="36" fill="{hc}"/>')
        o.append(f'<path d="M-93 6 Q-98 -96 0 -100 Q98 -96 93 6 Q82 -48 8 -58 Q-70 -50 -93 6 Z" fill="{hc}"/>')
    elif hair in ("short", "long"):
        o.append(f'<path d="M-93 0 Q-98 -100 0 -102 Q98 -100 93 0 Q86 -40 60 -52 Q40 -30 10 -50 Q-20 -28 -45 -50 Q-75 -40 -93 0 Z" fill="{hc}"/>')
    elif hair == "curly":
        for a in range(-170, 11, 18):
            r = math.radians(a)
            o.append(f'<circle cx="{88 * math.cos(r):.1f}" cy="{-8 + 88 * math.sin(r):.1f}" r="27" fill="{hc}"/>')
        o.append(f'<ellipse cx="0" cy="-55" rx="80" ry="42" fill="{hc}" stroke="none"/>')
    elif hair == "bald":
        o.append(f'<path d="M-93 5 Q-96 -40 -80 -45 Q-70 -10 -90 20 Z" fill="{hc}"/><path d="M93 5 Q96 -40 80 -45 Q70 -10 90 20 Z" fill="{hc}"/>')
    if c.get("old"):
        o.append('<path d="M-70 -30 Q-35 -40 -10 -30 M10 -30 Q35 -40 70 -30" fill="none" stroke-width="4" opacity="0.6"/>')
        o.append('<path d="M-66 18 L-58 24 M66 18 L58 24 M-30 70 Q0 82 30 70" fill="none" stroke-width="4" opacity="0.6"/>')
    lx = look * 8
    for sx in (-1, 1):
        ex = sx * 34
        if eyes == "o":
            o.append(f'<circle cx="{ex}" cy="5" r="21" fill="#fff"/><circle cx="{ex + lx}" cy="7" r="11" fill="{INK}" stroke="none"/>')
            o.append(f'<circle cx="{ex + lx + 4}" cy="2" r="3.5" fill="#fff" stroke="none"/>')
        elif eyes == "w":
            o.append(f'<circle cx="{ex}" cy="3" r="25" fill="#fff"/><circle cx="{ex + lx}" cy="5" r="6" fill="{INK}" stroke="none"/>')
        elif eyes == "h":  # párpado a media asta
            o.append(f'<circle cx="{ex}" cy="5" r="21" fill="#fff"/><circle cx="{ex + lx}" cy="9" r="10" fill="{INK}" stroke="none"/>')
            o.append(f'<path d="M{ex - 23} 3 Q{ex} -24 {ex + 23} 3 Z" fill="{sk}"/>')
        else:  # cerrados
            o.append(f'<path d="M{ex - 18} 8 Q{ex} 20 {ex + 18} 8" fill="none"/>')
        by = -28 - (6 if eyes == "w" else 0)
        ang = brows * sx
        o.append(f'<path d="M{ex - 18} {by + ang} L{ex + 18} {by - ang}" fill="none" stroke-width="6"/>')
    if c.get("glasses"):
        o.append('<circle cx="-34" cy="5" r="29" fill="none" stroke-width="6"/><circle cx="34" cy="5" r="29" fill="none" stroke-width="6"/><path d="M-5 2 L5 2" stroke-width="6"/>')
    o.append(f'<path d="M-9 28 Q0 44 9 28" fill="none" stroke-width="5"/>')
    o.append('<ellipse cx="-58" cy="40" rx="15" ry="9" fill="#e0707a" opacity="0.45" stroke="none"/><ellipse cx="58" cy="40" rx="15" ry="9" fill="#e0707a" opacity="0.45" stroke="none"/>')
    if c.get("mustache"):
        o.append(f'<path d="M-28 50 Q0 36 28 50 Q0 58 -28 50 Z" fill="{c["mustache"]}"/>')
    if mouth == "c":
        o.append('<path d="M-18 58 Q0 64 18 58" fill="none" stroke-width="6"/>')
    elif mouth == "o":
        o.append('<ellipse cx="0" cy="60" rx="16" ry="15" fill="#5a1f2a"/><ellipse cx="0" cy="68" rx="8" ry="5" fill="#e0707a" stroke="none"/>')
    elif mouth == "w":
        o.append('<path d="M-30 52 Q0 50 30 52 Q26 88 0 90 Q-26 88 -30 52 Z" fill="#5a1f2a"/><path d="M-14 78 Q0 72 14 78 Q0 88 -14 78 Z" fill="#e0707a" stroke="none"/>')
    elif mouth == "s":
        o.append('<path d="M-26 54 Q0 76 26 54" fill="none" stroke-width="6"/>')
    elif mouth == "f":  # boca fruncida
        o.append('<path d="M-14 62 L14 62" fill="none" stroke-width="6"/>')
    o.append("</g>")
    return "".join(o)

def ruana_back():
    return f'''<g stroke="{INK}" stroke-width="7" stroke-linejoin="round">
<path d="M-150 330 L-60 95 L60 95 L150 330 Z" fill="#3a2b24"/>
<path d="M-120 255 L120 255 M-132 285 L132 285" stroke="#6b4a32" stroke-width="10"/>
<ellipse cx="0" cy="0" rx="90" ry="94" fill="#1e1612"/>
<ellipse cx="0" cy="-58" rx="150" ry="28" fill="#2b211c"/><path d="M-78 -62 Q-78 -150 0 -152 Q78 -150 78 -62 Z" fill="#2b211c"/></g>'''

def ruana_front():
    return f'''<g stroke="{INK}" stroke-width="7" stroke-linejoin="round">
<path d="M-150 330 L-60 95 L60 95 L150 330 Z" fill="#3a2b24"/>
<path d="M-120 255 L120 255 M-132 285 L132 285" stroke="#6b4a32" stroke-width="10"/>
<ellipse cx="0" cy="0" rx="90" ry="94" fill="#b5653d"/>
<path d="M-60 -20 L-30 10 L-48 40 M50 -40 L30 -5 L55 30 M-10 60 L10 80" fill="none" stroke="#6e3a22" stroke-width="5"/>
<ellipse cx="-34" cy="5" rx="18" ry="22" fill="#120c0a"/><ellipse cx="34" cy="5" rx="18" ry="22" fill="#120c0a"/>
<circle cx="-34" cy="8" r="4" fill="#ff3b30" stroke="none"/><circle cx="34" cy="8" r="4" fill="#ff3b30" stroke="none"/>
<ellipse cx="0" cy="-58" rx="150" ry="28" fill="#2b211c"/><path d="M-78 -62 Q-78 -150 0 -152 Q78 -150 78 -62 Z" fill="#2b211c"/></g>'''

# Familia
FAM = {
    "abuela": dict(skin="#b97c5a", hair="bun", hair_color="#cfd0d6", shirt="#3a3550", shawl="#6a4c86", old=True, rosary=True),
    "mama": dict(skin="#c98e6a", hair="long", hair_color="#2a1d17", shirt="#7a3b46", collar="#e9d9c9"),
    "andres": dict(skin="#d49d76", hair="short", hair_color="#3b2a20", shirt="#c0392b", sweater=True),
    "marta": dict(skin="#a86d4c", hair="curly", hair_color="#1d1512", shirt="#2f6d6a"),
    "tio": dict(skin="#b07a55", hair="bald", hair_color="#3a2c24", shirt="#4b5d7a", mustache="#2a1d17"),
    "prima": dict(skin="#d9a582", hair="long", hair_color="#6b3f22", shirt="#e0a43a"),
    "abuelo": dict(skin="#a8704e", hair="bald", hair_color="#d8d8dc", shirt="#5d4a3a", old=True, glasses=True, mustache="#d8d8dc"),
    "primo2": dict(skin="#8f5b3e", hair="curly", hair_color="#1a1210", shirt="#3f7f5a"),
    "tia2": dict(skin="#c48a64", hair="bun", hair_color="#2a1d17", shirt="#8e4a6a"),
    "nino": dict(skin="#d6a07a", hair="short", hair_color="#1d1512", shirt="#3b78b8"),
    "tio2": dict(skin="#9c6748", hair="short", hair_color="#1a1210", shirt="#6b6b6b", glasses=True),
    "nina": dict(skin="#cf9670", hair="long", hair_color="#3b2a20", shirt="#d9668f"),
    "papa": dict(skin="#b98060", hair="short", hair_color="#2a1d17", shirt="#2f4f6f", mustache="#2a1d17"),
}

# ------------------------------------------------------------------ utilidades de luz
def glow_layer(points, size=(BW, BH), radius=16):
    """points: [(x,y,r,color)] -> imagen RGB con brillo (para sumar)."""
    im = Image.new("RGB", size, (0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y, r, col in points:
        d.ellipse((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), fill=tuple(int(v * 0.35) for v in col))
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    return im.filter(ImageFilter.GaussianBlur(radius))

def add_glow(base_rgba, glow_rgb):
    rgb = ImageChops.add(base_rgba.convert("RGB"), glow_rgb)
    rgb.putalpha(255); return rgb

def radial(size, center, r, color, alpha=160):
    im = Image.new("RGBA", size, color + (0,))
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    steps = 24
    for i in range(steps):
        rr = r * (1 - i / steps)
        d.ellipse((center[0] - rr, center[1] - rr, center[0] + rr, center[1] + rr), fill=int(alpha * (i + 1) / steps))
    im.putalpha(m.filter(ImageFilter.GaussianBlur(r * 0.08))); return im

def vignette(size=(720, 1280), strength=200):
    w, h = size
    m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    for i in range(40):
        k = i / 40
        d.ellipse((-w * 0.35 + w * 0.35 * k, -h * 0.25 + h * 0.25 * k, w * 1.35 - w * 0.35 * k, h * 1.25 - h * 0.25 * k), fill=int(strength * (1 - k) ** 1.6) if False else 0)
    # más simple: máscara radial por píxel
    import numpy as np
    yy, xx = np.mgrid[0:h, 0:w]
    dd = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.6)) ** 2)
    a = np.clip((dd - 0.55) / 0.6, 0, 1) ** 1.5 * strength
    v = Image.new("RGBA", size, (8, 10, 18, 0)); v.putalpha(Image.fromarray(a.astype("uint8"))); return v

# ------------------------------------------------------------------ escenarios
def wall(color="#2f3d52", stripe="#34445a", y1=1000):
    s = f'<rect width="{BW}" height="{y1}" fill="{color}"/>'
    for x in range(0, BW, 72):
        s += f'<rect x="{x}" y="0" width="30" height="{y1}" fill="{stripe}"/>'
    return s

def floor(y0=1000, c1="#4a3426", c2="#553c2c"):
    s = f'<rect y="{y0}" width="{BW}" height="{BH - y0}" fill="{c1}"/>'
    for i, y in enumerate(range(y0, BH, 70)):
        s += f'<rect y="{y}" width="{BW}" height="35" fill="{c2}" opacity="0.5"/>'
        s += f'<line x1="0" y1="{y}" x2="{BW}" y2="{y}" stroke="#2c1e16" stroke-width="3"/>'
    s += f'<rect y="{y0 - 18}" width="{BW}" height="22" fill="#3a281d" stroke="{INK}" stroke-width="5"/>'
    return s

def window(x, y, w, h, moon=True):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101a33" stroke="{INK}" stroke-width="10"/>'
    for i in range(14):
        random.seed(i * 7 + x)
        s += f'<circle cx="{x + random.uniform(10, w - 10):.0f}" cy="{y + random.uniform(10, h - 10):.0f}" r="{random.uniform(1.5, 3):.1f}" fill="#d9e2ff"/>'
    if moon:
        s += f'<circle cx="{x + w * 0.7}" cy="{y + h * 0.28}" r="{w * 0.13}" fill="#f1ecd6"/>'
    s += f'<path d="M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y + h * 0.45} L{x + w} {y + h * 0.45}" stroke="{INK}" stroke-width="9"/>'
    s += f'<path d="M{x - 30} {y - 20} Q{x + 10} {y + h * 0.5} {x - 10} {y + h + 30} L{x - 40} {y + h + 30} L{x - 40} {y - 20} Z" fill="#5a2b3a" stroke="{INK}" stroke-width="6"/>'
    s += f'<path d="M{x + w + 30} {y - 20} Q{x + w - 10} {y + h * 0.5} {x + w + 10} {y + h + 30} L{x + w + 40} {y + h + 30} L{x + w + 40} {y - 20} Z" fill="#5a2b3a" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="{x - 50}" y="{y - 34}" width="{w + 100}" height="16" rx="8" fill="#3a281d" stroke="{INK}" stroke-width="5"/>'
    return s

def clock_face(cx, cy, r):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="#5a3a26" stroke="{INK}" stroke-width="8"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#efe6cf" stroke="{INK}" stroke-width="6"/>'
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = cx + math.sin(a) * r * 0.8, cy - math.cos(a) * r * 0.8
        x2, y2 = cx + math.sin(a) * r * 0.92, cy - math.cos(a) * r * 0.92
        s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{7 if i % 3 == 0 else 4}"/>'
    return s

def tree(x0, y0, w, h):
    s = f'<rect x="{x0 + w / 2 - 22}" y="{y0 + h - 60}" width="44" height="60" fill="#5a3a26" stroke="{INK}" stroke-width="6"/>'
    for i in range(4):
        tw = w * (1 - i * 0.2); ty = y0 + h - 60 - i * h * 0.21
        s += f'<path d="M{x0 + w / 2 - tw / 2} {ty} L{x0 + w / 2} {ty - h * 0.36} L{x0 + w / 2 + tw / 2} {ty} Z" fill="{["#1f5a3c", "#226342", "#256c48", "#2a774f"][i]}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M{x0 + w / 2} {y0 - 30} l12 26 28 3 -21 19 7 28 -26 -15 -26 15 7 -28 -21 -19 28 -3 Z" fill="#f2c230" stroke="{INK}" stroke-width="5"/>'
    return s

def tree_bulbs(x0, y0, w, h, n=34, seed=3):
    random.seed(seed); pts = []
    for i in range(n):
        t = random.random(); yy = y0 + h * 0.05 + t * (h - 120)
        half = (w / 2) * (0.25 + 0.75 * t)
        pts.append((x0 + w / 2 + random.uniform(-half * 0.85, half * 0.85), yy))
    return pts

BULB = [(255, 70, 60), (255, 200, 60), (80, 200, 255), (120, 255, 120), (255, 120, 220)]

def bulbs_layer(pts, phase, red=False, r=7):
    out = []
    for i, (x, y) in enumerate(pts):
        if red: col = (255, 40, 30)
        else:
            col = BULB[(i + phase) % len(BULB)]
            if (i * 7 + phase) % 5 == 0: col = tuple(int(v * 0.3) for v in col)
        out.append((x, y, r, col))
    return out

def stable(cx, base_y, s=1.0):
    w, h = 520 * s, 380 * s
    x0 = cx - w / 2
    st = f'<g stroke="{INK}" stroke-width="{8 * s}" stroke-linejoin="round">'
    st += f'<rect x="{x0}" y="{base_y - h}" width="{w}" height="{h}" fill="#6e4a2e"/>'
    for i in range(1, 6):
        st += f'<line x1="{x0 + w * i / 6}" y1="{base_y - h}" x2="{x0 + w * i / 6}" y2="{base_y}" stroke-width="{4 * s}" opacity="0.5"/>'
    st += f'<rect x="{x0 + w * 0.12}" y="{base_y - h * 0.82}" width="{w * 0.76}" height="{h * 0.82}" fill="#2a1c12"/>'
    st += f'<path d="M{x0 - 40 * s} {base_y - h + 10 * s} L{cx} {base_y - h - 150 * s} L{x0 + w + 40 * s} {base_y - h + 10 * s} Z" fill="#8a5a34"/>'
    st += f'<path d="M{cx} {base_y - h - 230 * s} l{14 * s} {30 * s} {32 * s} {4 * s} -{24 * s} {22 * s} {8 * s} {32 * s} -{30 * s} -{17 * s} -{30 * s} {17 * s} {8 * s} -{32 * s} -{24 * s} -{22 * s} {32 * s} -{4 * s} Z" fill="#f2c230"/>'
    st += "</g>"
    return st

def manger(cx, y, s=1.0, baby=False):
    t = f'<g stroke="{INK}" stroke-width="{7 * s}" stroke-linejoin="round">'
    t += f'<path d="M{cx - 90 * s} {y} L{cx - 70 * s} {y + 60 * s} L{cx + 70 * s} {y + 60 * s} L{cx + 90 * s} {y} Z" fill="#8a5a34"/>'
    for i in range(9):
        t += f'<path d="M{cx - 80 * s + i * 20 * s} {y + 4 * s} l{8 * s} -{18 * s}" stroke="#e0c060" stroke-width="{5 * s}"/>'
    t += f'<line x1="{cx - 60 * s}" y1="{y + 60 * s}" x2="{cx - 75 * s}" y2="{y + 100 * s}"/><line x1="{cx + 60 * s}" y1="{y + 60 * s}" x2="{cx + 75 * s}" y2="{y + 100 * s}"/>'
    return t + "</g>"

def animal(cx, y, s, kind):
    col = "#7a5a44" if kind == "buey" else "#8e8e96"
    t = f'<g stroke="{INK}" stroke-width="{7 * s}" stroke-linejoin="round">'
    t += f'<ellipse cx="{cx}" cy="{y + 70 * s}" rx="{95 * s}" ry="{60 * s}" fill="{col}"/>'
    t += f'<ellipse cx="{cx}" cy="{y}" rx="{55 * s}" ry="{62 * s}" fill="{col}"/>'
    t += f'<ellipse cx="{cx}" cy="{y + 35 * s}" rx="{38 * s}" ry="{26 * s}" fill="#d8b89a"/>'
    if kind == "buey":
        t += f'<path d="M{cx - 50 * s} {y - 40 * s} q-{40 * s} -{10 * s} -{45 * s} -{45 * s} M{cx + 50 * s} {y - 40 * s} q{40 * s} -{10 * s} {45 * s} -{45 * s}" fill="none" stroke="#efe6cf" stroke-width="{12 * s}"/>'
    else:
        t += f'<ellipse cx="{cx - 30 * s}" cy="{y - 70 * s}" rx="{14 * s}" ry="{40 * s}" fill="{col}"/><ellipse cx="{cx + 30 * s}" cy="{y - 70 * s}" rx="{14 * s}" ry="{40 * s}" fill="{col}"/>'
    t += f'<circle cx="{cx - 22 * s}" cy="{y - 8 * s}" r="{7 * s}" fill="{INK}"/><circle cx="{cx + 22 * s}" cy="{y - 8 * s}" r="{7 * s}" fill="{INK}"/>'
    return t + "</g>"

def clay(cx, y, s=1.0, turned=False, tint="#b5653d"):
    t = f'<g stroke="{INK}" stroke-width="{6 * s}" stroke-linejoin="round">'
    t += f'<path d="M{cx - 38 * s} {y + 120 * s} Q{cx - 40 * s} {y + 30 * s} {cx} {y + 28 * s} Q{cx + 40 * s} {y + 30 * s} {cx + 38 * s} {y + 120 * s} Z" fill="{tint}"/>'
    t += f'<circle cx="{cx}" cy="{y}" r="{32 * s}" fill="{tint}"/>'
    if turned:
        t += f'<circle cx="{cx + 20 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/>'
    else:
        t += f'<circle cx="{cx - 11 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/><circle cx="{cx + 11 * s}" cy="{y - 2 * s}" r="{5 * s}" fill="{INK}"/>'
    return t + "</g>"

def candle(cx, base, h=150, w=46):
    return (f'<g stroke="{INK}" stroke-width="7"><rect x="{cx - w / 2}" y="{base - h}" width="{w}" height="{h}" rx="8" fill="#efe3c6"/>'
            f'<path d="M{cx - w / 2} {base - h + 18} q12 18 0 30" fill="#e2d3b0" stroke="none"/>'
            f'<rect x="{cx - w}" y="{base - 6}" width="{w * 2}" height="18" rx="9" fill="#b08a3a"/></g>')

def flame(cx, top, s=1.0, k=0.0):
    sw = 1 + 0.12 * math.sin(k * 9) ; dx = 4 * math.sin(k * 7)
    return (f'<path d="M{cx} {top - 60 * s * sw} Q{cx + 24 * s + dx} {top - 20 * s} {cx} {top} Q{cx - 24 * s + dx} {top - 20 * s} {cx} {top - 60 * s * sw} Z" fill="#ffcf4a" stroke="#e07a1f" stroke-width="4"/>'
            f'<ellipse cx="{cx + dx * 0.5}" cy="{top - 14 * s}" rx="{8 * s}" ry="{14 * s}" fill="#fff6c8"/>')
