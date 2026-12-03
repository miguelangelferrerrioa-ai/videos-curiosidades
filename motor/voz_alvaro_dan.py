# Voz del canal: Álvaro (Microsoft neural, es-ES) moldeada para imitar a Dan (ElevenLabs).
# Medido en 3 narraciones reales de Dan (vídeos 06, 07, 08) frente a Álvaro sin tocar:
#   - Tono: Dan mediana ~150 Hz; Álvaro ~121 Hz            -> +25 Hz en la síntesis.
#   - Entonación: Dan sube mucho en las palabras fuertes (p95 +9,5 st) y baja poco (p5 -6 st); Álvaro es simétrico (+7/-7)
#                                                           -> se estiran las subidas ×1,35 y se recogen las bajadas ×0,85 (PSOLA, Praat).
#   - Pausas: Dan hace muchas y cortas (5 cada 10 s, ~0,35 s); Álvaro pocas y largas (~1 s)
#                                                           -> se sintetiza trozo a trozo (corta en , . : ; ? …) y se pegan con pausas de Dan.
#   - Ritmo: ~2,85 palabras/s con pausas                    -> rate +12 %.
#   - Timbre: Dan más brillante y con cuerpo                -> ecualización automática que copia el espectro medio de Dan.
# Uso: python motor/voz_alvaro_dan.py guion.txt salida.wav   (una frase por línea, números en letra; "…" = pausa antes de revelar)
# Pruebas con edge-tts; para publicar/monetizar, la misma voz por Azure Speech (licencia comercial, capa gratis).
import sys, os, re, io, asyncio, subprocess, tempfile, numpy as np, soundfile as sf, librosa, parselmouth
from parselmouth.praat import call
import edge_tts

VOZ, RATE, PITCH = 'es-ES-AlvaroNeural', '+12%', '+30Hz'
PAUSA = {',': 0.18, ';': 0.25, ':': 0.27, '.': 0.34, '?': 0.42, '!': 0.38, '…': 0.48, 'fin': 0.42}
SUBIDA, BAJADA, SR = 1.35, 0.85, 24000
REF = ['videos/06-sol/voz_eleven/narracion.wav', 'videos/07-agua/voz_eleven/narracion.wav', 'videos/08-mosquitos/voz_eleven/narracion.wav']
PROXY = os.environ.get('HTTPS_PROXY')

def trozos(texto):
    out = []
    for linea in [l.strip() for l in texto.replace('...', '…').splitlines() if l.strip()]:
        partes = re.findall(r'[^,;:.?!…]+[,;:.?!…]*', linea)
        for p in partes:
            p = p.strip()
            if not re.search(r'\w', p): continue
            fin = p[-1] if p[-1] in PAUSA else 'fin'
            out.append((p, fin))
        if out: out[-1] = (out[-1][0], out[-1][1] if out[-1][1] != ',' else '.')
    return out

async def sintetiza(t):
    c = edge_tts.Communicate(t, VOZ, rate=RATE, pitch=PITCH, proxy=PROXY); b = b''
    async for ch in c.stream():
        if ch['type'] == 'audio': b += ch['data']
    y, sr = librosa.load(io.BytesIO(b), sr=SR, mono=True)
    yt, _ = librosa.effects.trim(y, top_db=38)
    return yt

def entonacion(y):
    snd = parselmouth.Sound(y, SR)
    man = call(snd, 'To Manipulation', 0.01, 60, 400)
    tier = call(man, 'Extract pitch tier')
    n = call(tier, 'Get number of points')
    ts = [call(tier, 'Get time from index', i) for i in range(1, n + 1)]
    fs = np.array([call(tier, 'Get value at index', i) for i in range(1, n + 1)])
    if n < 5: return y
    med = np.median(fs); st = 12 * np.log2(fs / med)
    st2 = np.where(st > 0, st * SUBIDA, st * BAJADA)
    call(tier, 'Remove points between', 0, snd.duration)
    for t, s in zip(ts, st2): call(tier, 'Add point', t, med * 2 ** (s / 12))
    call([man, tier], 'Replace pitch tier')
    return call(man, 'Get resynthesis (overlap-add)').values[0]

def espectro(y, sr):
    S = np.abs(librosa.stft(y, n_fft=4096)) ** 2; e = S.sum(0)
    return S[:, e > np.percentile(e, 40)].mean(1)

def eq_dan(y):
    fr = librosa.fft_frequencies(sr=SR, n_fft=4096)
    dan = sum(espectro(librosa.load(f, sr=SR, duration=60)[0], SR) for f in REF if os.path.exists(f))
    yo = espectro(y, SR); dan, yo = dan / dan.sum(), yo / yo.sum()
    bandas = np.geomspace(70, 11000, 28); g = []
    for b in bandas:
        m = (fr > b / 1.12) & (fr < b * 1.12); g.append(10 * np.log10(dan[m].mean() / yo[m].mean()))
    g = np.array(g); g -= np.interp(800, bandas, g); g = np.convolve(np.pad(g, 1, mode='edge'), [0.25, 0.5, 0.25], 'valid'); g = np.clip(g, -10, 9)
    return "firequalizer=gain_entry='" + ';'.join(f'entry({b:.0f},{x:.1f})' for b, x in zip(bandas, g)) + "'"

def main():
    texto, out = open(sys.argv[1]).read(), sys.argv[2]
    piezas = []
    for t, fin in trozos(texto):
        y = entonacion(asyncio.run(sintetiza(t)))
        piezas += [y, np.zeros(int(SR * PAUSA[fin]))]
    y = np.concatenate(piezas).astype(np.float32)
    tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, y, SR)
    # 48 kHz + excitador (Edge sale a 24 kHz y le falta el «aire» de 12-16 kHz de Dan), EQ de Dan, compresión ligera
    # (Dan: LRA ~3 LU, ataques nítidos) y un suelo de sala a -66 dB (Dan nunca tiene silencio digital absoluto).
    f = ('aresample=48000,aexciter=amount=4:drive=6:freq=5500:ceil=16000:blend=0,' + eq_dan(y) +
         ',acompressor=threshold=-24dB:ratio=1.5:attack=20:release=120:makeup=1,aresample=48000')
    dur = len(y) / SR
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-f', 'lavfi', '-i', f'anoisesrc=c=pink:a=0.0006:d={dur + 1}:r=48000',
                    '-filter_complex', f'[0]{f}[v];[1]highpass=f=120,lowpass=f=9000[n];[v][n]amix=inputs=2:normalize=0:duration=first',
                    '-ar', '48000', '-ac', '1', tmp + '2.wav'], check=True)
    # volumen a -16 LUFS sin comprimir más (Dan conserva ~3 LU de dinámica)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp + '2.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp + '2.wav', '-af', f'volume={-16 - lufs:.2f}dB,alimiter=limit=0.84:level=0', out], check=True)
    os.remove(tmp + '2.wav')
    os.remove(tmp); print('ok', out, round(len(y) / SR, 2), 's')

if __name__ == '__main__': main()
