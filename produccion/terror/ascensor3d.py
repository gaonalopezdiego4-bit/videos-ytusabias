# "El ascensor" en Blender (EEVEE): escenarios 3D con personajes recortados en 2D.
# Uso: python3 ascensor3d.py --test t1 t2 ...   |   python3 ascensor3d.py --render
import sys, os, math, subprocess, hashlib
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import bpy
from mathutils import Vector
import ascensor as A
from motor import *
import motor
from PIL import Image, ImageDraw, ImageFilter

S = A.S
D3 = os.path.join(A.D, "3d"); os.makedirs(D3 + "/tex", exist_ok=True); os.makedirs(D3 + "/raw", exist_ok=True); os.makedirs(D3 + "/test", exist_ok=True)
FPS3 = 24
RW, RH = 540, 960

# ---------------------------------------------------------------- texturas (PIL -> PNG)
def save_tex(img, tag):
    p = os.path.join(D3, "tex", tag + ".png")
    if not os.path.exists(p): img.save(p)
    return p

def legs(kind, w, s):
    """Piernas para convertir el busto en cuerpo entero."""
    h = int(420 * s); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); ink = (27, 33, 48)
    cx = w / 2
    if kind == "mateo":
        for sx in (-1, 1):
            d.rounded_rectangle((cx + sx * 8 * s - (0 if sx > 0 else 95 * s), 0, cx + sx * 8 * s + (95 * s if sx > 0 else 0), 360 * s), 20 * s, fill=(52, 70, 104), outline=ink, width=int(7 * s))
            d.rounded_rectangle((cx + sx * 8 * s - (0 if sx > 0 else 110 * s) - 10 * s, 340 * s, cx + sx * 8 * s + (110 * s if sx > 0 else 0) + 10 * s, 410 * s), 25 * s, fill=(240, 240, 240), outline=ink, width=int(7 * s))
    else:
        d.polygon([(cx - 125 * s, 0), (cx + 125 * s, 0), (cx + 150 * s, 330 * s), (cx - 150 * s, 330 * s)], fill=(217, 143, 168), outline=ink)
        d.line([(cx, 0), (cx, 330 * s)], fill=ink, width=int(5 * s))
        for sx in (-1, 1):
            d.rectangle((cx + sx * 55 * s - 22 * s, 325 * s, cx + sx * 55 * s + 22 * s, 380 * s), fill=(196, 138, 100), outline=ink, width=int(6 * s))
            d.ellipse((cx + sx * 60 * s - 70 * s, 360 * s, cx + sx * 60 * s + 70 * s, 415 * s), fill=(232, 111, 154), outline=ink, width=int(6 * s))
    return im

SS = 1.6  # escala de los dibujos
def body_png(kind, mouth="c", eyes="o", look=0.0, brows=0, dark=0.0, bust_only=False):
    tag = f"{kind}_{mouth}_{eyes}_{look}_{brows}_{dark}_{bust_only}"
    p = os.path.join(D3, "tex", tag + ".png")
    if os.path.exists(p): return p
    if kind == "mateo": bust = A.mateo(mouth, eyes, SS, look, brows)
    else: bust = A.gloria(mouth, eyes, SS, 0.0)
    W_, Hb = bust.size
    cut = int(495 * SS)  # el busto termina ~330 bajo el centro de la cabeza
    out = Image.new("RGBA", (W_, cut + (0 if bust_only else int(420 * SS))))
    if not bust_only: out.alpha_composite(legs(kind, W_, SS), (0, cut - int(10 * SS)))
    out.alpha_composite(bust.crop((0, 0, W_, cut)), (0, 0))
    if dark:
        sh = Image.new("RGBA", out.size, (8, 10, 16, 0)); sh.putalpha(out.getchannel("A").point(lambda v: int(v * dark))); out.alpha_composite(sh)
    out.save(p); return p

def svg_png(tag, svg, w, h): return save_tex(svg_img(svg, w, h), tag)

# ---------------------------------------------------------------- utilidades de Blender
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = RW, RH
sc.eevee.taa_render_samples = 8
sc.eevee.use_shadows = True
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -0.4
world = bpy.data.worlds.new("w"); sc.world = world
world.use_nodes = True; world.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.012, 0.02, 1); world.node_tree.nodes["Background"].inputs[1].default_value = 0.3

def mat(name, color=(0.5, 0.5, 0.5), metal=0.0, rough=0.6, emit=None, estr=0.0, img=None, alpha=False, img_emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = estr
    if img:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img); t.interpolation = "Linear"
        t.extension = "CLIP"
        nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
        if alpha: nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
        if img_emit:
            nt.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = img_emit
        m["tex"] = t.name
    m.surface_render_method = "DITHERED"
    try: m.use_transparent_shadow = True
    except Exception: pass
    return m

def set_img(m, path):
    t = m.node_tree.nodes[m["tex"]]
    if t.image.filepath != path:
        t.image.filepath = path; t.image.reload()

def box(name, loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o

def card(name, w, h, m, loc=(0, 0, 0), rotz=0.0, bottom=True):
    """Plano vertical (en XZ, mirando a -Y) con el origen abajo al centro."""
    z0 = 0 if bottom else -h / 2
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, z0), (w / 2, 0, z0), (w / 2, 0, z0 + h), (-w / 2, 0, z0 + h)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new();
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rotz); me.materials.append(m); return o

def img_card(name, path, height, loc, rotz=0.0, emit=0.15, bottom=True):
    im = Image.open(path); w = height * im.width / im.height
    m = mat("m_" + name, img=path, alpha=True, rough=0.9, img_emit=emit)
    return card(name, w, height, m, loc, rotz, bottom)

def face(o, cam_loc):
    d = Vector(cam_loc) - o.location
    o.rotation_euler = (0, 0, math.atan2(d.x, -d.y))

def light(name, kind, loc, energy, color=(1, 1, 1), size=0.5, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    elif kind in ("POINT", "SPOT"): ld.shadow_soft_size = size
    o = bpy.data.objects.new(name, ld); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return o

def show(objs, v):
    for o in objs: o.hide_render = not v

# ---------------------------------------------------------------- cabina (x: ancho, y: fondo, z: alto). Puertas en y=0, espejo en y=1.5
STEEL = mat("acero", (0.56, 0.58, 0.62), metal=0.85, rough=0.32)
STEEL2 = mat("acero2", (0.48, 0.5, 0.54), metal=0.85, rough=0.38)
FLOOR = mat("piso_cab", (0.12, 0.12, 0.13), rough=0.7)
DOORM = mat("puerta", (0.62, 0.64, 0.68), metal=0.9, rough=0.25)
CAB = []
CAB += [box("cab_piso", (0, 0.75, -0.02), (1.7, 1.6, 0.04), FLOOR), box("cab_techo", (0, 0.75, 2.42), (1.7, 1.6, 0.04), STEEL2)]
CAB += [box("cab_izq", (-0.82, 0.75, 1.2), (0.04, 1.6, 2.4), STEEL), box("cab_der", (0.82, 0.75, 1.2), (0.04, 1.6, 2.4), STEEL)]
CAB += [box("cab_fondo", (0, 1.52, 1.2), (1.7, 0.04, 2.4), STEEL)]
for x in (-0.4, 0.0, 0.4):
    CAB.append(box(f"junta{x}", (x, 1.495, 1.2), (0.01, 0.01, 2.4), mat(f"jm{x}", (0.2, 0.2, 0.22))))
CAB += [box("frente_izq", (-0.64, 0.0, 1.2), (0.36, 0.06, 2.4), STEEL), box("frente_der", (0.64, 0.0, 1.2), (0.36, 0.06, 2.4), STEEL),
        box("frente_arr", (0, 0.0, 2.3), (0.92, 0.06, 0.24), STEEL)]
CAB += [box("pasamanos", (0, 1.44, 0.95), (1.4, 0.05, 0.05), mat("pasam", (0.8, 0.8, 0.82), 1.0, 0.15))]
DOOR_L = box("puerta_izq", (-0.23, -0.012, 1.09), (0.46, 0.03, 2.18), DOORM)
DOOR_R = box("puerta_der", (0.23, -0.012, 1.09), (0.46, 0.03, 2.18), DOORM)
CAB += [DOOR_L, DOOR_R]
def doors(k):  # 0 cerradas, 1 abiertas
    DOOR_L.location.x = -0.23 - 0.44 * k; DOOR_R.location.x = 0.23 + 0.44 * k
# techo de luz
CAB.append(card("luz_techo", 1.2, 1.0, mat("luzt", (1, 1, 1), emit=(0.85, 0.92, 1.0), estr=3.0), (0, 0.75, 2.395), 0, False))
bpy.data.objects["luz_techo"].rotation_euler = (math.radians(90), 0, 0)
L_CAB = light("L_cab", "AREA", (0, 0.75, 2.3), 70, (0.85, 0.92, 1.0), 1.0)
L_RED = light("L_rojo", "POINT", (0, -0.6, 1.6), 0, (1, 0.12, 0.08), 0.4)
L_LOW = light("L_bajo", "POINT", (0, -0.1, 0.2), 0, (0.55, 0.7, 1.0), 0.2)

# pantalla LED sobre las puertas (textura dinámica)
def led_png(txt):
    def mk():
        im = Image.new("RGB", (300, 120), (14, 4, 4)); d = ImageDraw.Draw(im)
        d.text((150, 62), txt, font=font(88), fill=(255, 50, 40), anchor="mm"); return im
    return save_tex(mk(), "led_" + txt.replace(":", "_"))
LED_M = mat("led", img=led_png("0"), img_emit=2.5, rough=0.3)
LED = card("led", 0.3, 0.12, LED_M, (0, 0.034, 2.24), 0, False)
LED.rotation_euler = (0, 0, math.pi)  # mira hacia adentro de la cabina (+Y)
CAB.append(LED)

# panel de botones (a la derecha de las puertas, mirando a +Y)
def panel_png(lit7=False, lit0=True, zero=True):
    tag = f"panel_{lit7}_{lit0}_{zero}"
    def mk():
        im = Image.new("RGB", (240, 720), (168, 174, 184)); d = ImageDraw.Draw(im)
        for i, n in enumerate(["7", "6", "5", "4", "3", "2", "1"]):
            cx, cy = (70 if i % 2 == 0 else 170), 90 + (i // 2) * 150
            on = lit7 and n == "7"
            d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(255, 196, 80) if on else (64, 68, 76), outline=(27, 33, 48), width=6)
            d.text((cx, cy), n, font=font(52), fill=(40, 30, 10) if on else (235, 235, 235), anchor="mm")
        if zero:
            cx, cy = 170, 90 + 3 * 150
            d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(255, 40, 30) if lit0 else (64, 68, 76), outline=(27, 33, 48), width=6)
            d.text((cx, cy), "0", font=font(52), fill=(255, 255, 255), anchor="mm")
        return im
    return save_tex(mk(), tag)
PANEL_M = mat("panel", img=panel_png(), img_emit=0.35, rough=0.4, metal=0.3)
PANEL = card("panel", 0.16, 0.48, PANEL_M, (0.62, 0.034, 1.0), math.pi)
CAB.append(PANEL)
L_ZERO = light("L_cero", "POINT", (0.587, 0.07, 1.12), 0.12, (1, 0.15, 0.1), 0.02)

# citófono (a la izquierda de las puertas)
CITO_P = svg_png("cito", f'<rect width="300" height="420" rx="30" fill="#a9afb8" stroke="{INK}" stroke-width="10"/><circle cx="150" cy="150" r="110" fill="#7d848e" stroke="{INK}" stroke-width="6"/>' +
                 "".join(f'<circle cx="{150 + r * math.cos(math.radians(a)):.0f}" cy="{150 + r * math.sin(math.radians(a)):.0f}" r="6" fill="#1e2228"/>' for r in range(20, 100, 20) for a in range(0, 360, max(20, 360 // max(6, r // 4)))) +
                 f'<rect x="60" y="300" width="180" height="60" rx="12" fill="#2a2e36"/><text x="150" y="340" font-size="30" text-anchor="middle" fill="#e6e6e6" font-family="sans-serif" font-weight="bold">PORTERÍA</text>', 300, 420)
_c = Image.new("RGB", (300, 420), (143, 147, 155)); _c.paste(Image.open(CITO_P), (0, 0), Image.open(CITO_P)); _c.save(CITO_P.replace("cito.png", "cito_rgb.png")); CITO_P = CITO_P.replace("cito.png", "cito_rgb.png")
CITO = card("citofono", 0.2, 0.28, mat("citom", img=CITO_P, img_emit=0.25, rough=0.5, metal=0.3), (-0.62, 0.034, 1.11), math.pi)
CITO_LED_M = mat("citoled", (0.4, 0.05, 0.05), emit=(1, 0.15, 0.1), estr=0.0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=(-0.56, 0.045, 1.14)); CITO_LED = bpy.context.object; CITO_LED.data.materials.append(CITO_LED_M)
CAB += [CITO, CITO_LED]

# espejo (textura dinámica con el "reflejo")
MIR_M = mat("espejo", img=panel_png(), img_emit=0.55, rough=0.08)
MIRROR = card("espejo", 1.1, 1.3, MIR_M, (0.15, 1.485, 0.85), 0)
MIRROR.rotation_euler = (0, 0, 0)  # mira a -Y (hacia la cámara dentro de la cabina)
MIR_FRAME = box("marco_espejo", (0.15, 1.505, 1.5), (1.18, 0.02, 1.38), mat("marco", (0.85, 0.86, 0.88), 1.0, 0.2))
CAB += [MIRROR, MIR_FRAME]

# ---------------------------------------------------------------- pasillo (y negativo)
WALLC = mat("pared_pas", (0.27, 0.33, 0.26), rough=0.8)
FLOORC = mat("piso_pas", (0.25, 0.2, 0.16), rough=0.6)
COR = [box("pas_piso", (0, -7.5, -0.02), (2.4, 15, 0.04), FLOORC), box("pas_techo", (0, -7.5, 2.62), (2.4, 15, 0.04), mat("techo_pas", (0.2, 0.22, 0.2))),
       box("pas_izq", (-1.2, -7.5, 1.3), (0.04, 15, 2.6), WALLC), box("pas_der", (1.2, -7.5, 1.3), (0.04, 15, 2.6), WALLC),
       box("pas_fondo", (0, -14.9, 1.3), (2.4, 0.04, 2.6), mat("pas_f", (0.18, 0.2, 0.18)))]
DOORW = mat("puerta_apto", (0.36, 0.22, 0.14), rough=0.6)
PLATES = {}
nums = [710, 709, 708, 707, 706, 705, 704, 703]
for i, n in enumerate(nums):
    side = -1 if i % 2 == 0 else 1; y = -1.6 - (i // 2) * 3.0
    COR.append(box(f"apto{n}", (side * 1.17, y, 1.05), (0.04, 0.95, 2.1), DOORW))
    im = Image.new("RGB", (240, 110), (214, 190, 120)); dd = ImageDraw.Draw(im); dd.rectangle((0, 0, 239, 109), outline=(27, 33, 48), width=6)
    dd.text((120, 56), str(n), font=font(70), fill=(27, 33, 48), anchor="mm")
    p = save_tex(im, f"placa{n}")
    pl = card(f"placa{n}", 0.24, 0.11, mat(f"pl{n}", img=p, img_emit=0.3), (side * 1.14, y, 2.25), 0, False)
    pl.rotation_euler = (0, 0, -side * math.pi / 2)
    PLATES[n] = pl; COR.append(pl)
COR_LIGHTS = []
for i, y in enumerate((-1.5, -4.5, -7.5, -10.5, -13.5)):
    COR.append(card(f"lamp{i}", 0.5, 0.18, mat(f"lm{i}", (1, 1, 1), emit=(0.95, 1.0, 0.85), estr=4), (0, y, 2.595), 0, False))
    bpy.data.objects[f"lamp{i}"].rotation_euler = (math.radians(90), 0, 0)
    COR_LIGHTS.append((bpy.data.objects[f"lamp{i}"], light(f"Lp{i}", "AREA", (0, y, 2.5), 60, (0.95, 1.0, 0.85), 0.6)))
def cor_lights(on):
    for i, (lm, lt) in enumerate(COR_LIGHTS):
        lt.data.energy = 60 * on if i < 4 else 120 * on
        lm.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 4 * on

# ---------------------------------------------------------------- portería (en x = 20)
PX = 20.0
LOB = [box("lob_piso", (PX, 2, -0.02), (6, 6, 0.04), mat("lob_piso", (0.36, 0.33, 0.29), rough=0.6)),
       box("lob_pared", (PX, 4.0, 1.5), (6, 0.04, 3.0), mat("lob_pared", (0.31, 0.35, 0.42), rough=0.8)),
       box("lob_pared2", (PX - 2.0, 2, 1.5), (0.04, 6, 3.0), mat("lob_pared2", (0.29, 0.33, 0.4), rough=0.8)),
       box("escritorio", (PX - 0.9, 2.9, 0.55), (1.6, 0.6, 1.1), mat("madera", (0.33, 0.2, 0.12), rough=0.5)),
       box("escritorio_top", (PX - 0.9, 2.9, 1.12), (1.7, 0.7, 0.05), mat("madera2", (0.42, 0.27, 0.16), rough=0.4))]
for i, x in enumerate((-1.3, -0.6)):
    im = Image.new("RGB", (320, 240), (40, 46, 54)); dd = ImageDraw.Draw(im)
    for j in range(4):
        dd.rectangle(((j % 2) * 160 + 6, (j // 2) * 120 + 6, (j % 2) * 160 + 154, (j // 2) * 120 + 114), fill=(70, 80, 90) if j != (i + 1) else (30, 34, 40))
        dd.text(((j % 2) * 160 + 14, (j // 2) * 120 + 12), f"CAM {j + 1 + i * 4}", font=font(18), fill=(220, 220, 220))
    LOB.append(card(f"monitor{i}", 0.55, 0.42, mat(f"mon{i}", img=save_tex(im, f"mon{i}"), img_emit=1.2), (PX + x, 2.6, 1.18), 0))
im = Image.new("RGB", (420, 200), (40, 48, 60)); dd = ImageDraw.Draw(im); dd.text((210, 100), "EDIFICIO\nLOS CEDROS", font=font(54), fill=(220, 200, 140), anchor="mm", align="center")
LOB.append(card("letrero", 0.9, 0.43, mat("letrero", img=save_tex(im, "letrero"), img_emit=0.4), (PX - 0.9, 3.95, 2.1), 0))
LOB.append(box("silla", (PX - 0.9, 3.4, 0.45), (0.45, 0.45, 0.9), mat("silla", (0.1, 0.1, 0.12))))
L_LOB = light("L_lob", "AREA", (PX, 2.2, 2.8), 130, (1.0, 0.85, 0.65), 2.5)
L_LOB2 = light("L_lob2", "POINT", (PX - 0.9, 2.7, 1.6), 25, (0.6, 0.75, 1.0), 0.3)

# ---------------------------------------------------------------- personajes y utilería (recortes)
MATEO = img_card("mateo", body_png("mateo"), 1.72, (0, 0, 0), emit=0.12)
GLORIA = img_card("gloria", body_png("gloria", "s", "w"), 1.62, (0, 0, 0), emit=0.12)
PROPS = {}
PROPS["mano"] = img_card("mano", svg_png("mano", A.HAND, 220, 430), 0.22, (0, 0, 0), emit=0.2)
PALM = f'<g stroke="{INK}" stroke-width="9"><ellipse cx="160" cy="110" rx="150" ry="95" fill="#d9a582"/>' + "".join(f'<rect x="{-10 + i * 6}" y="{30 + i * 40}" width="120" height="34" rx="17" fill="#d9a582"/>' for i in range(4)) + "</g>"
PROPS["palma"] = img_card("palma", svg_png("palma", PALM, 330, 230), 0.12, (0, 0, 0), emit=0.2)
ARM = f'<g stroke="{INK}" stroke-width="9"><rect x="0" y="40" width="700" height="190" rx="60" fill="#2b2b33"/><ellipse cx="380" cy="110" rx="120" ry="70" fill="#c98e6a"/>' + "".join(f'<rect x="{290 + i * 45}" y="130" width="36" height="120" rx="18" fill="#c98e6a"/>' for i in range(4)) + "</g>"
PROPS["brazo"] = img_card("brazo", svg_png("brazo", ARM, 720, 280), 0.16, (0, 0, 0), emit=0.2)
SLIP = f'<g transform="translate(0,400)" stroke="{INK}" stroke-width="8" stroke-linejoin="round"><ellipse cx="200" cy="230" rx="190" ry="70" fill="#e86f9a"/><rect x="160" y="0" width="90" height="200" fill="#c48a64"/><path d="M60 225 Q200 70 345 215" fill="#f7a8c4"/><path d="M110 -400 L300 -400 L320 40 L90 40 Z" fill="#d98fa8"/></g>'
PROPS["chancla"] = img_card("chancla", svg_png("chancla", SLIP, 420, 720), 0.62, (0, 0, 0), emit=0.2)
# celular
PHONE_BODY = box("cel", (0, 0, 0), (0.075, 0.008, 0.155), mat("celm", (0.05, 0.05, 0.06), rough=0.3))
PHONE_M = mat("pantalla_cel", img=save_tex(A.SCENES[[s.name for s in A.SCENES].index("foto")].before, "cel_antes"), img_emit=0.55, rough=0.2)
PHONE_SCR = card("cel_scr", 0.07, 0.14, PHONE_M, (0, 0, 0), 0, False)

PROPS["cel"] = PHONE_BODY
CEL_AFTER = save_tex(A.SCENES[[s.name for s in A.SCENES].index("foto")].after, "cel_despues")
CEL_BEFORE = save_tex(A.SCENES[[s.name for s in A.SCENES].index("foto")].before, "cel_antes")

ALL_DYN = [MATEO, GLORIA] + list(PROPS.values()) + [PHONE_SCR]
cam_d = bpy.data.cameras.new("cam"); CAM = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(CAM); sc.camera = CAM

def aim(loc, target, lens=24, roll=0.0, dof=None):
    CAM.location = loc; cam_d.lens = lens
    d = Vector(target) - Vector(loc); CAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    CAM.rotation_euler.rotate_axis("Z", roll)
    if dof:
        cam_d.dof.use_dof = True; cam_d.dof.focus_distance = dof[0]; cam_d.dof.aperture_fstop = dof[1]
    else: cam_d.dof.use_dof = False

def lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def ease(k): k = min(1, max(0, k)); return k * k * (3 - 2 * k)

# ---------------------------------------------------------------- reflejo del espejo (PIL)
def mirror_png(mode, tt=0):
    """mode: 'normal' (Mateo de espaldas, borroso) | 'siete' | 'cero'."""
    tag = f"mir_{mode}"
    p = os.path.join(D3, "tex", tag + ".png")
    if os.path.exists(p): return p
    im = Image.new("RGBA", (550, 650), (78, 88, 100, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, 520, 550, 650), fill=(40, 42, 46))
    d.rounded_rectangle((430, 120, 520, 420), 10, fill=(150, 156, 166), outline=(27, 33, 48), width=5)
    btn = {}
    for i, n in enumerate(["7", "6", "5", "4", "3", "2", "1", "0"]):
        y = 150 + i * 34; btn[n] = (475, y)
        lit = mode == "cero" and n == "0"
        d.ellipse((460, y - 13, 490, y + 15), fill=(255, 40, 30) if lit else (60, 64, 70), outline=(27, 33, 48), width=3)
        d.text((475, y + 1), n, font=font(18), fill="white", anchor="mm")
    if mode == "normal":
        d.polygon([(40, 30), (140, 30), (20, 250)], fill=(120, 132, 146))
        im = im.filter(ImageFilter.GaussianBlur(4))
    else:
        b = A.mateo("s", "h", 0.95, 1.0); im.alpha_composite(b, (110, 100))
        d = ImageDraw.Draw(im); bx, by = btn["7" if mode == "siete" else "0"]
        d.line((330, 380, bx - 18, by + 2), fill=(27, 33, 48), width=40); d.line((330, 380, bx - 18, by + 2), fill=(52, 80, 122), width=28)
        d.ellipse((bx - 30, by - 16, bx + 4, by + 18), fill=(201, 142, 106), outline=(27, 33, 48), width=4)
    im.convert("RGB").save(p); return p

# ---------------------------------------------------------------- cada toma: estado de la escena en el tiempo tt
SH = {s[0]: (s[1], s[2]) for s in S.timeline}
def kk(tt, a, b): return ease((tt - a) / max(0.01, b - a))
def talk(keys, tt): return S.talking(keys, tt)
def blink_(tt, seed=0): return blink(tt, seed)
def mateo_img(mouth, eyes, look=0.0, brows=0, bust=False): set_img(MATEO.data.materials[0], body_png("mateo", mouth, eyes, look, brows, 0.0, bust))
def gloria_img(mouth, eyes, dark=0.0): set_img(GLORIA.data.materials[0], body_png("gloria", mouth, eyes, 0.0, 0, dark))

CABIN_SETS = CAB + COR
def base_state():
    show(CABIN_SETS, True); show(LOB, False); show(ALL_DYN, False); show([PHONE_SCR], False)
    for n, pl in PLATES.items(): pl.hide_render = False
    doors(1.0); cor_lights(0.0)
    L_CAB.data.energy = 70; L_CAB.data.color = (0.85, 0.92, 1.0); L_RED.data.energy = 0; L_LOW.data.energy = 0
    L_ZERO.data.energy = 0.6
    set_img(PANEL_M, panel_png(False, True, True)); set_img(MIR_M, mirror_png("normal"))
    MATEO.scale = GLORIA.scale = (1, 1, 1)

def timer(tt): return A.timer_txt(A.T(tt)) if tt >= A.R_MIN - 0.1 else "0"

def state(name, tt):
    base_state()
    st, en = SH[name]
    set_img(LED_M, led_png(timer(tt)))
    shake = sum(amp * (1 - (tt - t0) / dur) for t0, dur, amp, _ in A.HITS if t0 <= tt < t0 + dur) * 0.0012
    jit = (shake * math.sin(tt * 97), shake * math.cos(tt * 71))
    def AIM(loc, tgt, lens=24, dof=None):
        aim((loc[0] + jit[0], loc[1], loc[2] + jit[1]), tgt, lens, 0, dof)

    if name == "llegada":
        if tt < A.R_CERO1:
            doors(0.0); set_img(LED_M, led_png("0"))
            k = kk(tt, st, A.R_CERO1)
            AIM(lerp((0.62, 0.5, 1.12), (0.62, 0.4, 1.14), k), (0.62, 0.03, 1.2), 35)
        else:
            doors(ease((tt - A.R_CERO1) / 1.3))
            k = kk(tt, A.R_CERO1, en); AIM(lerp((0.0, 1.35, 1.6), (0.0, 1.2, 1.58), k), (0, -3, 1.45), 22)
    elif name in ("citofono1", "citofono2"):
        on = talk([k for k, *_ in [i for i in S.scene(name)[3]]], tt) or int(tt * 4) % 2 == 0
        CITO_LED_M.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6 if on else 0.3
        k = kk(tt, st, en)
        if name == "citofono1": AIM(lerp((-0.6, 0.5, 1.25), (-0.6, 0.44, 1.25), k), (-0.62, 0.03, 1.25), 35)
        else: AIM(lerp((-0.3, 1.4, 1.7), (-0.31, 1.3, 1.7), k), (-0.3, 0.03, 1.7), 24)
    elif name == "porteria":
        show(CABIN_SETS, False); show(LOB, True); MATEO.hide_render = False
        MATEO.location = (PX + 0.6, 2.3, 0); mateo_img("s", "c" if blink_(tt) else "o", -0.6)
        k = kk(tt, st, en); loc = lerp((PX + 0.2, -1.2, 1.55), (PX + 0.45, -0.3, 1.5), k)
        AIM(loc, (PX + 0.1, 2.6, 1.3), 24); face(MATEO, loc)
    elif name == "panel7":
        t7 = S.word("n3", "séptimo")
        set_img(PANEL_M, panel_png(tt >= t7 - 0.15, False, False)); L_ZERO.data.energy = 0
        h = PROPS["mano"]; h.hide_render = False
        k = ease((tt - (t7 - 0.8)) / 0.6)
        h.location = (0.653, 0.07 + 0.1 * (1 - k), 1.2 - 0.16 * (1 - k)); h.rotation_euler = (0, 0, math.pi)
        AIM(lerp((0.62, 0.45, 1.25), (0.61, 0.33, 1.32), kk(tt, st, en)), (0.6, 0.03, 1.32), 35)
    elif name == "pantalla":
        AIM(lerp((0.0, 0.62, 2.12), (0.0, 0.5, 2.16), kk(tt, st, en)), (0, 0.03, 2.24), 35)
    elif name == "mateo_risa":
        MATEO.hide_render = False; MATEO.location = (0.4, 0.45, 0)
        tkk = talk(["mt1"], tt); mateo_img("w" if tkk else "s", "c" if blink_(tt) else "o", 0.8)
        h = PROPS["mano"]; h.hide_render = False
        dy = 0.03 * abs(math.sin(tt * 11)); h.location = (0.653, 0.07 + dy, 1.2); h.rotation_euler = (0, 0, math.pi)
        loc = lerp((-0.45, 1.35, 1.6), (-0.4, 1.25, 1.6), kk(tt, st, en)); AIM(loc, (0.45, 0.2, 1.35), 26); face(MATEO, loc)
    elif name == "pasillo":
        t0 = st; on = 1.0 if (tt - t0) > 0.8 or int(tt * 20) % 3 else 0.0
        cor_lights(on)
        tw = [S.word("n5", "diez"), S.word("n5", "nueve"), S.word("n5", "ocho")]
        for i, n in enumerate(nums):
            PLATES[n].hide_render = not (tt >= (tw[i] - 0.1 if i < 3 else tw[2] + 0.4 + 0.2 * (i - 3)))
        k = kk(tt, st, en); AIM(lerp((0.0, 1.3, 1.6), (0.0, 0.55, 1.55), k), (0, -8, 1.45), 22)
    elif name == "gloria_lejos":
        cor_lights(1.0)
        if tt >= A.R_GLORIA - 0.3:
            GLORIA.hide_render = False
            k = kk(tt, A.R_GLORIA - 0.3, en)
            GLORIA.location = (0.0, -12.5 + 8.0 * k, 0.03 * abs(math.sin(tt * 4)))
            gloria_img("s", "w", 0.85 if k < 0.5 else 0.6)
        k = kk(tt, st, en); loc = lerp((0.0, 0.55, 1.55), (0.0, 0.35, 1.5), k); AIM(loc, (0, -8, 1.3), lerp((22,), (30,), k)[0]); face(GLORIA, loc)
    elif name == "gloria_cerca":
        cor_lights(1.0); L_LOW.data.energy = 25
        GLORIA.hide_render = False; GLORIA.location = (0.0, -0.45, 0)
        tkk = talk(["g1"], tt); gloria_img("o" if tkk else "s", "w", 0.45)
        loc = lerp((0.0, 1.15, 1.45), (0.0, 1.0, 1.45), kk(tt, st, en)); AIM(loc, (0, -0.45, 1.35), 26); face(GLORIA, loc)
    elif name in ("tapar", "mateo_quieto", "mateo_brazo"):
        MATEO.hide_render = False; MATEO.location = (0.1, 1.05, 0)
        loc = lerp((0.05, 0.12, 1.6), (0.06, 0.2, 1.6), kk(tt, st, en))
        if name == "tapar":
            tb, tp = S.word("n7", "boca"), S.word("n7", "tapas")
            mateo_img("o" if tt >= tb else "c", "o", 0.0)
            if tt >= tp - 0.15:
                p = PROPS["palma"]; p.hide_render = False; k = ease((tt - tp + 0.15) / 0.2)
                p.location = (0.1 + 0.4 * (1 - k), 0.98, 1.42); face(p, loc)
        elif name == "mateo_quieto":
            L_CAB.data.color = (0.7, 0.82, 1.0); L_CAB.data.energy = 55
            br = 1 + 0.01 * math.sin(tt * 3); MATEO.scale = (br, 1, br)
            mateo_img("f", "w", 0.0)
            loc = lerp((0.05, 0.25, 1.55), (0.08, 0.42, 1.56), kk(tt, st, en))
        else:
            tkk = talk(["mt2"], tt); mateo_img("o" if tkk else "f", "h", 0.0, -3)
            a = PROPS["brazo"]; a.hide_render = False; a.location = (0.02, 0.5, 1.08); face(a, loc)
        AIM(loc, (0.1, 1.05, 1.45), 30); face(MATEO, loc)
    elif name == "foto":
        set_img(PHONE_M, CEL_AFTER if tt >= S.word("n8", "WhatsApp") - 0.2 else CEL_BEFORE); PHONE_SCR.hide_render = False
        PHONE_BODY.hide_render = False
        buzz = 0.004 * math.sin(tt * 90) if S.word("n8", "WhatsApp") - 0.7 <= tt < S.word("n8", "WhatsApp") else 0
        PHONE_BODY.location = (0.0 + buzz, 1.0, 1.45); PHONE_BODY.rotation_euler = (math.radians(-12), 0, math.radians(3))
        PHONE_SCR.location = (0.0 + buzz, 1.006, 1.45); PHONE_SCR.rotation_euler = (math.radians(12), 0, math.pi + math.radians(3))
        if tt < A.R_SOLO - 0.9: loc = lerp((0.0, 1.45, 1.5), (0.0, 1.4, 1.5), kk(tt, st, A.R_SOLO - 0.9)); tgt = (0, 1.0, 1.45); lens = 55
        elif tt < A.R_SOLO: loc = (0.0, 1.4, 1.5); tgt = (0, 1.0, 1.45); lens = 55
        else: loc = (0.0, 1.22, 1.47); tgt = (0, 1.0, 1.457); lens = 45
        AIM(loc, tgt, lens, ((Vector(loc) - Vector(tgt)).length, 5.6))
    elif name == "espejo":
        L_CAB.data.energy = 60
        MATEO.hide_render = False; MATEO.location = (-0.38, 0.8, 0); mateo_img("f", "o", 0.0)
        set_img(MIR_M, mirror_png("siete" if tt < A.R_CERO2 else "cero"))
        if tt < A.R_CERO2 - 1.3: k = kk(tt, A.R_SIETE, A.R_CERO2 - 1.3); loc = lerp((-0.05, 0.0, 1.55), (0.0, 0.15, 1.55), k); tgt = (0.0, 1.5, 1.45); lens = 22
        elif tt < A.R_CERO2: loc = (0.0, 0.15, 1.55); tgt = (0.0, 1.5, 1.45); lens = 22
        else:
            loc = (0.35, 0.75, 1.4); tgt = (0.5, 1.5, 1.4); lens = 30; L_RED.location = (0, 1.0, 1.4); L_RED.data.energy = 30
        AIM(loc, tgt, lens); face(MATEO, loc)
    elif name == "pie":
        doors(1.0); cor_lights(0.7)
        f = PROPS["chancla"]; f.hide_render = False
        k = kk(tt, A.R_PIE - 0.4, A.R_PIE + 0.8)
        f.location = (0.0, -0.9 + 0.75 * k, 0.0); f.rotation_euler = (0, 0, 0)
        AIM((0.0, 0.9, 0.55), (0.0, -0.3, 0.15), 24)
    elif name == "gloria2":
        cor_lights(0.6); L_RED.location = (0.0, 0.6, 1.7); L_RED.data.energy = 60
        L_CAB.data.color = (1.0, 0.5, 0.45)
        GLORIA.hide_render = False; GLORIA.location = (0.0, -0.3, 0)
        tkk = talk(["g2"], tt); gloria_img("o" if tkk else "s", "w", 0.0)
        k = kk(tt, st, en); loc = lerp((0.0, 1.1, 1.5), (0.0, 0.55, 1.5), k); AIM(loc, (0, -0.3, 1.42), lerp((24,), (34,), k)[0]); face(GLORIA, loc)
    elif name == "final":
        cor_lights(1.0); AIM((0.0, 1.3, 1.6), (0, -3, 1.45), 22, (0.4, 0.5))

# ---------------------------------------------------------------- postproducción (PIL) y salida
FONT_CAP = font(64)
def post(raw, tt):
    sc_ = next((s for s in A.SCENES if s.st <= tt < s.en), A.SCENES[-1])
    fr = raw.convert("RGB").resize((W, H), Image.BICUBIC)
    # brillo suave (bloom)
    hi = fr.point(lambda v: max(0, v - 215) * 2).filter(ImageFilter.GaussianBlur(18))
    fr = ImageChops.add(fr, hi).convert("RGBA")
    tint = motor.TINTS.get(sc_.name)
    if tint: fr.alpha_composite(Image.new("RGBA", (W, H), (tint[0], tint[1], tint[2], tint[3] // 2)))
    fr.alpha_composite(motor.VIG)
    for t0, dur, amp, col in A.HITS:
        if t0 <= tt < t0 + 0.25: fr.alpha_composite(Image.new("RGBA", (W, H), col + (int(150 * (1 - (tt - t0) / 0.25)),)))
    if sc_.name == "porteria":
        big = Image.new("RGBA", (BW, BH)); label(big, "2:14 a. m.", 120, 58, a=min(1, (tt - sc_.st) / 0.5)); fr.alpha_composite(big.resize((W, H)))
    if sc_.name == "pie":
        d = ImageDraw.Draw(fr); d.rounded_rectangle((W / 2 - 110, 90, W / 2 + 110, 190), 14, fill=(18, 7, 7), outline=(27, 33, 48), width=6)
        d.text((W / 2, 140), A.timer_txt(A.T(tt)), font=font(74), fill=(255, 50, 40), anchor="mm")
    if sc_.name == "final":
        cards = A.SCENES[-1]
        im = Image.new("RGBA", (BW, BH), (0, 0, 0, 0))
        im = final_cards(im, cards.cA, cards.cB, A.R_A, A.R_B, A.R_COMENTA, tt)
        fr.alpha_composite(im.resize((W, H), Image.BICUBIC))
    for w, a, b, col in A.CAPS:
        if a <= tt < b:
            ImageDraw.Draw(fr).text((W / 2, H * 0.80), w, font=FONT_CAP, fill=col, anchor="mm", stroke_width=9, stroke_fill=(15, 15, 25)); break
    t = A.tag(tt)
    if t: ImageDraw.Draw(fr).text((W / 2, H * 0.80 - 62), t, font=font(34), fill=(230, 230, 240), anchor="mm", stroke_width=6, stroke_fill=(15, 15, 25))
    return fr.convert("RGB")

def render_at(tt, path):
    sc_ = next((s for s in S.timeline if s[1] <= tt < s[2]), S.timeline[-1])
    state(sc_[0], tt)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)

if __name__ == "__main__":
    import time
    if ARGS and ARGS[0] == "--test":
        for x in ARGS[1:]:
            t = float(x); p = os.path.join(D3, "test", f"raw_{t:06.2f}.png")
            t0 = time.time(); render_at(t, p); print("t", t, round(time.time() - t0, 1), "s", flush=True)
            post(Image.open(p), t).save(os.path.join(D3, "test", f"f_{t:06.2f}.png"))
    elif ARGS and ARGS[0] == "--render":
        n = int(S.total * FPS3); t_start = time.time()
        part = [int(a) for a in ARGS[1:3]] if len(ARGS) >= 3 else [0, 1]
        for i in range(part[0], n, part[1]):
            p = os.path.join(D3, "raw", f"{i:05d}.png")
            if os.path.exists(p): continue
            render_at(i / FPS3, p)
            if i % 48 == 0: print("fotograma", i, "/", n, round(time.time() - t_start), "s", flush=True)
        print("render listo")
    elif ARGS and ARGS[0] == "--encode":
        n = int(S.total * FPS3)
        audio = A.build_audio()
        out = os.path.join(A.D, "el-ascensor-3d.mp4")
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS3), "-i", "-",
                               "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                               "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(n):
            pr.stdin.write(post(Image.open(os.path.join(D3, "raw", f"{i:05d}.png")), i / FPS3).tobytes())
        pr.stdin.close(); pr.wait(); print("listo", out)
