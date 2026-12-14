# Techo de fotogramas de Blender para un vídeo entero (modo híbrido, 2026-12-14) y estimación de tiempo con lo MEDIDO.
# Uso: python motor/presupuesto.py videos/NN [techo=500]
# Entrada: videos/NN/duraciones.json {plano: s} (motor/duraciones_planos.py) y en plan.json "anim": [planos con movimiento
#   3D real] (el resto, fijos). Si un plano no está en "anim", va fijo: 1 fotograma Cycles + movimiento 2D en Remotion.
# Reparte lo que queda del techo entre los planos animados: frame_step 2 (12 fps reales) si cabe, si no 3 (8) o 4 (6);
#   si aún no cabe, se anima solo el tramo inicial (dur_anim) y el resto se congela con zoom 2D en Remotion.
# Salida: videos/NN/presupuesto.json {plano: {tipo, paso, dur_anim}} -> PRESUPUESTO=... en blender_base.renderizar.
import json, sys, os, math
sys.stdout.reconfigure(encoding='utf-8')
D = sys.argv[1].rstrip('/'); TECHO = int(sys.argv[2]) if len(sys.argv) > 2 else 500
DUR = json.load(open(D + '/duraciones.json', encoding='utf-8'))
P = json.load(open(D + '/plan.json', encoding='utf-8')); ANIM = set(P.get('anim', []))
FPS = 24
# tiempos medidos en la RTX 2060 (Whittier, 2560x1440, 2026-12-14)
T_CYC, T_EEV = 10.0, 6.3            # s por fotograma: Cycles 16 muestras + denoiser / EEVEE final
ARR_CYC, ARR_EEV = 12.0, 25.0       # arranque por proceso: construir escena (+ compilar shaders en EEVEE)
fijos = [p for p in DUR if p not in ANIM]; anim = [p for p in DUR if p in ANIM]
queda = TECHO - len(fijos)
if queda < 0: sys.exit(f'{len(fijos)} planos fijos ya superan el techo de {TECHO}')
out = {p: dict(tipo='fija') for p in fijos}
tot24 = sum(DUR[p] * FPS for p in anim)
paso = next((s for s in (2, 3, 4) if tot24 / s <= queda), 4)
escala = min(1.0, queda / (tot24 / paso)) if anim else 1.0   # si ni a 6 fps cabe, se acorta el tramo animado
for p in anim:
    da = round(DUR[p] * escala, 2); out[p] = dict(tipo='anim', paso=paso, dur_anim=da)
n_anim = sum(math.ceil(out[p]['dur_anim'] * FPS / paso) for p in anim)
while n_anim > queda and anim:   # el redondeo por plano puede pasarse unos fotogramas: recortar un poco el tramo animado
    for p in anim: out[p]['dur_anim'] = round(out[p]['dur_anim'] - paso / FPS, 2)
    n_anim = sum(math.ceil(out[p]['dur_anim'] * FPS / paso) for p in anim)
json.dump(out, open(D + '/presupuesto.json', 'w', encoding='utf-8'), indent=1)
seg = sum(DUR.values())
t_bl = len(fijos) * (T_CYC + ARR_CYC) + n_anim * T_EEV + len(anim) * ARR_EEV
t_int_tot = sum(out[p]['dur_anim'] * FPS for p in anim) / 1.9   # minterpolate (CPU) a 1080 + escalado: 1,9 fot/s medido
t_int = max(0, t_int_tot - t_bl) + (max(out[p]['dur_anim'] for p in anim) * FPS / 1.9 if anim else 0)   # va a la vez que Blender (GPU): solo cuenta lo que sobresale
t_rem = seg * FPS / 13.0                                         # Remotion 2K: 13 fotogramas/s medido
print(f'{len(fijos)} fijos (Cycles) + {len(anim)} animados (EEVEE, paso {paso} = {FPS // paso} fps reales, {escala * 100:.0f} % del plano animado)')
print(f'FOTOGRAMAS de Blender: {len(fijos) + n_anim} (techo {TECHO}); a 30 fps habrían sido {round(seg * 30)}')
print(f'TIEMPO: Blender {t_bl / 60:.0f} min + interpolación {t_int / 60:.1f} min (de {t_int_tot / 60:.0f}, el resto a la vez) + Remotion 2K {t_rem / 60:.0f} min = {(t_bl + t_int + t_rem) / 3600:.2f} h')
