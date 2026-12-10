// @ts-nocheck
// Vídeo 27 — Enterrado vivo · Parte 3 (copia de EnterradoBlender2.tsx; prueba de 36 s). Antes: vídeo 26 — Parte 2 (copia adaptada de EnterradoBlender.tsx) (serie de ficción en 2.ª persona). Estilo «grabación encontrada» (Lemo-Opuscar,
// Liminal Found Footage) adaptado a la cámara de un móvil: el fondo es Blender (motor/blender_enterrado.py →
// public/enterrado/blender.mp4); aquí van el ruido de cámara de poca luz, REC y batería, subtítulos de subtitulado
// (mono, caja negra, clave en amarillo), las cifras, la pantalla del móvil y la tumba del siglo XIX como foto vieja.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './enterrado3.json';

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



const GOL = (() => [[T(8) - 1.6, 0.5], [T(8) - 1.0, 0.5], [T(8) - 0.4, 0.6], [kw(8, 'izquierda'), 0.6]])();
const impulso = (t: number) => GOL.reduce((a, [g, f]) => {const k = t - g; return a + (k >= 0 && k < 0.45 ? f * (1 - k / 0.45) ** 2 : 0);}, 0);
const T1 = 48.16;   // la tumba con campana de la Parte 1 (enterrado/blender.mp4) para la foto vieja de 1897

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


// el haz de la linterna que baja por el tubo: resplandor y rayos desde la boca
const Haz: React.FC<{t: number; f: number; k: number}> = ({t, f, k}) => {
  const i = fase(t);
  const mira = i === 8 ? Math.min(1, Math.max(0, (t - T(8)) / 0.5)) * (1 - Math.min(1, Math.max(0, (t - kw(8, 'golpear') - 0.2) / 0.7))) : 0;
  const x = 520 + mira * 700 + Math.sin(t * 0.7) * 20, y = 1000 + Math.sin(t * 0.5) * 20 + mira * 200;
  const tiem = 1 + 0.25 * Math.sin(t * 23) * (i === 7 ? 1 : 0) + 0.08 * Math.sin(t * 5.1);
  const o = k * tiem;
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: o}}>
    <defs><radialGradient id="hz"><stop offset="0" stopColor="#fff6e0" stopOpacity="0.95" /><stop offset="0.25" stopColor="#ffe2a8" stopOpacity="0.45" /><stop offset="1" stopColor="#000" stopOpacity="0" /></radialGradient>
      <linearGradient id="ry" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff1d0" stopOpacity="0.5" /><stop offset="1" stopColor="#fff1d0" stopOpacity="0" /></linearGradient></defs>
    {Array.from({length: 7}).map((_, j) => {const a = -0.9 + j * 0.3 + Math.sin(t * 0.6 + j) * 0.05, L = 900 + 200 * hash(j, 3), w = 40 + 60 * hash(j, 5);
      return <polygon key={j} points={`${x},${y} ${x + Math.sin(a) * L - w},${y + Math.cos(a) * L} ${x + Math.sin(a) * L + w},${y + Math.cos(a) * L}`} fill="url(#ry)" opacity={0.35 + 0.25 * Math.sin(t * 2 + j * 1.7)} />;})}
    <circle cx={x} cy={y} r={520} fill="url(#hz)" />
  </svg>;
};

const Toc: React.FC<{t: number; a: number; k: number}> = ({t, a, k}) => {
  if (t < a || t > a + 0.9) return null;
  const p = interpolate(t, [a, a + 0.15], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.05, a + 0.6, a + 0.9], [0, 0.9, 0.9, 0], cl);
  return <div style={{position: 'absolute', left: 60 + (k % 2) * 80, top: 760 + k * 170, opacity: o, transform: `scale(${p}) rotate(-8deg)`, fontFamily: SANS, fontWeight: 800, fontSize: 120, color: ROJO, textShadow: '0 0 30px #000'}}>TOC</div>;
};

export const EnterradoBlender3: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t), imp = Math.min(1.5, impulso(t));
  const vieja = i === 4 || i === 5;
  const dx = (hash(f, 1) - 0.5) * 22 * imp, dy = (hash(f, 2) - 0.5) * 22 * imp;
  const flash = interpolate(t, [0, 0.08, 0.35], [0, 0.4, 0], cl);   // el haz se enciende y te ciega
  const vivo = i === 7 && t >= kw(7, 'sigues') - 0.1;
  return <AbsoluteFill style={{background: '#000'}}>
    {vieja ? <>
      <AbsoluteFill style={{filter: 'sepia(0.9) contrast(1.25) brightness(1.15) blur(0.6px)'}}>
        <Sequence from={Math.round(T(4) * FPS)}><OffthreadVideo src={staticFile('enterrado/blender.mp4')} muted startFrom={Math.round(T1 * FPS)} playbackRate={0.72} style={{width: W, height: H}} /></Sequence>
      </AbsoluteFill>
      <Vieja f={f} />
    </> : <>
      <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.04)`, filter: `saturate(0.85) contrast(1.12) brightness(${1.08 + 0.25 * Math.min(1, imp)}) blur(0.4px)`}}>
        <OffthreadVideo src={staticFile('enterrado3/blender.mp4')} muted startFrom={4} style={{width: W, height: H}} />
      </AbsoluteFill>
      <Haz t={t} f={f} k={i >= 9 ? 0.5 : 1} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 48% 52%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.78) 100%)'}} />
      <Ruido f={f} k={0.15 + 0.12 * Math.min(1, imp)} />
      <Bloques f={f} k={Math.min(1, imp - 0.5) + (vivo && t < kw(7, 'sigues') + 0.3 ? 0.8 : 0)} />
      {flash > 0 && <AbsoluteFill style={{background: '#fff8e8', opacity: flash}} />}
    </>}
    {/* gancho */}
    {t < 2.6 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.3, 2.6], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 3 · GANÓ LA B</div>
      {['ALGUIEN', 'TE MIRA', 'DESDE ARRIBA'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 2 ? 118 : 130, lineHeight: 1.02, color: k === 2 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Cifra t={t} a={kw(4, '1897')} b={kw(5, 'pecho')} txt="1897" sub="ataúd con tubo a la superficie" y={1180} color="#f3e2b8" />
    {i === 5 && [['PECHO SE MUEVE', kw(5, 'pecho')], ['TUBO SE ABRE', kw(5, 'tubo')], ['SUBE LA BANDERA', kw(5, 'bandera')], ['SUENA LA CAMPANA', kw(5, 'campana')]].map(([txt, a], k) => t >= a - 0.1 &&
      <div key={k} style={{position: 'absolute', left: 90, top: 1060 + k * 120, fontFamily: MONO, fontWeight: 800, fontSize: 56, color: k === 3 ? AMAR : '#f3e2b8', textShadow: '0 0 14px #000, 3px 3px 0 #000',
        transform: `translateX(${interpolate(t, [a - 0.1, a + 0.15], [-80, 0], {...cl, easing: BACK})}px)`, opacity: interpolate(t, [a - 0.1, a + 0.1], [0, 1], cl)}}>{k + 1}. {txt}</div>)}
    {vivo && t < T(8) + 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1240, textAlign: 'center', transform: `translate(${Math.sin(t * 50) * 6}px, 0) scale(${interpolate(t, [kw(7, 'sigues') - 0.1, kw(7, 'sigues') + 0.2], [1.6, 1], {...cl, easing: BACK})})`}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 130, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>¿SIGUES VIVO?</div>
    </div>}
    {GOL.map(([a], k) => <Toc key={k} t={t} a={a} k={k} />)}
    {i === 8 && t >= kw(8, 'golpear') && <div style={{position: 'absolute', left: 0, right: 0, top: 1240, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 64, color: '#fff', textShadow: '0 0 14px #000', opacity: interpolate(t, [kw(8, 'golpear'), kw(8, 'golpear') + 0.3], [0, 1], cl)}}>[ SILENCIO ]</div>}
    {i >= 9 && <AbsoluteFill style={{background: 'rgba(0,0,0,0.45)'}} />}
    {i >= 9 && [['A', 'CONTESTAS', 'Y PIDES AYUDA', '#4da3ff', kw(9, 'contestas')], ['B', 'TE HACES', 'EL MUERTO', AMAR, kw(9, 'haces')]].map(([l, a1, a2, cc, a0], k) => t >= a0 - 0.25 &&
      <div key={l} style={{position: 'absolute', left: 70, right: 70, top: 560 + k * 400, height: 340, borderRadius: 36, background: 'rgba(12,12,14,0.92)', border: `6px solid ${cc}`, display: 'flex', alignItems: 'center', gap: 36, padding: '0 40px',
        transform: `scale(${interpolate(t, [a0 - 0.25, a0], [0.5, 1], {...cl, easing: BACK}) * (i === 10 ? 1 + 0.03 * Math.sin(t * 6 + k * 3) : 1)})`}}>
        <div style={{width: 210, height: 210, borderRadius: 105, flexShrink: 0, background: cc, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 160, color: '#111', lineHeight: 1}}>{l}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 74, color: '#fff', lineHeight: 1.05}}>{a1}<br /><span style={{color: cc}}>{a2}</span></div>
      </div>)}
    {i === 10 && t >= kw(10, 'votado') - 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1400, textAlign: 'center',
      transform: `scale(${interpolate(t, [kw(10, 'votado') - 0.3, kw(10, 'votado')], [0.5, 1], {...cl, easing: BACK})})`}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 62, color: '#111', whiteSpace: 'nowrap'}}>VOTA EN COMENTARIOS ▼</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 46, color: '#fff', marginTop: 20, textShadow: '0 0 12px #000'}}>LO MÁS VOTADO DECIDE LA PARTE 4</div>
    </div>}
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('enterrado3/mezcla.wav')} />}
  </AbsoluteFill>;
};

export const EnterradoPortada3: React.FC = () => {
  const t = 1.6;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'saturate(0.85) contrast(1.15) brightness(1.15)'}}>
      <OffthreadVideo src={staticFile('enterrado3/blender.mp4')} muted startFrom={Math.round(t * FPS)} style={{width: W, height: H}} />
    </AbsoluteFill>
    <Haz t={t} f={0} k={1} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 48% 52%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.8) 100%)'}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center'}}>
      {['ALGUIEN', 'TE MIRA', 'DESDE ARRIBA'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 2 ? 128 : 150, lineHeight: 1.0, color: k === 2 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1450, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 110, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>¿SIGUES VIVO?</div>
    <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 3</div>
  </AbsoluteFill>;
};
