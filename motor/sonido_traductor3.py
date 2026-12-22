# Sonido de «El traductor de casas · Parte 2» (vídeo 54), sincronizado con motor/blender_traductor3.py. Todo CC0 o sintetizado.
# La clave es el silencio: a los 8 s se apagan lluvia, reloj y pasos; vuelven con los dos golpes a tu espalda (19,6 s).
# Uso: python motor/sonido_traductor3.py  -> videos/54-traductor-2/mezcla.wav y anim/public/traductor3/mezcla.wav
import os
S_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sonido_traductor2.py'), encoding='utf-8').read(); TOTAL = 53.0
exec(S_[:S_.index('# ---------- ambiente')].replace('TOT = 52.2', f'TOT = {TOTAL}')); exec(S_[S_.index('def latido'):S_.index('for k in range(2): latido')]); exec(S_[S_.index('def escribe'):S_.index("pon('foley/foley-paper-slide', 12.35")]); exec(S_[S_.index('def arana'):S_.index('for k in range(17): arana')])
PARA, SIGUE, CRUJ, PORT, APAGA = 8.07, 19.62, 24.62, 40.84, 52.62
# ---------- ambiente ----------
r = rng.standard_normal((N, 2)); fuerte = np.stack([f_('band', [900, 9000], r[:, c]) for c in (0, 1)], 1); sordo = np.stack([f_('low', 420, r[:, c]) for c in (0, 1)], 1)
llueve = np.where(t < 9.13, 1.0, 0.0) + sm(SIGUE, SIGUE + .05, t) * (1 - sm(PORT - .05, PORT, t)); mira_p = 1 + 1.2 * sm(8.5, 9.0, t) * (t < 9.13) + .3 * ((t > 20.8) & (t < 29.3)); puerta = llueve * mira_p
gotas = np.zeros((N, 2))
for c in (0, 1): im = (rng.random(N) < .0011) * rng.random(N) ** 3; gotas[:, c] = fftconvolve(im, f_('band', [1500, 7000], rng.standard_normal(500)) * np.exp(-np.arange(500) / 70))[:N]
amb = (fuerte * .014 + gotas * .17) * puerta[:, None] + sordo * (.012 + .055 * llueve + .03 * (t > PORT))[:, None]
dron = np.sin(2 * np.pi * 43 * t) + .55 * np.sin(2 * np.pi * 64.7 * t + 1) + .35 * np.sin(2 * np.pi * 86.3 * t + np.sin(t * .7))
viva = 1 - sm(PARA, PARA + .1, t) * (1 - sm(SIGUE, SIGUE + .05, t)); nivel = (.05 + .05 * sm(20.5, 24.6, t) + .04 * sm(30, 38.3, t)) * viva * (1 - .85 * ((t > PORT) & (t < 41.6))); amb += (dron * nivel * .62)[:, None]; amb *= (1 - sm(APAGA + .1, APAGA + .14, t))[:, None]
for k, s in enumerate(np.arange(.25, 10.9, .5 / .85 if False else .588)): pon('reloj', s, .16 + (.30 if s > 9.9 else 0), .1, .6, 1.0 if k % 2 else .92, dur=.35)
pon('reloj', 10.95, .85, 0, .9, .6, dur=.5)
for k, s in enumerate(np.arange(SIGUE + .5, 40.5, 1.0)): pon('reloj', s, .08, -.3, .8, 1.0 if k % 2 else .92, dur=.35)
# ---------- 0-1: la tubería llama y tú contestas igual ----------
def nudillos(a, g): pon('nudillo', a, g, -.35, .45, .92, ataque=True); pon('nudillo', a, g * .8, -.35, .4, .66, ataque=True); pon('salto', a, g * .35, -.3, .4, .8, lp=600)
for a, g in ((.0, .34), (.27, .38)): pon('tubo2', a, g, -.6, .6, .7)
for a in (.55, .98): nudillos(a, .95)
for a in (5.45, 5.92): nudillos(a, 1.05)
pon('foley/foley-paper-slide', 2.45, .35, 0, .15); pon('booms-and-bass/boom-hit-medium', 2.66, .4, 0, .3)
for k in range(3): arana(3.05 + .42 * k, .34, .42, -.15); arana(3.21 + .42 * k, .28, .34, -.05)
pon('cruje4', 7.3, .25, -.4, .7, .8, dur=.6)
pon('reverse-whooshes/reverse-whoosh-short-strong', PARA - .5, .4, 0, .3)   # aspira… y nada
# ---------- 2: silencio. Solo tu respiración y tu pulso ----------
L = int(1.5 * SR); q = np.arange(L) / SR; aire = f_('band', [350, 1800], rng.standard_normal(L)) * np.sin(np.pi * q / 1.5) ** 2; aire /= np.abs(aire).max()
for k, a in enumerate((8.9, 11.0, 13.2, 15.4, 17.4)): pon(aire, a, .055, 0, .02, 1.0 if k % 2 else .85)
for k, a in enumerate(np.arange(12.8, 19.4, .95)): latido(a, .16 + .03 * k)
# ---------- 3: responde a tu espalda ----------
for a, g in ((SIGUE, .95), (20.0, 1.15)): pon('tubo', a, g * .7, 0, .8, .72); pon('nudillo', a, g, 0, .8, .7, ataque=True); pon('salto', a, g * .8, 0, .7, .55, lp=800); pon('impacts/impact-deep-firm', a, g * .5, 0, .4, .8, lp=300)
pon('whooshes/whoosh-fast-soft', 20.32, .45, 0, .2)
for a in (20.45, 20.86, 20.98): pon('clic', a, .35, .1, .4)
pon('booms-and-bass/boom-hit-strong', 20.88, .85, 0, .5)
# ---------- 4: la boca cruje como una puerta ----------
for k, (a, g) in enumerate(((21.95, .30), (22.42, .42), (22.95, .5), (23.5, .6), (24.0, .7))): pon(f'cruje{["2", "3", "4"][k % 3]}', a - .02, g, 0, .45, .72 - .03 * k, dur=.6)
pon('risers-and-fallers/riser-1s-strong', CRUJ - 1.0, .32, 0, .3); pon('puerta', CRUJ, .62, 0, .7, .62, dur=1.6); pon('cruje', CRUJ, .7, 0, .7, .5); pon('cruje3', CRUJ + .72, .8, -.4, .8, .55); pon('cruje4', CRUJ + .9, .7, .4, .8, .6); pon('booms-and-bass/boom-hit-strong', CRUJ, .5, 0, .5)
for k in range(14): pon('foley/foley-wood-touch', CRUJ + .05 + .5 * rng.random(), .15 + .15 * rng.random(), rng.uniform(-.8, .8), .5, rng.uniform(.8, 1.5), dur=.3)
# ---------- 5: la mano escribe sola ----------
pon('foley/foley-paper-touch', 25.6, .35, 0, .1); escribe(26.75, 27.75, .55); escribe(27.95, 29.0, .6)
L = int(3.2 * SR); q = np.arange(L) / SR; su = f_('band', [1800, 6500], rng.standard_normal(L)) * np.clip(np.sin(2 * np.pi * q * 2.1) * np.sin(2 * np.pi * q * .31), 0, 1) ** 1.2; pon(su / np.abs(su).max(), 26.0, .10, .3, .9)
# ---------- 6-7: el papel se despega a tiras ----------
def rasga(a, d, g, pan):
    L = int(d * SR); q = np.arange(L) / L; n = L // 90 + 1; e = (rng.random(n) ** 5).repeat(90)[:L]; x = f_('band', [900, 7500], rng.standard_normal(L)) * (.18 + e) + .6 * f_('low', 500, rng.standard_normal(L)) * e; x *= np.minimum(1, q * 12) * (1 - q) ** .5; pon(x / np.abs(x).max(), a, g, pan, .3)
for k, a in enumerate((29.45, 29.62, 29.85, 30.05, 30.28, 30.5, 30.72)): rasga(a, 1.2 + .5 * rng.random(), .34, (-1) ** k * .45)
for k, a in enumerate((31.0, 31.3, 31.7)): pon('foley/foley-fabric-slide', a, .35, (-1) ** k * .3, .2)
pon('booms-and-bass/boom-hit-soft', 32.25, .5, 0, .3)
for k in range(12): arana(33.9 + .055 * k, .13, .22, rng.uniform(-.5, .5))
for i in range(8): arana(37.2 + .105 * i, .11, .42, -.2 + .05 * i); pon('writing-and-drawing/writing-pencil-tick', 37.24 + .105 * i, .25, 0, .1, .7)
arana(38.18, .32, .5, .1)
pon('reverse-whooshes/reverse-whoosh-medium-soft', 37.4, .4, 0, .3); pon('booms-and-bass/boom-hit-strong', 38.33, .9, 0, .5); pon('cinematic-hits/cinematic-slam-big', 38.33, .30, 0, .5)
# la pared se abomba y toma la forma del ojo: yeso que cruje, piedra que roza y gravilla que cae
_r = np.random.default_rng(38); L = int(.9 * SR); q = np.arange(L) / L; roce = f_('band', [120, 900], _r.standard_normal(L)) * (.35 + _r.random(L // 700 + 1).repeat(700)[:L]) * np.sin(np.pi * q) ** .7; pon(roce / np.abs(roce).max(), 38.1, .42, 0, .35)
for a_, g_, v_ in ((38.2, .5, .6), (38.42, .38, .85), (38.66, .3, .7)): pon('salto', a_, g_, 0, .35, v_); pon('cruje4', a_, g_ * .55, 0, .35, v_ * .75, dur=.3)
L = int(1.7 * SR); q = np.arange(L) / SR; im = (_r.random(L) < .0022 * np.exp(-q * .9)) * _r.random(L) ** 2; grav = fftconvolve(im, f_('band', [1400, 6500], _r.standard_normal(700)) * np.exp(-np.arange(700) / 90))[:L]; pon(grav / np.abs(grav).max(), 38.45, .55, .05, .3)
# ---------- 8: portazo y lápiz ----------
pon('puerta2', PORT - .45, .35, .2, .5, 1.1, dur=.45); pon('portazo', PORT, 1.15, 0, .55, .85, ataque=True); pon('cinematic-hits/cinematic-slam-big', PORT, .8, 0, .5, ataque=True)
L = int(1.6 * SR); q = np.arange(L) / SR; rod = f_('band', [500, 3200], rng.standard_normal(L)) * (np.abs(np.sin(2 * np.pi * (11 * q - 2.6 * q * q))) ** 6) * (.4 + .6 * q / 1.6); pon(rod / np.abs(rod).max(), 41.15, .55, 0, .45); pon('writing-and-drawing/writing-pencil-tick', 42.76, .8, 0, .3); pon('foley/foley-wood-touch', 42.76, .35, 0, .3, 1.6)
# ---------- 9-10: A o B ----------
lat = 43.4
while lat < 52.3: latido(lat, .40 + .03 * (lat - 43)); lat += 60 / (70 + 6 * (lat - 43.4))
for a in np.arange(45.62, 47.0, .15): pon('writing-and-drawing/writing-pencil-tick', a, .20, .1, .1, .8); arana(a, .13, .10, .1)
pon('whooshes/whoosh-fast-soft', 48.35, .4, 0, .2); L = int(3.6 * SR); q = np.arange(L) / SR; resp = f_('band', [180, 1100], rng.standard_normal(L)) * np.clip(np.sin(2 * np.pi * q * .75), 0, 1) ** 1.4; pon(resp / np.abs(resp).max(), 48.9, .26, .4, .7)
pon('cruje2', 49.98, .35, .5, .5, .7, dur=.5); pon('cruje3', 51.35, .5, .5, .6, .55); pon('puerta2', 51.6, .45, .5, .6, .6, dur=1.0)
pon('clic', APAGA, .5, 0, .4); nudillos(APAGA + .02, 1.0); pon('booms-and-bass/boom-hit-strong', APAGA, .6, 0, .5)
# ---------- mezcla (igual que la Parte 1) ----------
dentro = np.ones(N); cola = S_[S_.index('# ---------- reverberación'):].replace("D + 'voz_unida.wav'", "'videos/54-traductor-2/voz_unida.wav'").replace("D + 'mezcla_v2.wav'", "'videos/54-traductor-2/mezcla.wav'").replace('anim/public/traductor2', 'anim/public/traductor3').replace('(0.05 * dentro)', '(0.05 * dentro * (1 - .9 * ((t > 8.07) & (t < 19.62))))'); exec(cola)
for a, b, n in ((0, 8, 'antes'), (13, 19, 'silencio'), (24.6, 25.6, 'crujido'), (40.8, 41.3, 'portazo')): w = (t >= a) & (t < b); print(n, round(20 * np.log10(np.sqrt(np.mean(sfx[w] ** 2)) + 1e-9), 1), 'dB')
