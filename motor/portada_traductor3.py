# Portada de «El traductor de casas · Parte 2» (54): la dueña a contraluz, los nombres tachados detrás y el ojo del canal como broche del chal.
# Uso: [SPP=96] [ESC=0.5] blender -b -P motor/portada_traductor3.py -- <salida.png>   y luego   python motor/portada_traductor3.py <salida.png> <portada.jpg>
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
try: import bpy
except ImportError: bpy = None
if bpy is None:   # ---------- titular (Montserrat 800, zona segura: 260 arriba, 160 a la derecha) ----------
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    im = Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS); F = os.path.join(AQUI, '..', 'anim', 'node_modules', '@fontsource', 'montserrat', 'files', 'montserrat-latin-800-normal.woff')
    im = Image.composite(Image.new('RGB', im.size, (11, 18, 32)), im, Image.linear_gradient('L').resize((1, 760)).rotate(180).resize((1080, 760)).point(lambda v: int(v * .72)).crop((0, 0, 1080, 1920)))
    f1, f2 = ImageFont.truetype(F, 118), ImageFont.truetype(F, 146); so = Image.new('L', im.size, 0); T = (((60, 262), 'ERES EL', f1, '#F8FAFC'), ((56, 372), 'SIGUIENTE', f2, '#F59E0B'))
    for p, t, f, c in T: ImageDraw.Draw(so).text((p[0], p[1] + 8), t, font=f, fill=235); print(t, ImageDraw.Draw(im).textbbox(p, t, font=f))
    im.paste((3, 5, 10), mask=so.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
    for p, t, f, c in T: d.text(p, t, font=f, fill=c)
    im.save(sys.argv[2], quality=94); sys.exit()
sys.path.insert(0, AQUI)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
from duena import *
import random
D = Duena(); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in p.devices]
sc.cycles.device = 'GPU'; sc.cycles.samples = int(os.environ.get('SPP', 96)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.sample_clamp_indirect = 3
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(100 * float(os.environ.get('ESC', 1)))
hx = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)); NAR, AZU = hx('#F59E0B'), hx('#0B1220')
e = V(*D.L['ojo']); c = V(0, e.y, e.z)
def mat(n, col, rug=.8, met=0, emi=0): m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = met; b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emi; return m
def luz(p, a, e_, col, s): l = bpy.data.lights.new('l', 'AREA'); l.energy = e_; l.color = col; l.size = s; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = V(*p); o.rotation_euler = (V(*a) - o.location).to_track_quat('-Z', 'Y').to_euler(); return o
# ---------- gesto: te mira desde abajo, cabeza ladeada y boca a medio abrir ----------
D.pose('neck02', 4, 0, 4); D.pose('head', 7, 0, 7); D.pose('jaw', float(os.environ.get('BOCA', 15)), 0, 2); D.mirar(0, 4)
for l in 'LR': D.pose(f'orbicularis03.{l}', -5); D.pose(f'orbicularis04.{l}', 2)
# ---------- pared de nombres tachados ----------
YP = c.y + 1.15; bpy.ops.mesh.primitive_plane_add(size=6, location=(0, YP, c.z), rotation=(math.pi / 2, 0, 0)); w = bpy.context.object; mw = mat('pared', (.030, .042, .075), .95); w.data.materials.append(mw)
N = mw.node_tree.nodes; L = mw.node_tree.links; tx = N.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 7; tx.inputs['Detail'].default_value = 8; bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .6; bu.inputs['Distance'].default_value = .03; L.new(tx.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], N['Principled BSDF'].inputs['Normal'])
rn = random.Random(4); MN = mat('carbon', (.35, .33, .30), .9); MR = mat('tacha', (.30, .02, .01), .8); fu = bpy.data.fonts.load('C:/Windows/Fonts/segoescb.ttf'); NOM = 'Eva Raúl Paz Iker Nico Alba Hugo Vera Leo Sara Abel Iván Noa Ramón Lola Tino Elsa Omar Rita Joel'.split(); k = 0
for i in range(10):
    x = -.98 + rn.uniform(-.1, .1)
    while x < 1.0:
        cu = bpy.data.curves.new('n', 'FONT'); cu.body = NOM[k % len(NOM)]; k += 1; cu.font = fu; cu.size = .13; cu.extrude = .002; o = bpy.data.objects.new('n', cu); sc.collection.objects.link(o); cu.materials.append(MN); z = c.z + .62 - i * .155 + rn.uniform(-.02, .02); o.location = (x, YP - .012, z); o.rotation_euler = (math.pi / 2, rn.uniform(-.06, .06), 0); an = .073 * len(cu.body)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x + an / 2, YP - .02, z + .030)); q = bpy.context.object; q.scale = (an * 1.15, .004, .008); q.rotation_euler.y = rn.uniform(-.09, .09); q.data.materials.append(MR); x += an + .10
# ---------- broche: el ojo del canal en metal, asentado sobre el chal ----------
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); chal = bpy.data.objects['duena_chal']; zb = c.z - float(os.environ.get('BAJA', .206)); inv = chal.matrix_world.inverted()
ok, loc, nor, _ = chal.ray_cast(inv @ V(0, c.y - 1.0, zb), inv.to_3x3() @ V(0, 1, 0), depsgraph=dg); print('BROCHE', ok, loc, flush=True); loc = chal.matrix_world @ loc; nor = (chal.matrix_world.to_3x3() @ nor).normalized(); nor = -nor if nor.y > 0 else nor; nor = (nor * 1.6 + V(0, -1, 0)).normalized()
mb = mat('ojo_broche', (1, 1, 1), .24, 1); N = mb.node_tree.nodes; L = mb.node_tree.links; b = N['Principled BSDF']; im = N.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(AQUI, 'ojo_calco.png')); im.extension = 'CLIP'; mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Fac'].default_value = 1; mx.inputs['Color2'].default_value = (1.0, .80, .52, 1); L.new(im.outputs['Color'], mx.inputs['Color1']); L.new(mx.outputs[0], b.inputs['Base Color']); L.new(im.outputs['Alpha'], b.inputs['Alpha']); L.new(mx.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .22; bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .002; L.new(im.outputs['Color'], bu.inputs['Height']); L.new(bu.outputs[0], b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=.112, location=loc + nor * .016); o = bpy.context.object; o.name = 'ojo_broche'; o.rotation_euler = nor.to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(mb)
# ---------- luces y cámara ----------
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (*AZU, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = .5; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
luz((0, c.y + .55, c.z - .35), (0, YP, c.z + .05), 4.5, NAR, .35); luz((-.75, c.y + .55, c.z + .35), c, 5, hx('#F4C98A'), .25); luz((.75, c.y + .50, c.z + .30), c, 4, hx('#F4C98A'), .25)   # halo en la pared y dos contraluces
luz((.10, c.y - .62, c.z - .62), (0, c.y, c.z - .05), 6.5, (1, .70, .40), .08); luz((-.55, c.y - 1.0, c.z + .25), c, 2.2, (.40, .56, 1), .6); luz((.25, c.y - .7, zb + .05), loc, .8, (1, .85, .65), .15)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.lens = 62; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_start = .01; tg = V(.005, c.y, c.z - .010); cam.location = tg + V(.04, -.98, -.13); cam.rotation_euler = (tg - cam.location).to_track_quat('-Z', 'Y').to_euler(); cd.dof.use_dof = True; cd.dof.focus_distance = .90; cd.dof.aperture_fstop = 9
sc.render.filepath = os.path.abspath(sys.argv[-1]); bpy.ops.render.render(write_still=True); print('PORTADA', flush=True)
