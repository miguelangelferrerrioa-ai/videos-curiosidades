# Portadas nuevas de los 7 Shorts del vídeo 35 (2026-12-21): la escena de cada dato en versión noche #0B1220 con niebla azul,
# contraluz cian #38BDF8 + luz fría suave del lado contrario, encuadre vertical cerrado y el ojo del canal integrado
# en una superficie de la escena (calco, nunca sello en la esquina). El texto va encima con motor/d35/portada_cortos_texto.py.
# Uso: blender -b -P motor/d35/portada_cortos.py -- <dato[,dato…]|todos> <salida_dir> [escala]
import bpy, sys, os, importlib, math
from mathutils import Vector
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'd20')); sys.path.insert(0, AQUI)
import lib

CIAN, FRIO = '#38BDF8', '#9fc4ff'
OJO_IMG = os.path.join(os.path.dirname(AQUI), 'ojo_calco.png')
# cam/mira/lente vertical; ojo = (x, y) en el encuadre (-0.5…0.5, y arriba) → se pega en la superficie que hay ahí,
# o ojo_p = (punto, normal) explícito; tam = lado del calco en m; pared = y de una pared oscura detrás (interiores).
P = {
    '05': dict(cam=(40.55, -1.25, 1.25), mira=(40.0, 0.1, 1.0), lens=30, ojo=(0.0, 0.3), tam=0.5, pared=0.55, rim=(0.9, 1.4)),
    '02': dict(cam=(0.03, -0.15, 1.04), mira=(0.0, 0.0, 0.865), lens=40, ojo=(0.0, 0.3), tam=0.11, pared=0.42, rim=(0.3, 0.5), dof=4.0, sin_tapa=True),
    '04': dict(cam=(0.05, -0.8, 1.1), mira=(-0.3, 0.0, 1.05), lens=30, ojo=(0.0, 0.3), tam=0.4, pared=0.5, rim=(0.8, 1.4),
               extra=[('POINT', (-0.4, -0.05, 1.05), 30, '#60ff90')]),
    '09': dict(cam=(0.45, -0.6, 1.25), mira=(-0.05, 0.12, 0.9), lens=26, ojo=(0.0, 0.3), tam=0.5, pared=0.6, rim=(0.9, 1.5)),
    '01': dict(cam=(7.0, 25.0, 1.2), mira=(0.0, 8.0, 7.0), lens=22, ojo=(-0.05, 0.1), tam=5.0, pared=None, rim=(14, 16), rim_k=0.0, sol=2.0, mundo=0.12, exterior=True),
    '08': dict(cam=(0.02, -0.3, 0.19), mira=(-0.05, -0.07, 0.045), lens=40, ojo_p=((-0.07, -0.1, 0.0405), (0, 0, 1)), tam=0.08, pared=None, rim=(0.3, 0.3), exterior=True),
    '06': dict(cam=(40.85, -0.75, 1.25), mira=(40.0, 0.44, 1.55), lens=28, ojo_p=((40.0, 0.437, 1.75), (0, -1, 0)), tam=0.55, pared=None, rim=(0.8, 1.2),
               limpia=0.32, luces=0.03, relleno=0.3, mundo=0.04),
}

def mat_ojo(emision=4.0):
    m = bpy.data.materials.new('ojo_portada'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    bs = N['Principled BSDF']; bs.inputs['Roughness'].default_value = 0.5
    im = N.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(OJO_IMG, check_existing=True); im.extension = 'CLIP'
    ti = N.new('ShaderNodeMixRGB'); ti.blend_type = 'MULTIPLY'; ti.inputs['Fac'].default_value = 1.0; ti.inputs['Color2'].default_value = (*lib.hx(CIAN), 1)
    L.new(im.outputs['Color'], ti.inputs['Color1']); L.new(ti.outputs[0], bs.inputs['Base Color']); L.new(im.outputs['Alpha'], bs.inputs['Alpha'])
    L.new(ti.outputs[0], bs.inputs['Emission Color']); fm = N.new('ShaderNodeMath'); fm.operation = 'MULTIPLY'; fm.inputs[1].default_value = emision
    L.new(im.outputs['Alpha'], fm.inputs[0]); L.new(fm.outputs[0], bs.inputs['Emission Strength'])
    try: m.blend_method = 'HASHED'
    except Exception: pass
    return m

def calco(c, tam, normal, m):
    bpy.ops.mesh.primitive_plane_add(size=tam, location=c); o = bpy.context.object; o.name = 'ojo_calco'
    o.rotation_euler = Vector(normal).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m); return o

def rayo(desde, d):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene; o_ = Vector(desde)
    for _ in range(8):
        ok, loc, nor, i_, ob, *_ = sc.ray_cast(dg, o_, d)
        if not ok: return None, None
        if ob.name.startswith(('niebla', 'ojo_calco')) or 'vid' in ob.name or 'cupula' in ob.name: o_ = loc + d * 0.01; continue
        if nor.dot(d) > 0: nor = -nor
        return loc, nor
    return None, None

def portada(d, salida, esc):
    mod = importlib.import_module(f'd{d}'); lib._mats.clear(); lib._modelos.clear(); mod.build()
    sc = bpy.context.scene; cfg = P[d]
    cam_p, mira = Vector(cfg['cam']), Vector(cfg['mira']); dist = (mira - cam_p).length
    # noche: las luces cálidas de la escena se quedan en un resto; cielo/fondo azul noche; niebla azul alrededor del sujeto
    for o in list(sc.objects):
        if o.type == 'LIGHT': o.data.energy *= cfg.get('luces', 0.12)
    lib.hdri('lakeside_night', cfg.get('mundo', 0.35 if cfg.get('exterior') else 0.2), rot=0.6, fondo='#1c2c50', fondo_fuerza=1.3)
    bpy.ops.mesh.primitive_cube_add(size=1, location=mira); nb = bpy.context.object; nb.name = 'niebla_p'
    tamn = max(6.0, dist * 6); nb.scale = (tamn, tamn, tamn)
    m = bpy.data.materials.new('niebla_p'); m.use_nodes = True; N = m.node_tree.nodes; N.remove(N['Principled BSDF'])
    v = N.new('ShaderNodeVolumePrincipled'); m.node_tree.links.new(v.outputs[0], N['Material Output'].inputs['Volume'])
    v.inputs['Density'].default_value = 0.05 / max(0.5, dist) ** 0.7; v.inputs['Color'].default_value = (*lib.hx('#22324f'), 1); v.inputs['Anisotropy'].default_value = 0.6
    nb.data.materials.append(m)
    if cfg.get('sin_tapa'):   # la placa de Petri abierta: sin la tapa de vidrio que refleja y tapa el moho
        for o in list(sc.objects):
            if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == 'vidrio' and o.location.xy.length < 0.06: bpy.data.objects.remove(o)
    if cfg.get('pared') is not None:   # pared oscura detrás: cierra el plano y recibe el ojo
        lib.caja((mira.x, cfg['pared'] + 0.05, mira.z), (8, 0.1, 6), lib.mat_ruido('pared_noche', '#1a1e26', '#2a303a', 8, 0.85, 0.4), nombre='pared_p')
    # contraluz cian detrás del sujeto (opuesto a la cámara) + luz fría suave desde el lado contrario, delante
    h = mira - cam_p; h.z = 0; h.normalize(); der = Vector((h.y, -h.x, 0)); k = (dist / 1.5) ** 2
    lr, la = cfg['rim']
    for s, e in ((1, 1.0), (-1, 0.6)):
        lib.luz('SPOT', mira + h * lr + der * s * lr * 0.8 + Vector((0, 0, la)), 900 * e * k * cfg.get('rim_k', 1.0), CIAN, mira=mira, spot_size=1.0, spot_blend=0.7, shadow_soft_size=0.05 * dist)
    lib.luz('AREA', mira - h * dist * 0.8 - der * dist * 0.9 + Vector((0, 0, dist * 0.4)), 60 * k * cfg.get('relleno', 1.0), FRIO, mira=mira, size=dist)
    if cfg.get('sol'):   # exterior: contraluz cian como sol (sin foco visible en la niebla)
        sl = lib.luz('SUN', mira, cfg['sol'], CIAN); sl.rotation_euler = (-(h + Vector((0, 0, 0.5)))).to_track_quat('-Z', 'Y').to_euler(); sl.data.angle = 0.03
    for t_, pos, en, col in cfg.get('extra', []): lib.luz(t_, pos, en, col)
    for o in sc.objects:
        if o.type == 'LIGHT': o.visible_camera = False
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, int(100 * esc)
    c = lib.camara(cam_p, mira, cfg['lens'], 'cam_portada'); c.data.dof.use_dof = True; c.data.dof.aperture_fstop = cfg.get('dof', 2.8); c.data.dof.focus_distance = dist
    # el ojo: en la superficie del encuadre que hay en (x, y), o en el punto dado
    if 'ojo_p' in cfg: pt, nr = Vector(cfg['ojo_p'][0]), Vector(cfg['ojo_p'][1])
    else:
        bpy.context.view_layer.update(); fr = [c.matrix_world @ p for p in c.data.view_frame(scene=sc)]   # 0 sup-der, 1 inf-der, 2 inf-izq, 3 sup-izq
        x, y = cfg['ojo']; arriba = (fr[0] + fr[3]) / 2; abajo = (fr[1] + fr[2]) / 2; cen = (arriba + abajo) / 2
        q = cen + (arriba - abajo) * y + (fr[0] - fr[3]) * x; dd = (q - c.matrix_world.translation).normalized()
        pt, nr = rayo(c.matrix_world.translation, dd)
        if pt is None or (pt - cam_p).length > 3 * dist: pt = cam_p + dd * 1.6 * dist; nr = -dd
    if cfg.get('limpia'):   # quita lo que tapa el ojo (p. ej. pósits encima)
        for o in list(sc.objects):
            if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('pi#') and (o.location - pt).length < cfg['limpia']:
                bpy.data.objects.remove(o)
    print('OJO_EN', d, tuple(round(a, 3) for a in pt), tuple(round(a, 2) for a in nr), flush=True)
    calco(pt + nr * 0.003 * dist, cfg['tam'], nr, mat_ojo(cfg.get('ojo_brillo', 4.0)))
    sc.render.filepath = os.path.join(salida, f'{d}_portada_v.jpg'); bpy.ops.render.render(write_still=True)

args = sys.argv[sys.argv.index('--') + 1:]
DAT = list(P) if args[0] == 'todos' else [f'{int(x):02d}' for x in args[0].split(',')]
SAL = os.path.abspath(args[1]); os.makedirs(SAL, exist_ok=True); ESC = float(args[2]) if len(args) > 2 else 1.0
for d in DAT: portada(d, SAL, ESC)
