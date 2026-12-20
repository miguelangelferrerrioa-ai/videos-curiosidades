# Vídeo 48 «Los 8.000 bitcoins enterrados en un vertedero» — Blender cine, cámara documental.
# Vertedero de Newport (Gales): colinas de basura con bolsas negras, cajas, neumáticos y bidones bajo un cielo gris, valla y focos.
# El disco duro medio enterrado. Casa (x=300): escritorio con un PC viejo y el disco. Monedas doradas (x=340). Mazo (x=360).
# Paneles solares sobre el vertedero sellado (plano «solar»).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortos_comun import *

random.seed(48); rnd = random.Random(48)
INT = PLANO in ('casa', 'ordenador', 'cifra', 'juicio')
if INT: hdri('cabin', 0.35, rot=1.0); niebla(0.02, '#2e2a26', ancho=40)
elif PLANO in ('final',): hdri('dikhololo_sunset', 2.6, rot=2.4, sol=(9, 250, 3.5, (1.0, 0.6, 0.35))); niebla(0.008, '#6a5a50')
else: hdri('misty_farm_road', 1.8, rot=0.8, sol=(24, 140, 3.2, (0.95, 0.95, 1.0))); niebla(0.006, '#9a9ea0')

M_TIERRA = pbr('brown_mud_dry', 3, respaldo='#5a4a3a'); M_BOLSA = mat_ruido('bolsa', '#0c0c0e', '#222226', 3, 0.7, 0.6)
M_BOLSA_A = mat_ruido('bolsa_a', '#1a2a4a', '#2a3a5a', 3, 0.7, 0.5); M_METAL = mat('metal', '#9a9ca0', 0.3, 1.0); M_ALU = mat('alu', '#c8cacc', 0.25, 1.0)
M_ETIQ = mat('etiq', '#e8e8e8', 0.6); M_NEGRO = mat('negro', '#101010', 0.5); M_ORO = mat('oro', '#d8a838', 0.25, 1.0)
M_PANEL = mat('panel', '#0e1a30', 0.15, 0.3); M_MARCO_P = mat('marco_p', '#b8bcc0', 0.3, 0.9); M_PANT = mat_luz('pantalla', '#7ab8ff', 1.4)
M_MADERA = pbr('fine_grained_wood', 1.5, tinte='#7a4a2a', respaldo='#5a3a22'); M_BEIGE = mat('beige_pc', '#cfc6b0', 0.6)

# ---------- vertedero ----------
def alt(x, y): return 7 * max(0, noise.noise(Vector((x * 0.012, y * 0.012, 0))) + 0.25) + 0.25 * noise.noise(Vector((x * 0.05, y * 0.05, 3)))
suelo(terreno('vertedero', 400, 320, alt, M_TIERRA))
from mathutils import noise as _n
_bolsa = {}
def bolsa(c, s, m):
    k = m.name
    if k not in _bolsa:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); o = bpy.context.object
        for v in o.data.vertices: v.co *= 1 + 0.18 * _n.noise(v.co * 2.3)
        o.data.materials.append(m); suave(o); _bolsa[k] = o.data; bpy.data.objects.remove(o)
    o = obj('bolsa', _bolsa[k], c, rnd.uniform(0, 6.3), s); o['asentar'] = 1; return o
for k in range(700):
    x, y = (rnd.uniform(-70, 70), rnd.uniform(-20, 110)) if k > 250 else (rnd.uniform(-12, 16), rnd.uniform(-8, 20))
    if abs(x) < 3 and -14 < y < -2: continue
    r = rnd.uniform(0.35, 0.6); bolsa((x, y, alt(x, y) + 0.05), (r, r * rnd.uniform(0.8, 1.1), r * 0.7), M_BOLSA if rnd.random() < 0.8 else M_BOLSA_A)
for k in range(110):
    x, y = rnd.uniform(-50, 50), rnd.uniform(-10, 80)
    modelo(rnd.choice(('cardboard_box_01', 'old_tyre', 'Barrel_01', 'metal_trash_can', 'propane_tank', 'wooden_crate_01')), (x, y, alt(x, y)),
           (rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.5), rnd.uniform(0, 6.3)), rnd.uniform(0.8, 1.1))
for k in range(10): modelo('modular_chainlink_fence', (-30 + k * 6, -24, alt(-30 + k * 6, -24)), (0, 0, 0), 1.0)
for x in (-20, 22): modelo('flood_lights', (x, -18, alt(x, -18)), (0, 0, math.pi), 1.0)
cartel('aviso', (8, -23.6, 2.6), 3.2, 1.2, mat('verde_c', '#1e4a2e', 0.5), [('NEWPORT', 0.4, -0.4), ('LANDFILL SITE', 0.24, -0.85)], mat('blanco', '#f0f0f0', 0.5))
# disco duro: carcasa de aluminio, etiqueta y conector
DISCO = vacio('disco', (0.6, -8, alt(0.6, -8) + 0.06)); DISCO['asentar'] = 0; DISCO.rotation_euler = (0.25, -0.15, 0.6)
caja('hd', (0, 0, 0), (0.102, 0.147, 0.026), M_ALU, padre=DISCO); caja('etq', (0, 0.02, 0.026), (0.08, 0.07, 0.001), M_ETIQ, padre=DISCO)
caja('conector', (0, -0.075, 0.006), (0.06, 0.006, 0.012), M_NEGRO, padre=DISCO)
cilindro('eje', (0, -0.03, 0.026), 0.012, 0.002, M_METAL, 16, DISCO)
for h in DISCO.children_recursive: h['asentar'] = 0
# paneles solares (vertedero sellado)
SOLAR = []
for i in range(-6, 7):
    for j in range(0, 9):
        x, y = i * 6, j * 9
        P = vacio('panel', (x, y, alt(x, y) + 2.5)); P['asentar'] = 0; P.rotation_euler = (math.radians(-25), 0, 0)
        caja('p', (0, 0, 0), (5.6, 3.2, 0.06), M_PANEL, padre=P); caja('m', (0, 0, -0.04), (5.7, 3.3, 0.05), M_MARCO_P, padre=P)
        SOLAR.append(P)
CESPED = terreno('sellado', 600, 120, lambda x, y: alt(x, y) + 1.3, pbr('leafy_grass', 6, respaldo='#5a7040'), loc=(0, 0, 0))   # tapa la basura; no es SUELO (no asienta nada)
# ---------- casa (x = 300) ----------
HX = 300
sala(HX, 6, 6, 2.6, pbr('dirty_carpet', 2, respaldo='#5a5048'), pbr('decrepit_wallpaper', 2, respaldo='#8a7a5a'), luz=(140, (1.0, 0.85, 0.65)))
ME = modelo('metal_office_desk', (HX, 2.0, 0), (0, 0, math.pi), 1.0); TZ = tope(ME)
PC = vacio('pc', (HX - 0.3, 2.1, TZ)); PC['asentar'] = 0
caja('torre', (0.75, 0, 0), (0.2, 0.45, 0.42), M_BEIGE, padre=PC); caja('monitor', (0, 0.05, 0), (0.42, 0.38, 0.36), M_BEIGE, padre=PC)
caja('pantalla', (0, -0.145, 0.05), (0.34, 0.01, 0.26), M_PANT, padre=PC); caja('teclado', (0, -0.38, 0), (0.45, 0.16, 0.03), M_BEIGE, padre=PC)
for h in PC.children_recursive: h['asentar'] = 0
DISCO2 = vacio('disco2', (HX + 0.15, 1.75, TZ + 0.001)); DISCO2['asentar'] = 0; DISCO2.rotation_euler.z = 0.5
caja('hd2', (0, 0, 0), (0.102, 0.147, 0.026), M_ALU, padre=DISCO2); caja('etq2', (0, 0.02, 0.026), (0.08, 0.07, 0.001), M_ETIQ, padre=DISCO2)
for h in DISCO2.children_recursive: h['asentar'] = 0
for k in range(5): modelo('cardboard_box_01', (HX - 2.2 + (k % 3) * 0.6, -1.8 + (k // 3) * 0.6, 0), (0, 0, rnd.uniform(-0.3, 0.3)), 1.0)
for k in range(3): bolsa((HX + 2.0 + k * 0.5, -2.0, 0.3), (0.35, 0.3, 0.32), M_BOLSA)
modelo('desk_lamp_arm_01', (HX - 0.9, 2.3, TZ), (0, 0, 2.3), 1.0, asentar=False)
# monedas (x = 340) y mazo (x = 360)
CX = 340
suelo(caja('mesa_m', (CX, 0, -0.05), (6, 6, 0.05), mat('negro_m', '#0a0a0a', 0.4)))
MONEDAS = []
for k in range(140):
    r = rnd.gauss(0, 0.35); a = rnd.uniform(0, 6.3); h = max(0, 0.5 - abs(r)) * 0.7
    m = cilindro('moneda', (CX + r * math.cos(a), r * math.sin(a), h + rnd.uniform(0, 0.05)), 0.06, 0.008, M_ORO, 32); m.rotation_euler = (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0)
    m['asentar'] = 0
for k in range(6): texto('\u20bf', (CX - 0.25 + k * 0.1, -0.3 + (k % 2) * 0.08, 0.009 + 0.0), 0.08, M_NEGRO, rx=0, extr=0.001)
bpy.ops.object.light_add(type='AREA', location=(CX + 0.5, -0.6, 1.2)); l = bpy.context.object; l.data.energy = 140; l.data.size = 0.8; l.rotation_euler = (0.9, 0, 0.6)
JX = 360
suelo(caja('mesa_j', (JX, 0, -0.05), (4, 4, 0.05), M_MADERA))
MAZO = vacio('mazo', (JX, 0, 0.0)); MAZO['asentar'] = 0
cilindro('base_m', (0, 0, 0), 0.09, 0.03, M_MADERA, 32, MAZO)
CAB = vacio('cab', (JX + 0.02, 0.0, 0.25)); CAB['asentar'] = 0
cab = cilindro('cab_m', (0, 0, -0.1), 0.045, 0.2, mat('madera_o', '#3a2010', 0.4), 24, CAB); CAB.rotation_euler = (0, math.pi / 2, 0.3)
cilindro('mango_m', (0.0, 0, 0.0), 0.014, 0.3, mat('madera_o', '#3a2010', 0.4), 12, CAB).rotation_euler = (math.pi / 2, 0, 0)
bpy.ops.object.light_add(type='SPOT', location=(JX + 0.6, -0.8, 1.4)); l = bpy.context.object; l.data.energy = 400; l.data.spot_size = 0.9; l.rotation_euler = (0.9, 0, 0.6)

PLANOS = {
    'gancho':     dict(dur=4.0, cam=lambda k, t: (V(0.95, -8.55, alt(0.6, -8) + 0.28).lerp(V(0.85, -8.38, alt(0.6, -8) + 0.22), k), V(0.6, -8, alt(0.6, -8) + 0.06), 40), sol_rel=130, f=1.6),
    'casa':       dict(dur=4.0, cam=lambda k, t: (V(HX - 2.4, -2.4, 1.6), V(HX + 0.2, 1.8, 0.9), 26), sol_rel=None, f=2.4, fija=1),
    'ordenador':  dict(dur=4.0, cam=lambda k, t: (V(HX + 0.6, 1.05, TZ + 0.4), V(HX + 0.12, 1.8, TZ + 0.05), 38), sol_rel=None, f=1.8, fija=1),
    'cifra':      dict(dur=3.0, cam=lambda k, t: (V(CX + 0.9, -1.0, 0.7), V(CX, 0, 0.18), 40), sol_rel=None, f=2.0, fija=1),
    'vertedero':  dict(dur=4.0, cam=lambda k, t: (V(-6, -14, alt(-6, -14) + 5.5), V(2, 12, alt(2, 12)), 28), sol_rel=80, f=2.8, fija=1),
    'excavadora': dict(dur=5.0, cam=lambda k, t: (V(-14 + 10 * k, -12, alt(-14 + 10 * k, -12) + 4.5), V(-6 + 10 * k, 14, alt(-6 + 10 * k, 14)), 28), sol_rel=70, f=2.8),
    'juicio':     dict(dur=4.0, cam=lambda k, t: (V(JX + 0.5, -0.5, 0.32), V(JX, 0, 0.12), 40), sol_rel=None, f=1.8, fija=1),
    'solar':      dict(dur=4.0, cam=lambda k, t: (V(-8, -20, alt(-8, -20) + 4.5), V(6, 40, alt(6, 40) + 1.0), 30), sol_rel=50, f=2.8, fija=1),
    'final':      dict(dur=4.0, cam=lambda k, t: (V(1.2, -9.1, alt(0.6, -8) + 0.45), V(0.6, -8, alt(0.6, -8) + 0.05), 35), sol_rel=150, f=1.8, fija=1),
}
def actualiza(t, k, PL):
    p = PLANO
    for P in SOLAR: P.location.z = alt(P.location.x, P.location.y) + 2.5 if p == 'solar' else -9999
    CESPED.location.z = 0 if p == 'solar' else -9999
    CAB.location.z = 0.25 + 0.06 * abs(math.sin(t * 2.0)) if p == 'juicio' else 0.25
if PLANO in ('vertedero', 'excavadora'): None
renderizar(PLANOS, actualiza)
