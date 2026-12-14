"""Prueba A/B: caja de madera + proyectil de latón, materiales planos (antes) vs recetas skill blender-materials (ahora).
blender -b -P skills_ab.py -- <modo antes|ahora> <salida.png>"""
import bpy, sys, math
modo, out = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.view_settings.view_transform = 'Standard'

def mat(nombre, color, metal=0.0, rough=0.5):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    return m

def madera():  # receta 12 de la skill
    m = mat('madera', (0.4, 0.25, 0.1), 0, 0.7); n = m.node_tree.nodes; l = m.node_tree.links
    b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3, 3, 3)
    w = n.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X'
    w.inputs['Scale'].default_value = 5; w.inputs['Distortion'].default_value = 4
    no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 8
    mx = n.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 0.5
    r = n.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color = (0.15, 0.07, 0.03, 1); r.color_ramp.elements[1].color = (0.6, 0.35, 0.18, 1)
    l.new(tc.outputs['Generated'], mp.inputs['Vector']); l.new(mp.outputs['Vector'], w.inputs['Vector'])
    l.new(mp.outputs['Vector'], no.inputs['Vector']); l.new(w.outputs['Color'], mx.inputs[1])
    l.new(no.outputs['Color'], mx.inputs[2]); l.new(mx.outputs['Color'], r.inputs['Fac'])
    l.new(r.outputs['Color'], b.inputs['Base Color'])
    return m

ahora = modo == 'ahora'
# caja
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.35)); caja = bpy.context.object
caja.scale = (1.4, 0.8, 0.7)
if ahora:
    bpy.ops.object.modifier_add(type='BEVEL'); caja.modifiers[-1].width = 0.03; caja.modifiers[-1].segments = 3
caja.data.materials.append(madera() if ahora else mat('m', (0.4, 0.25, 0.1)))
# proyectiles
lat = mat('laton', (0.91, 0.78, 0.42), 1, 0.18) if ahora else mat('l', (0.8, 0.7, 0.3), 0, 0.5)
acero = mat('acero', (0.56, 0.57, 0.58), 1, 0.25) if ahora else mat('a', (0.5, 0.5, 0.5))
for i, x in enumerate((-0.35, 0, 0.35)):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.11, depth=0.7, location=(x, -0.1, 1.05), vertices=48 if ahora else 12)
    c = bpy.context.object; c.data.materials.append(lat)
    if ahora: bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(radius1=0.11, radius2=0.0, depth=0.3, location=(x, -0.1, 1.55), vertices=48 if ahora else 12)
    p = bpy.context.object; p.data.materials.append(acero)
    if ahora: bpy.ops.object.shade_smooth()
# suelo
bpy.ops.mesh.primitive_plane_add(size=20); bpy.context.object.data.materials.append(mat('suelo', (0.12, 0.1, 0.08), 0, 0.9))
# luces y cámara
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.02, 0.025, 0.035, 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
bpy.ops.object.light_add(type='AREA', location=(2.5, -2.5, 3.5)); k = bpy.context.object
k.data.energy = 600; k.data.size = 2; k.data.color = (1, 0.85, 0.65)
k.rotation_euler = (math.radians(50), 0, math.radians(45))
bpy.ops.object.light_add(type='AREA', location=(-2.5, 1.5, 2)); f = bpy.context.object
f.data.energy = 150; f.data.color = (0.6, 0.75, 1); f.rotation_euler = (math.radians(60), 0, math.radians(-120))
bpy.ops.object.camera_add(location=(1.6, -3.6, 1.7)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50
d = bpy.data.objects.new('t', None); d.location = (0, 0, 0.8); sc.collection.objects.link(d)
t = cam.constraints.new('TRACK_TO'); t.target = d
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
