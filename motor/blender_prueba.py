# Prueba de Blender sin ventana: escena low-poly (isla + mar + cielo) renderizada con la GPU.
# Uso: blender -b -P motor/blender_prueba.py -- salida.png [CYCLES|EEVEE]
import bpy, sys, math, random, time

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
out = args[0] if args else 'prueba_blender.png'
motor = (args[1] if len(args) > 1 else 'CYCLES').upper()

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920

def mat(nombre, color, rough=0.8):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    return m

# mar
bpy.ops.mesh.primitive_plane_add(size=200)
mar = bpy.context.object; mar.data.materials.append(mat('mar', (0.08, 0.35, 0.5), 0.3))
# isla low-poly: icosfera aplastada y deformada
random.seed(20)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=6, location=(0, 0, -2.2))
isla = bpy.context.object; isla.scale.z = 0.55
for v in isla.data.vertices:
    v.co *= 1 + random.uniform(-0.12, 0.12)
isla.data.materials.append(mat('roca', (0.32, 0.27, 0.22)))
for p in isla.data.polygons: p.use_smooth = False
# conos de árboles
verde = mat('verde', (0.18, 0.45, 0.2))
for _ in range(25):
    a, r = random.uniform(0, 6.28), random.uniform(0, 3.2)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.35, depth=1.2, location=(r * math.cos(a), r * math.sin(a), 1.2))
    bpy.context.object.data.materials.append(verde)
# sol + cielo
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(35))); bpy.context.object.data.energy = 4
w = bpy.data.worlds.new('cielo'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.72, 0.95, 1)
# cámara vertical
bpy.ops.object.camera_add(location=(0, -18, 7), rotation=(math.radians(72), 0, 0)); sc.camera = bpy.context.object

if motor == 'CYCLES':
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 64; sc.cycles.use_denoising = True
    pref = bpy.context.preferences.addons['cycles'].preferences
    for tipo in ('OPTIX', 'CUDA'):
        try:
            pref.compute_device_type = tipo; pref.get_devices()
            if any(d.type == tipo for d in pref.devices): break
        except Exception: pass
    for d in pref.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'GPU'
    print('DISPOSITIVOS', pref.compute_device_type, [(d.name, d.type, d.use) for d in pref.devices])
else:
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'

sc.render.filepath = out
t = time.time(); bpy.ops.render.render(write_still=True)
print(f'RENDER_OK {motor} {time.time() - t:.1f}s -> {out}')
