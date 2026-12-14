# Librería común de las escenas de Blender del vídeo 34 «20 datos que no sabías» (estilo del canal: 3D realista y oscuro,
# cámara documental). Cada dato es motor/d20/dNN.py con build() y SHOTS; motor/d20/render.py los renderiza en horizontal
# (1920×1080) y vertical (1080×1920) como imágenes fijas que Remotion mueve (Ken Burns, partículas, cifras).
import bpy, bmesh, math, random, os
from mathutils import Vector, noise, Euler

def hx(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(ch * 2 for ch in h)
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

sc = None
def nueva(seed=1):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; random.seed(seed)
    eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    for k, v in dict(taa_render_samples=64, use_shadows=True, shadow_ray_count=2, shadow_step_count=10, use_raytracing=True,
                     ray_tracing_method='SCREEN', volumetric_tile_size='4', volumetric_samples=96, volumetric_end=300,
                     use_volumetric_shadows=True, clamp_surface_indirect=10).items():
        try: setattr(sc.eevee, k, v)
        except Exception: pass
    try: sc.eevee.ray_tracing_options.resolution_scale = '1'
    except Exception: pass
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 93
    sc.render.use_persistent_data = True
    if os.environ.get('MOTOR') == 'cycles':   # modo híbrido (2026-12-14): fijos en Cycles 16 muestras + denoiser en la GPU
        sc.render.engine = 'CYCLES'; cy = sc.cycles
        try:
            pr = bpy.context.preferences.addons['cycles'].preferences
            for tipo in ('OPTIX', 'CUDA'):
                try: pr.compute_device_type = tipo; pr.get_devices(); break
                except Exception: pass
            for d in pr.devices: d.use = d.type != 'CPU'
            cy.device = 'GPU'
        except Exception as e: print('CYCLES sin GPU:', e)
        cy.samples = int(os.environ.get('MUESTRAS', '16')); cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
        cy.use_denoising = True
        try: cy.denoiser = 'OPTIX'
        except Exception: cy.denoiser = 'OPENIMAGEDENOISE'
        cy.max_bounces = 6; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 4; cy.volume_bounces = 0
        cy.volume_step_rate = 8.0; cy.volume_max_steps = 128; cy.caustics_reflective = cy.caustics_refractive = False
    return sc

# ---------- cielo ----------
def cielo_dia(elev=20, az=200, fuerza=0.06, densidad=1.0, sol=3.5, color_sol=(1, 0.92, 0.8), polvo=1.0):
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    bg = N['Background']; sky = N.new('ShaderNodeTexSky')
    for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'HOSEK_WILKIE'):
        try: sky.sky_type = t; break
        except Exception: pass
    E, A = math.radians(elev), math.radians(az)
    for k, v in dict(sun_elevation=E, sun_rotation=A, altitude=100, air_density=densidad, dust_density=polvo, sun_disc=False).items():
        try: setattr(sky, k, v)
        except Exception: pass
    L.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = fuerza
    d = Vector((math.sin(A) * math.cos(E), math.cos(A) * math.cos(E), math.sin(E)))
    bpy.ops.object.light_add(type='SUN'); s = bpy.context.object; s.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    s.data.energy = sol; s.data.color = color_sol; s.data.angle = math.radians(1.5); return s

def cielo_color(arriba, abajo, fuerza=1.0, estrellas=0.0):
    """Cielo en degradado (noche, espacio, interiores) con estrellas opcionales."""
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.45; e[0].color = (*hx(abajo), 1); e[1].color = (*hx(arriba), 1)
    L.new(sx.outputs['Z'], cr.inputs[0]); out = cr.outputs['Color']
    if estrellas:
        vz = N.new('ShaderNodeTexVoronoi'); vz.inputs['Scale'].default_value = 400; L.new(tc.outputs['Generated'], vz.inputs['Vector'])
        m = N.new('ShaderNodeMapRange'); m.inputs['From Min'].default_value = 0.035; m.inputs['From Max'].default_value = 0.0
        m.inputs['To Max'].default_value = estrellas; L.new(vz.outputs['Distance'], m.inputs['Value'])
        ad = N.new('ShaderNodeMixRGB'); ad.blend_type = 'ADD'; ad.inputs['Fac'].default_value = 1; L.new(out, ad.inputs['Color1']); L.new(m.outputs['Result'], ad.inputs['Color2'])
        out = ad.outputs['Color']
    L.new(out, bg.inputs['Color']); bg.inputs['Strength'].default_value = fuerza

def niebla(densidad=0.004, color='#b8c4d0', tam=400, aniso=0.3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, tam * 0.2)); o = bpy.context.object; o.scale = (tam, tam, tam * 0.4); o.name = 'niebla'
    m = bpy.data.materials.new('niebla'); m.use_nodes = True; N = m.node_tree.nodes; N.remove(N['Principled BSDF'])
    v = N.new('ShaderNodeVolumePrincipled'); m.node_tree.links.new(v.outputs[0], N['Material Output'].inputs['Volume'])
    v.inputs['Density'].default_value = densidad; v.inputs['Color'].default_value = (*hx(color), 1); v.inputs['Anisotropy'].default_value = aniso
    o.data.materials.append(m); return o

# ---------- materiales ----------
_mats = {}
def mat(nombre, color, rough=0.7, metal=0.0, emis=None, fuerza=0.0, alpha=1.0, trans=0.0):
    if nombre in _mats: return _mats[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hx(color), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*hx(emis), 1); b.inputs['Emission Strength'].default_value = fuerza
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    _mats[nombre] = m; return m

def mat_ruido(nombre, c1, c2, escala=2.0, rough=0.85, bump=0.3, metal=0.0, c3=None, estirar=None):
    if nombre in _mats: return _mats[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; b = N['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    tc = N.new('ShaderNodeTexCoord'); src = tc.outputs['Object']
    if estirar:
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = estirar; L.new(src, mp.inputs['Vector']); src = mp.outputs['Vector']
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = escala; nz.inputs['Detail'].default_value = 8; L.new(src, nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0.35; e[0].color = (*hx(c1), 1); e[1].position = 0.7; e[1].color = (*hx(c2), 1)
    if c3: el = cr.color_ramp.elements.new(0.55); el.color = (*hx(c3), 1)
    L.new(nz.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs['Color'], b.inputs['Base Color'])
    if bump:
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    _mats[nombre] = m; return m

def agua(nombre='agua', color='#0d2630', rough=0.05):
    return mat(nombre, color, rough=rough, metal=0.0)

# ---------- utilidades de objetos ----------
def _fin(o, m=None, suave=True, nombre=None):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if suave and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    if nombre: o.name = nombre
    return o

def caja(loc, tam, m=None, rot=(0, 0, 0), bisel=0.0, nombre=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = tam
    if bisel:
        bpy.ops.object.transform_apply(scale=True); md = o.modifiers.new('b', 'BEVEL'); md.width = bisel; md.segments = 2
    return _fin(o, m, suave=False, nombre=nombre)

def esfera(loc, r, m=None, escala=(1, 1, 1), seg=24, nombre=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=max(8, seg // 2), rotation=rot)
    o = bpy.context.object; o.scale = escala; return _fin(o, m, nombre=nombre)

def cilindro(loc, r, h, m=None, rot=(0, 0, 0), v=24, r2=None, nombre=None, suave=True):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=h, location=loc, rotation=rot, vertices=v)
    return _fin(bpy.context.object, m, suave=suave, nombre=nombre)

def entre(a, b, r, m=None, r2=None, v=12):
    """Cilindro de a a b (patas, ramas, cables)."""
    a, b = Vector(a), Vector(b); d = b - a
    o = cilindro((a + b) / 2, r, d.length, m, v=v, r2=r2); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o

def plano(loc, tam, m=None, rot=(0, 0, 0), nombre=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (tam[0], tam[1], 1)
    return _fin(o, m, suave=False, nombre=nombre)

def unir(objs, nombre='grupo'):
    """Une varias mallas en una (conserva materiales)."""
    objs = [o for o in objs if o and o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = nombre; return o

def grupo(nombre, objs, loc=(0, 0, 0)):
    e = bpy.data.objects.new(nombre, None); sc.collection.objects.link(e); e.location = loc
    for o in objs: o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted()
    return e

def terreno(tam=200, res=200, alto=6.0, escala=0.02, m=None, loc=(0, 0, 0), fn=None, nombre='terreno', semilla=0):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=res, y_subdivisions=res, size=tam, location=loc); o = bpy.context.object
    off = Vector((semilla * 13.1, semilla * 7.7, 0))
    for v in o.data.vertices:
        p = v.co; w = o.matrix_world @ p
        h = noise.fractal(w * escala + off, 0.5, 2.0, 5) * alto
        if fn: h = fn(w.x, w.y, h)
        v.co.z = h
    return _fin(o, m, nombre=nombre)

def montana(loc, r, h, m=None, rugoso=0.25, semilla=0, nombre='montana'):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6, radius=1, location=loc); o = bpy.context.object
    off = Vector((semilla * 3.3, semilla * 5.1, 0))
    for v in o.data.vertices:
        p = v.co.copy(); n = noise.fractal(p * 2.2 + off, 0.55, 2.0, 6)
        v.co = Vector((p.x * r, p.y * r, max(p.z, -0.05) * h)) * (1 + rugoso * n)
    o.location = loc; md = o.modifiers.new('s', 'SUBSURF'); md.levels = 1; md.render_levels = 2
    tx = bpy.data.textures.new('det', 'CLOUDS'); tx.noise_scale = 0.06 * r / 100 + 0.02; tx.noise_depth = 4
    dp = o.modifiers.new('d', 'DISPLACE'); dp.texture = tx; dp.strength = r * 0.025; dp.texture_coords = 'GLOBAL'
    return _fin(o, m, nombre=nombre)

def roca(loc, r, m, semilla=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=loc); o = bpy.context.object
    for v in o.data.vertices: v.co *= 1 + 0.35 * noise.noise(v.co * 2 + Vector((semilla, 0, 0)))
    o.scale = (1, random.uniform(0.7, 1.2), random.uniform(0.5, 0.9)); return _fin(o, m)

# ---------- vegetación ----------
def abeto(loc, h=8, m_hoja=None, m_tronco=None, nieve=None):
    m_hoja = m_hoja or mat_ruido('abeto', '#0d2016', '#1d3a24', 3); m_tronco = m_tronco or mat('tronco', '#2a1c12', 0.9)
    x, y, z = loc; ps = [cilindro((x, y, z + h * 0.12), h * 0.035, h * 0.25, m_tronco, v=8)]
    for i in range(4):
        f = i / 4; ps.append(cilindro((x, y, z + h * (0.25 + 0.2 * i)), h * 0.28 * (1 - f * 0.65), h * 0.38, m_hoja, v=9, r2=0.0))
    if nieve:
        for i in range(4):
            f = i / 4; ps.append(cilindro((x, y, z + h * (0.27 + 0.2 * i)), h * 0.24 * (1 - f * 0.65), h * 0.30, nieve, v=9, r2=0.0))
    return unir(ps, 'abeto')

def arbol_copa(loc, h=7, r=2.6, m_hoja=None, m_tronco=None, blanco=False):
    m_hoja = m_hoja or mat_ruido('hoja', '#1d3015', '#3d5a22', 2.5); m_tronco = m_tronco or mat('tronco', '#2a1c12', 0.9)
    x, y, z = loc; ps = [cilindro((x, y, z + h * 0.35), h * (0.03 if blanco else 0.05), h * 0.7, m_tronco, v=8)]
    for i in range(5):
        a = random.uniform(0, 6.28); d = random.uniform(0, r * 0.5)
        ps.append(esfera((x + math.cos(a) * d, y + math.sin(a) * d, z + h * random.uniform(0.62, 0.9)), r * random.uniform(0.55, 0.8), m_hoja, seg=10))
    return unir(ps, 'arbol')

def hierba(loc, area, n, m, alto=0.4):
    """Matas de hierba como conos finos (rápido)."""
    ps = []
    for _ in range(n):
        x = loc[0] + random.uniform(-area, area); y = loc[1] + random.uniform(-area, area)
        ps.append(cilindro((x, y, loc[2] + alto / 2), alto * 0.08, alto * random.uniform(0.6, 1.3), m, v=4, r2=0, suave=False))
    return unir(ps, 'hierba') if ps else None

# ---------- edificios ----------
def casa(loc, ancho=6, fondo=8, alto=5, m_pared=None, m_tejado=None, rot=0, ventanas=None, porche=False):
    m_pared = m_pared or mat_ruido('pared', '#9a8c7a', '#b9aa95', 4, 0.9, 0.1); m_tejado = m_tejado or mat_ruido('tejado', '#2b2522', '#3d3430', 6, 0.8)
    x, y, z = loc; ps = [caja((x, y, z + alto / 2), (ancho, fondo, alto), m_pared)]
    # tejado a dos aguas (prisma)
    me = bpy.data.meshes.new('tejado'); hw, hf, ht = ancho / 2 + 0.4, fondo / 2 + 0.4, alto * 0.45
    vs = [(-hw, -hf, alto), (hw, -hf, alto), (0, -hf, alto + ht), (-hw, hf, alto), (hw, hf, alto), (0, hf, alto + ht)]
    me.from_pydata(vs, [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); me.update()
    t = bpy.data.objects.new('tejado', me); sc.collection.objects.link(t); t.location = (x, y, z); t.data.materials.append(m_tejado); ps.append(t)
    if ventanas:
        for i in range(2):
            for j in range(2):
                ps.append(caja((x - ancho / 2 - 0.02, y - fondo / 4 + j * fondo / 2, z + alto * (0.3 + 0.4 * i)), (0.08, 1.0, 1.2), ventanas))
    o = unir(ps, 'casa')
    if rot:
        from mathutils import Matrix
        c = o.location.copy(); o.data.transform(Matrix.Rotation(rot, 4, 'Z'))
    bpy.ops.object.origin_set(type='ORIGIN_CURSOR') if False else None
    return o

def ventanas_mat(nombre='ventana', luz='#ffc27a', fuerza=4.0, dia=False):
    if dia: return mat(nombre + '_dia', '#20262c', 0.05, 0.6)
    return mat(nombre, '#151515', 0.2, emis=luz, fuerza=fuerza)

# ---------- personas y animales (bajos en polígonos pero con volumen) ----------
def persona(loc, m_ropa=None, m_piel=None, alto=1.75, rot=0, mascara=None):
    m_ropa = m_ropa or mat('ropa', '#2a2f38', 0.8); m_piel = m_piel or mat('piel', '#b98a6c', 0.6)
    x, y, z = loc; s = alto / 1.75
    ps = [entre((x - 0.1 * s, y, z), (x - 0.1 * s, y, z + 0.85 * s), 0.08 * s, m_ropa), entre((x + 0.1 * s, y, z), (x + 0.1 * s, y, z + 0.85 * s), 0.08 * s, m_ropa),
          esfera((x, y, z + 1.15 * s), 0.25 * s, m_ropa, (1, 0.7, 1.45)),
          entre((x - 0.27 * s, y, z + 1.42 * s), (x - 0.32 * s, y, z + 0.85 * s), 0.06 * s, m_ropa), entre((x + 0.27 * s, y, z + 1.42 * s), (x + 0.32 * s, y, z + 0.85 * s), 0.06 * s, m_ropa),
          esfera((x, y, z + 1.62 * s), 0.12 * s, mascara or m_piel, (1, 1.05, 1.2))]
    o = unir(ps, 'persona'); o.rotation_euler.z = rot; return o

def ave(loc, m_cuerpo, m_pico=None, escala=1.0, rot=0, alas=0.0, cuello=0.0, patas=True, m_pata=None, cola=1.0, cabeza=True):
    """Ave genérica: pollo, cuervo, emú (con cuello largo), flamenco… alas 0 = plegadas, 1 = abiertas."""
    m_pico = m_pico or mat('pico', '#c9902c', 0.5); m_pata = m_pata or m_pico
    x, y, z = loc; s = escala; ps = []
    cuerpo_z = z + (0.55 + cuello * 0.3) * s
    ps.append(esfera((x, y, cuerpo_z), 0.38 * s, m_cuerpo, (1.35, 0.95, 0.95)))
    ps.append(esfera((x - 0.45 * s, y, cuerpo_z + 0.12 * s), 0.18 * s * cola, m_cuerpo, (1.4, 0.5, 1.2), rot=(0, 0.6, 0)))
    if cabeza:
        cx, cz = x + (0.42 + cuello * 0.1) * s, cuerpo_z + (0.32 + cuello * 0.9) * s
        if cuello: ps.append(entre((x + 0.35 * s, y, cuerpo_z + 0.1 * s), (cx, y, cz), 0.07 * s, m_cuerpo))
        ps.append(esfera((cx, y, cz), 0.16 * s, m_cuerpo))
        ps.append(cilindro((cx + 0.2 * s, y, cz - 0.02 * s), 0.05 * s, 0.18 * s, m_pico, rot=(0, math.pi / 2, 0), r2=0.0, v=8))
        ps.append(esfera((cx + 0.08 * s, y + 0.12 * s, cz + 0.04 * s), 0.025 * s, mat('ojo', '#050505', 0.1)))
        ps.append(esfera((cx + 0.08 * s, y - 0.12 * s, cz + 0.04 * s), 0.025 * s, mat('ojo', '#050505', 0.1)))
    for lado in (-1, 1):
        if alas > 0.05:
            ps.append(esfera((x, y + lado * (0.3 + 0.45 * alas) * s, cuerpo_z + 0.15 * s), 0.3 * s, m_cuerpo, (1.0, 1.6 * alas + 0.3, 0.12)))
        else:
            ps.append(esfera((x - 0.05 * s, y + lado * 0.3 * s, cuerpo_z + 0.02 * s), 0.25 * s, m_cuerpo, (1.3, 0.3, 0.7)))
        if patas:
            ps.append(entre((x + 0.05 * s, y + lado * 0.12 * s, z), (x, y + lado * 0.12 * s, cuerpo_z - 0.25 * s), 0.025 * s * (1 + cuello), m_pata))
    o = unir(ps, 'ave'); o.rotation_euler.z = rot; return o

def camara(loc, mira, lens=35, nombre='cam'):
    cd = bpy.data.cameras.new(nombre); c = bpy.data.objects.new(nombre, cd); sc.collection.objects.link(c)
    c.location = loc; c.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cd.lens = lens
    cd.clip_end = 5000; sc.camera = c; return c

def luz(tipo, loc, energia, color='#ffffff', mira=None, **kw):
    bpy.ops.object.light_add(type=tipo, location=loc); l = bpy.context.object; l.data.energy = energia; l.data.color = hx(color)
    for k, v in kw.items(): setattr(l.data, k, v)
    if mira: l.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return l

TEX = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'videos', '34-20-datos', 'texturas')
def tierra(loc, r, sol_dir=(1, 0, 0), luces=3.0, rot=(0, 0, 0)):
    """Tierra con texturas reales de la NASA (dominio público): día + luces de ciudades en el lado de noche + atmósfera."""
    m = bpy.data.materials.new('tierra_real'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    tc = N.new('ShaderNodeTexCoord')
    dia = N.new('ShaderNodeTexImage'); dia.image = bpy.data.images.load(os.path.join(TEX, 'tierra_dia.jpg')); dia.projection = 'SPHERE'
    noc = N.new('ShaderNodeTexImage'); noc.image = bpy.data.images.load(os.path.join(TEX, 'tierra_noche.jpg')); noc.projection = 'SPHERE'
    for t in (dia, noc): L.new(tc.outputs['Object'], t.inputs['Vector'])
    L.new(dia.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
    nr = N.new('ShaderNodeNewGeometry'); dp = N.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'; dp.inputs[1].default_value = Vector(sol_dir).normalized()
    L.new(nr.outputs['Normal'], dp.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.05; mr.inputs['From Max'].default_value = -0.15
    L.new(dp.outputs['Value'], mr.inputs['Value']); ml = N.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; L.new(mr.outputs['Result'], ml.inputs[0]); ml.inputs[1].default_value = luces
    L.new(noc.outputs['Color'], b.inputs['Emission Color']); L.new(ml.outputs[0], b.inputs['Emission Strength'])
    o = esfera(loc, r, m, seg=128, nombre='tierra'); o.rotation_euler = rot
    at = mat('atmosfera', '#000000', emis='#3f7dff', fuerza=0.0, alpha=1.0)
    a = esfera(loc, r * 1.025, None, seg=96, nombre='atm')
    ma = bpy.data.materials.new('atm_fresnel'); ma.use_nodes = True; N2, L2 = ma.node_tree.nodes, ma.node_tree.links; N2.remove(N2['Principled BSDF'])
    fr = N2.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value = 0.25; em = N2.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.25, 0.5, 1.0, 1)
    pw = N2.new('ShaderNodeMath'); pw.operation = 'POWER'; L2.new(fr.outputs['Facing'], pw.inputs[0]); pw.inputs[1].default_value = 3.0
    ms = N2.new('ShaderNodeMath'); ms.operation = 'MULTIPLY'; L2.new(pw.outputs[0], ms.inputs[0]); ms.inputs[1].default_value = 2.5; L2.new(ms.outputs[0], em.inputs['Strength'])
    tr = N2.new('ShaderNodeBsdfTransparent'); ad = N2.new('ShaderNodeAddShader'); L2.new(tr.outputs[0], ad.inputs[0]); L2.new(em.outputs[0], ad.inputs[1])
    L2.new(ad.outputs[0], N2['Material Output'].inputs['Surface'])
    try: ma.surface_render_method = 'BLENDED'
    except Exception: pass
    a.data.materials.append(ma); a.visible_shadow = False
    return o

def mat_pendiente(nombre, llano='#e8eef4', roca='#2a3038', corte=0.75, escala=0.08, bump=0.4):
    """Nieve (o hierba) en lo llano y roca en lo empinado, con ruido en coordenadas de mundo (no se ve a manchas)."""
    if nombre in _mats: return _mats[nombre]
    m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    geo = N.new('ShaderNodeNewGeometry'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sx.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = escala; nz.inputs['Detail'].default_value = 12; L.new(geo.outputs['Position'], nz.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L.new(nz.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = 0.35; L.new(sx.outputs['Z'], ad.inputs[2])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = corte + 0.1; mr.inputs['From Max'].default_value = corte + 0.18; L.new(ad.outputs[0], mr.inputs['Value'])
    nz2 = N.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = escala * 6; nz2.inputs['Detail'].default_value = 8; L.new(geo.outputs['Position'], nz2.inputs['Vector'])
    rc = N.new('ShaderNodeValToRGB'); rc.color_ramp.elements[0].color = (*[c * 0.6 for c in hx(roca)], 1); rc.color_ramp.elements[1].color = (*[min(1, c * 1.6) for c in hx(roca)], 1)
    L.new(nz2.outputs['Fac'], rc.inputs[0])
    mx = N.new('ShaderNodeMixRGB'); L.new(mr.outputs['Result'], mx.inputs['Fac']); L.new(rc.outputs['Color'], mx.inputs['Color1']); mx.inputs['Color2'].default_value = (*hx(llano), 1)
    L.new(mx.outputs['Color'], b.inputs['Base Color'])
    rr = N.new('ShaderNodeMapRange'); L.new(mr.outputs['Result'], rr.inputs['Value']); rr.inputs['To Min'].default_value = 0.9; rr.inputs['To Max'].default_value = 0.55
    L.new(rr.outputs['Result'], b.inputs['Roughness'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; L.new(nz2.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    _mats[nombre] = m; return m

# ---------- recursos CC0 de Poly Haven (motor/d20/ph.py los baja a ~/ph_cache) ----------
PH = os.path.expanduser('~/ph_cache')
def hdri(i, fuerza=1.0, rot=0.0, fondo=None, fondo_fuerza=1.0):
    """Cielo HDRI real. fondo='#color' = la cámara ve ese color en lugar del HDRI (pero ilumina con él)."""
    w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = rot
    L.new(tc.outputs['Generated'], mp.inputs['Vector']); en = N.new('ShaderNodeTexEnvironment')
    en.image = bpy.data.images.load(os.path.join(PH, 'hdri', f'{i}_2k.hdr')); L.new(mp.outputs['Vector'], en.inputs['Vector'])
    out = en.outputs['Color']
    if fondo:
        lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixRGB'); L.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac'])
        L.new(out, mx.inputs['Color1']); mx.inputs['Color2'].default_value = (*[c * fondo_fuerza for c in hx(fondo)], 1); out = mx.outputs['Color']
    L.new(out, bg.inputs['Color']); bg.inputs['Strength'].default_value = fuerza; return w

def pbr(i, escala=4.0, nombre=None, bump=0.6, tinte=None, rough_mul=1.0, proy='MUNDO'):
    """Material PBR real (difuso, rugosidad, normal). escala = metros que ocupa una repetición."""
    nombre = nombre or f'pbr_{i}_{escala}'
    if nombre in _mats: return _mats[nombre]
    d = os.path.join(PH, 'tex', i); m = bpy.data.materials.new(nombre); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']
    geo = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / escala,) * 3
    tc = N.new('ShaderNodeTexCoord'); L.new(geo.outputs['Position'] if proy == 'MUNDO' else tc.outputs['Object'], mp.inputs['Vector'])
    def img(nom, color=True):
        for ext in ('jpg', 'png'):
            p = os.path.join(d, f'{nom}.{ext}')
            if os.path.exists(p):
                t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p, check_existing=True); t.projection = 'BOX'; t.projection_blend = 0.3
                if not color: t.image.colorspace_settings.name = 'Non-Color'
                L.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    df = img('diff')
    if df:
        if tinte:
            mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1; L.new(df.outputs['Color'], mx.inputs['Color1'])
            mx.inputs['Color2'].default_value = (*hx(tinte), 1); L.new(mx.outputs['Color'], b.inputs['Base Color'])
        else: L.new(df.outputs['Color'], b.inputs['Base Color'])
    rg = img('rough', False)
    if rg:
        mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = rough_mul; L.new(rg.outputs['Color'], mm.inputs[0]); L.new(mm.outputs[0], b.inputs['Roughness'])
    nr = img('nor', False)
    if nr:
        nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; L.new(nr.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], b.inputs['Normal'])
    _mats[nombre] = m; return m

_modelos = {}
def modelo(i, loc=(0, 0, 0), rot=(0, 0, 0), escala=1.0, nombre=None):
    """Modelo real (glTF de Poly Haven). La primera vez se importa; después se copia (malla compartida)."""
    if i not in _modelos:
        d = os.path.join(PH, 'model', i); f = [x for x in os.listdir(d) if x.endswith('.gltf')][0]
        antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(d, f))
        nuevos = [o for o in bpy.data.objects if o not in antes]
        raiz = [o for o in nuevos if o.parent is None or o.parent not in nuevos]
        e = bpy.data.objects.new(f'base_{i}', None); sc.collection.objects.link(e)
        for o in raiz: o.parent = e
        e.location = (0, 0, -10000); _modelos[i] = (e, nuevos)
    base, objs = _modelos[i]
    e = bpy.data.objects.new(nombre or i, None); sc.collection.objects.link(e)
    mapa = {base: e}
    for o in objs:
        c = o.copy(); sc.collection.objects.link(c); mapa[o] = c
    for o in objs:
        c = mapa[o]; c.parent = mapa.get(o.parent, e)
    e.location = loc; e.rotation_euler = rot; e.scale = (escala,) * 3 if isinstance(escala, (int, float)) else escala
    return e

def puntos(e):
    """Vértices en coordenadas del mundo de un modelo() (para colocar cosas encima)."""
    bpy.context.view_layer.update(); ps = []
    for o in [e] + list(e.children_recursive):
        if o.type == 'MESH': ps += [o.matrix_world @ v.co for v in o.data.vertices]
    return ps

def cima(e, frac=0.9):
    ps = puntos(e); zmax = max(p.z for p in ps); zmin = min(p.z for p in ps); arriba = [p for p in ps if p.z > zmin + (zmax - zmin) * frac]
    c = sum(arriba, Vector()) / len(arriba); centro = sum(ps, Vector()) / len(ps); return c, centro

# ---------- copias rápidas (malla compartida, sin bpy.ops) ----------
def proto(objs, nombre='proto'):
    """Une las piezas (creadas alrededor de (0,0,0)) en un prototipo oculto con el origen en (0,0,0)."""
    from mathutils import Matrix
    o = unir(objs, nombre); o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); o.hide_render = True; o.hide_viewport = True; return o

def copia(o, loc, rz=0.0, s=1.0):
    c = o.copy(); sc.collection.objects.link(c); c.hide_render = False; c.hide_viewport = False
    c.location = loc; c.rotation_euler = (0, 0, rz); c.scale = (s, s, s) if isinstance(s, (int, float)) else s; return c

def hierba_rapida(centro, area, n, m, alto=0.4, mata=25, r=0.4):
    """Como hierba() pero miles de briznas en segundos: 6 matas prototipo y copias."""
    ps = []
    for k in range(6):
        ps.append(proto([cilindro((random.uniform(-r, r), random.uniform(-r, r), alto / 2), alto * 0.06, alto * random.uniform(0.6, 1.3), m, v=4, r2=0, suave=False) for _ in range(mata)], 'mata'))
    for _ in range(max(1, n // mata)):
        copia(random.choice(ps), (centro[0] + random.uniform(-area, area), centro[1] + random.uniform(-area, area), centro[2]), random.uniform(0, 6.28), random.uniform(0.8, 1.2))
