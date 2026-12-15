# Renderiza las escenas fijas de los datos del vídeo 35.
# Uso: blender -b -P motor/d20/render.py -- <dato: 20|19|…|todos> <salida_dir> [h|v|hv] [plano] [escala]
# Salida: <salida>/<dato>_<plano>_h.jpg (1920×1080) y _v.jpg (1080×1920).
import bpy, sys, os, importlib, time
from mathutils import Vector
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "d20")); sys.path.insert(0, AQUI)
import lib

args = sys.argv[sys.argv.index('--') + 1:]
DATOS = [d for d in args[0].split(',')] if args[0] != 'todos' else [f[1:3] for f in sorted(os.listdir(AQUI)) if f.startswith('d') and f.endswith('.py') and f[1:3].isdigit()]
SALIDA = os.path.abspath(args[1]); os.makedirs(SALIDA, exist_ok=True)
ORI = args[2] if len(args) > 2 else 'hv'
SOLO = args[3] if len(args) > 3 and args[3] != '-' else None
ESC = float(args[4]) if len(args) > 4 else 1.0

for d in [f'{int(x):02d}' for x in DATOS]:
    mod = importlib.import_module(f'd{d}'); importlib.reload(mod)
    t0 = time.time(); lib._mats.clear(); lib._modelos.clear(); estado = mod.build() or {}
    print(f'dato {d}: escena en {time.time() - t0:.1f} s', flush=True)
    for sh in mod.SHOTS:
        if SOLO and sh['n'] != SOLO: continue
        if sh.get('pre'): sh['pre'](estado)
        for o in ORI:
            sc = bpy.context.scene
            k2 = 4 / 3 if os.environ.get('RES') == '2k' else 1   # RES=2k: 2560x1440 / 1440x2560 exactos
            if o == 'h': sc.render.resolution_x, sc.render.resolution_y = round(1920 * k2), round(1080 * k2)
            else: sc.render.resolution_x, sc.render.resolution_y = round(1080 * k2), round(1920 * k2)
            sc.render.resolution_percentage = int(100 * ESC)
            cam = sh.get('v' + 'cam') if o == 'v' and sh.get('vcam') else sh['cam']
            mira = sh.get('vmira') if o == 'v' and sh.get('vmira') else sh['mira']
            lens = sh.get('vlens', sh.get('lens', 35) * 0.75) if o == 'v' else sh.get('lens', 35)
            c = lib.camara(cam, mira, lens, f'cam_{sh["n"]}_{o}')
            if sh.get('dof'): c.data.dof.use_dof = True; c.data.dof.aperture_fstop = sh['dof']; c.data.dof.focus_distance = (Vector(mira) - Vector(cam)).length
            sc.render.filepath = os.path.join(SALIDA, f'{d}_{sh["n"]}_{o}.jpg')
            t1 = time.time(); bpy.ops.render.render(write_still=True)
            print(f'  {d}_{sh["n"]}_{o} {time.time() - t1:.1f} s', flush=True)
