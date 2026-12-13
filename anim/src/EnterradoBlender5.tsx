// @ts-nocheck
// Vídeo 32 — Enterrado vivo · Parte 5 (FINAL; ganó la B). Copia de EnterradoBlender4.tsx: mismo estilo de grabación encontrada
// (ruido de cámara, subtítulos mono en caja negra, clave en amarillo). Fondo: planos de motor/blender_enterrado5.py
// (public/enterrado5/*.mp4 + fin.jpg) y la película vieja de la Parte 1 para el dato de 1832.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './enterrado5.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const AMAR = '#FFD23F', ROJO = '#ff3b30';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
const fase = (t: number) => {let k = 0; for (let i = 0; i < F.length; i++) if (t >= T(i) - 0.05) k = i; return k;};
const MONO = 'JetBrains Mono', SANS = 'Montserrat';

// ---------- subtítulos: grupos de hasta ~3 palabras / 16 letras, caja negra de subtitulado ----------
const CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && nz(w) === c || (c.length > 3 && nz(w).startsWith(c)));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number}> = ({t}) => {
  if (t < 2.4) return null;  // el gancho manda en los primeros segundos
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  const fr = F[i], tr = TROZOS[i];
  if (t > fr.words[fr.words.length - 1].b + 0.7 && i < F.length - 1) return null;
  let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  const vis = tr[n].filter(j => t >= fr.words[j].a - 0.04);
  if (!vis.length) return null;
  const a0 = fr.words[tr[n][0]].a - 0.04, p = interpolate(t, [a0, a0 + 0.12], [0.85, 1], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 170, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${p})`, background: 'rgba(0,0,0,0.88)', padding: '14px 26px 10px'}}>
      <span style={{fontFamily: MONO, fontWeight: 800, fontSize: 82, lineHeight: 1.05, color: '#fff', textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : '#fff', marginLeft: k ? 26 : 0}}>{fr.words[j].w.replace(/[«»"]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};



const T1 = 48.16, T1F = 56.48;   // la tumba de la Parte 1 (enterrado/blender.mp4), como película vieja de los ladrones de cuerpos
// ---------- ruido de cámara de móvil con poca luz ----------
const Ruido: React.FC<{f: number; k: number}> = ({f, k}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: k}}>
  <filter id="rn"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rn)" />
</svg>;
const Bloques: React.FC<{f: number; k: number}> = ({f, k}) => {  // macrobloques de compresión en los golpes y saltos
  if (k < 0.05) return null;
  const n = Math.floor(6 + 20 * k);
  return <>{Array.from({length: n}).map((_, j) => {const x = Math.floor(hash(f, j) * 16) * 68, y = Math.floor(hash(j, f) * 28) * 68, s = 68 * (1 + Math.floor(hash(f + j, 3) * 3));
    return <div key={j} style={{position: 'absolute', left: x, top: y, width: s, height: s * 0.5, background: `rgba(${60 + hash(j, 9) * 60},${45 + hash(j, 8) * 40},${30 + hash(j, 7) * 30},${0.35 * k})`, mixBlendMode: 'hard-light'}} />;})}</>;
};


// ---------- cifras grandes ----------
const Cifra: React.FC<{t: number; a: number; b: number; txt: string; sub?: string; y?: number; color?: string}> = ({t, a, b, txt, sub, y = 1220, color = AMAR}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 170, lineHeight: 1, color, textShadow: '0 0 30px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -4}}>{txt}</div>
    {sub && <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 52, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000', textTransform: 'uppercase'}}>{sub}</div>}
  </div>;
};


// ---------- la tumba del siglo XIX: foto/película vieja ----------
const Vieja: React.FC<{f: number}> = ({f}) => <>
  <AbsoluteFill style={{background: 'rgba(120,80,30,0.25)', mixBlendMode: 'multiply'}} />
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    {Array.from({length: 5}).map((_, j) => {const x = hash(Math.floor(f / 2), j) * W; return <line key={j} x1={x} y1={0} x2={x + (hash(j, f) - 0.5) * 30} y2={H} stroke="rgba(250,240,220,0.35)" strokeWidth={1 + hash(f, j) * 2} />;})}
    {Array.from({length: 14}).map((_, j) => <circle key={'p' + j} cx={hash(f, j + 40) * W} cy={hash(j + 40, f) * H} r={1 + hash(j, f + 3) * 5} fill={hash(j, f) > 0.5 ? 'rgba(20,10,0,0.7)' : 'rgba(255,245,220,0.6)'} />)}
  </svg>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(10,5,0,0.75) 100%)', opacity: 0.85 + 0.15 * hash(f, 77)}} />
</>;




// un plano de Blender estirado al tramo [a, b] del audio
const Clip: React.FC<{src: string; a: number; b: number; dur: number; f: number; brillo?: number}> = ({src, a, b, dur, f, brillo = 1.1}) => {
  const rate = Math.min(1.6, Math.max(0.55, dur / (b - a)));
  return <Sequence from={Math.round(a * FPS)} durationInFrames={Math.round((b - a) * FPS) + 1}>
    <AbsoluteFill style={{filter: `saturate(0.85) contrast(1.12) brightness(${brillo}) blur(0.4px)`}}>
      <OffthreadVideo src={staticFile('enterrado5/' + src + '.mp4')} muted playbackRate={rate} style={{width: W, height: H}} />
    </AbsoluteFill>
  </Sequence>;
};
// la pantalla del móvil de la tumba vacía: vuestra conversación de las Partes 1–2
const CHAT: [string, boolean][] = [['No grites. Te estoy oyendo.', false], ['¿Quién eres? Sácame de aquí.', true], ['Estoy enterrado a tu lado.', false], ['Hay un tubo de aire. Esta noche vuelve a por ti.', false]];
const Chat: React.FC<{t: number; a: number; b: number}> = ({t, a, b}) => {
  if (t < a || t > b) return null;
  const o = interpolate(t, [a, a + 0.3, b - 0.3, b], [0, 1, 1, 0], cl), p = interpolate(t, [a, a + 0.4], [0.7, 1], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 190, top: 520, width: 700, height: 1100, borderRadius: 70, background: '#0b0b0d', border: '14px solid #1c1c1f', opacity: o, transform: `scale(${p}) rotate(-4deg)`,
    boxShadow: '0 0 120px rgba(150,190,255,0.45)', overflow: 'hidden'}}>
    <div style={{background: '#1d2330', padding: '40px 30px 20px', fontFamily: SANS, fontWeight: 800, fontSize: 38, color: '#fff', textAlign: 'center'}}>Número desconocido</div>
    {CHAT.map(([m, yo], k) => t >= a + 0.4 + k * 0.55 && <div key={k} style={{display: 'flex', justifyContent: yo ? 'flex-end' : 'flex-start', padding: '16px 26px 0'}}>
      <div style={{maxWidth: 480, background: yo ? '#2a7d4f' : '#2b2f38', borderRadius: 30, padding: '16px 24px', fontFamily: SANS, fontWeight: 600, fontSize: 38, color: '#fff', lineHeight: 1.2,
        transform: `scale(${interpolate(t, [a + 0.4 + k * 0.55, a + 0.6 + k * 0.55], [0.6, 1], {...cl, easing: BACK})})`}}>{m}</div>
    </div>)}
  </div>;
};
const Grande: React.FC<{t: number; a: number; b: number; txt: React.ReactNode; y?: number; color?: string; size?: number}> = ({t, a, b, txt, y = 1250, color = '#fff', size = 110}) => {
  if (t < a || t > b) return null;
  return <div style={{position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color,
    textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)', opacity: interpolate(t, [a, a + 0.1, b - 0.25, b], [0, 1, 1, 0], cl),
    transform: `scale(${interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK})})`}}>{txt}</div>;
};

export const EnterradoBlender5: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t);
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const vieja = i === 9;
  const MADERA = kw(3, 'romperse') + 0.35;
  const sacudida = Math.max(0, 1 - Math.abs(t - MADERA) / 0.4) + (i === 8 ? 0.25 : 0);
  const dx = (hash(f, 1) - 0.5) * 18 * sacudida, dy = (hash(f, 2) - 0.5) * 18 * sacudida;
  const finK = interpolate(t, [T(10) - 0.15, D.total], [1, 1.12], cl);
  return <AbsoluteFill style={{background: '#000'}}>
    {vieja ? <>
      <AbsoluteFill style={{filter: 'sepia(0.9) contrast(1.25) brightness(1.15) blur(0.6px)'}}>
        <Sequence from={Math.round(S(9) * FPS)}><OffthreadVideo src={staticFile('enterrado/blender.mp4')} muted startFrom={Math.round(48.16 * FPS)} playbackRate={(56.48 - 48.16) / (T(10) - S(9))} style={{width: W, height: H}} /></Sequence>
      </AbsoluteFill>
      <Vieja f={f} />
    </> : <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.04)`}}>
      <Clip src="gancho" a={0} b={S(2)} dur={5.5} f={f} />
      <Clip src="sube" a={S(2)} b={S(4)} dur={10} f={f} />
      <Clip src="tumba" a={S(4)} b={S(6)} dur={9} f={f} brillo={1.2} />
      <Clip src="cuerda" a={S(6)} b={S(8)} dur={8.5} f={f} />
      <Clip src="salir" a={S(8)} b={S(9)} dur={6.5} f={f} brillo={1.2} />
      {t >= S(10) && <AbsoluteFill style={{transform: `scale(${finK})`, filter: 'saturate(0.85) contrast(1.1) brightness(1.2)'}}><Img src={staticFile('enterrado5/fin.jpg')} style={{width: W, height: H}} /></AbsoluteFill>}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.78) 100%)'}} />
      <Ruido f={f} k={0.15 + 0.1 * sacudida} />
      <Bloques f={f} k={Math.min(1, sacudida * 0.8)} />
      {/* «nada»: negro y silencio */}
      {i === 3 && <AbsoluteFill style={{background: '#000', opacity: interpolate(t, [kw(3, 'nada') - 0.2, kw(3, 'nada'), T(4) - 0.4, T(4) - 0.15], [0, 0.85, 0.85, 0], cl)}} />}
    </AbsoluteFill>}
    {/* gancho */}
    {t < 2.8 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.5, 2.8], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 5 · FINAL · GANÓ LA B</div>
      {['SÁCALO', 'A ÉL PRIMERO'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 1 ? 110 : 150, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Grande t={t} a={kw(2, 'alejan')} b={T(3) - 0.1} txt="◀ SE VA A LA OTRA TUMBA" size={58} y={1300} />
    <Grande t={t} a={kw(3, 'nada')} b={T(4) - 0.2} txt="SILENCIO" size={130} />
    <Grande t={t} a={kw(4, 'vacia')} b={kw(4, 'movil') - 0.05} txt="VACÍA" size={170} color={ROJO} y={1350} />
    <Chat t={t} a={kw(4, 'movil')} b={T(6) - 0.1} />
    <Grande t={t} a={kw(5, 'suyos') - 0.05} b={T(6) - 0.1} txt={<>LOS MENSAJES<br /><span style={{color: AMAR}}>ERAN SUYOS</span></>} size={80} y={1650} />
    <Grande t={t} a={kw(6, 'fresco') - 0.1} b={T(7) - 0.1} txt={<>CUERPO FRESCO<br /><span style={{color: AMAR}}>= MÁS DINERO</span></>} size={90} />
    <Grande t={t} a={kw(8, 'corres')} b={T(9) - 0.1} txt="CORRE" size={170} color={AMAR} />
    <Cifra t={t} a={kw(9, '1832')} b={kw(9, 'ladrones') - 0.1} txt="1832" sub="ley de anatomía" y={1150} />
    <Grande t={t} a={kw(9, 'desaparecieron') - 0.05} b={T(10) - 0.1} txt={<>FIN DE LOS<br /><span style={{color: AMAR}}>LADRONES DE CUERPOS</span></>} size={78} />
    {i === 10 && <div style={{position: 'absolute', left: 0, right: 0, top: 700, textAlign: 'center', transform: `scale(${interpolate(t, [T(10), T(10) + 0.3], [1.8, 1], {...cl, easing: BACK})})`}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 260, color: '#fff', lineHeight: 1, textShadow: '0 0 50px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>FIN</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 46, color: AMAR, marginTop: 20, textShadow: '0 0 12px #000'}}>ENTERRADO VIVO · 5/5</div>
      {t >= kw(10, 'que') && <div style={{display: 'inline-block', marginTop: 520, background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 58, color: '#111'}}>¿QUÉ HABRÍAS HECHO TÚ? ▼</div>}
    </div>}
    {i !== 10 && <Subtitulo t={t} />}
    {audio && <Audio src={staticFile('enterrado5/mezcla.wav')} />}
  </AbsoluteFill>;
};

export const EnterradoPortada5: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'saturate(0.9) contrast(1.15) brightness(1.3)'}}><Img src={staticFile('enterrado5/portada_fondo.jpg')} style={{width: W, height: H}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.8) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 170, textAlign: 'center'}}>
    {['LA TUMBA', 'ESTABA VACÍA'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 1 ? 118 : 160, lineHeight: 1.02, color: k === 1 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1450, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 100, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>EL FINAL</div>
  <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 5 · FINAL</div>
</AbsoluteFill>;
