# Prepara para Remotion los planos renderizados por blender_base.renderizar (modo «todos»), a 24 fps:
#   - plano fijo  (plano.json tipo 'fija'): fija.png -> anim/public/<nombre>/<plano>.jpg (Remotion le da el movimiento 2D)
#   - plano animado (tipo 'anim', fotogramas 0000, 0002, 0004… = 12 reales/s): se interpolan a 24 fps con ffmpeg
#     (minterpolate, compensación de movimiento) -> anim/public/<nombre>/<plano>.mp4
# y escribe anim/public/<nombre>/planos.json {plano: {tipo, dur, fotogramas}} para planosVoz()/PlanoSync de lib/sync.tsx.
# Uso: python motor/montar_planos.py <carpeta_blender> <nombre> [ancho alto [plano1,plano2]]   (por defecto 2560x1440 = 2K horizontal; vertical: 1440 2560)
import json, os, sys, glob, subprocess, shutil
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ffmpeg completo (winget Gyan.FFmpeg): el de Remotion no trae minterpolate
_g = glob.glob(os.path.expanduser('~/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))
FF = _g[0] if _g else os.path.join(RAIZ, 'anim/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe')
D, N = sys.argv[1], sys.argv[2]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (2560, 1440)
OUT = os.path.join(RAIZ, 'anim/public', N); os.makedirs(OUT, exist_ok=True)
man = {}; tot = 0
SOLO = sys.argv[5].split(',') if len(sys.argv) > 5 else None   # montar solo estos planos (p. ej. mientras Blender sigue)
for pj in sorted(glob.glob(os.path.join(D, '*', 'plano.json'))):
    if SOLO and os.path.basename(os.path.dirname(pj)) not in SOLO: continue
    m = json.load(open(pj)); p = m['plano']; d = os.path.dirname(pj)
    if m['tipo'] == 'fija':
        subprocess.run([FF, '-v', 'error', '-y', '-i', os.path.join(d, 'fija.png'), '-vf', f'scale={W}:{H}:flags=lanczos', '-q:v', '2', os.path.join(OUT, p + '.jpg')], check=True)
    else:
        fr = sorted(glob.glob(os.path.join(d, '[0-9][0-9][0-9][0-9].png')))
        lista = os.path.join(d, 'lista.txt'); paso = m.get('paso', 2)
        with open(lista, 'w') as f:   # concat: cada fotograma real dura paso/24 s (los huecos los rellena minterpolate)
            for x in fr: f.write(f"file '{os.path.abspath(x).replace(os.sep, '/')}'\nduration {paso / m['fps']:.6f}\n")
            f.write(f"file '{os.path.abspath(fr[-1]).replace(os.sep, '/')}'\n")
        # interpolación a 1080 (1,9 fot/s frente a 1,25 a 2K, medido) y escalado final a W x H
        ri = '1920:1080' if W > H else '1080:1920'
        vf = f"scale={ri}:flags=lanczos,minterpolate=fps={m['fps']}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale={W}:{H}:flags=lanczos"
        subprocess.run([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-vf', vf, '-r', str(m['fps']),
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', os.path.join(OUT, p + '.mp4')], check=True)
    man[p] = dict(tipo=m['tipo'], dur=m['dur'], fotogramas=m['fotogramas'], motivo=m.get('motivo', ''), motor=m.get('motor', 'EEVEE'))
    if m['tipo'] == 'anim' and m.get('dur_anim'): man[p]['dur_anim'] = m['dur_anim']
    tot += m['fotogramas']; print(f"{p:14s} {m['tipo']:5s} {m['fotogramas']:5d} fot.  {m.get('motivo', '')}")
fm = os.path.join(OUT, 'planos.json')
if SOLO and os.path.exists(fm): man = {**json.load(open(fm, encoding='utf-8')), **man}
json.dump(man, open(fm, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
seg = sum(v['dur'] for v in man.values())
print(f'TOTAL {tot} fotogramas de Blender para {seg:.1f} s (a 30 fps habrían sido {round(seg * 30)}: {100 - 100 * tot / max(1, seg * 30):.0f} % menos)')
