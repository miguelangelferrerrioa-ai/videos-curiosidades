// @ts-nocheck
// Serie «El traductor de casas» (vídeos 52…): un componente para todas las partes; config abajo. (Basado en el vídeo 41 — Alguien vive en tu casa · Parte 3, FINAL A (ganó «abres los ojos»). Cierra la serie.
// Planos fijos de Blender (motor/blender_casa3.py → public/casa3a/*.jpg) con movimiento de cámara 2D, subtítulos en mono,
// el dato real (Denver 1941, «el Hombre Araña de Denver»), sirenas rojo/azul y pregunta abierta al final (sin votos).
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import J1 from './traductor1.json';

export const FPST = 24;
const FPS = FPST, W = 1080, H = 1920;
const AMAR = '#F59E0B', CIAN = '#38BDF8', ROJO = '#ef4444', AZUL = '#2f6bff', FONDO = '#0B1220', CLARO = '#F8FAFC', GRIS = '#94A3B8';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (F: any, i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;

const SANS = 'Montserrat', MONO = SANS;   // identidad del canal: todo en Montserrat

const trozos = (D: any) => D.frases.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay|si)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number; D: any}> = ({t, D}) => {
  const F = D.frases, TROZOS = trozos(D), CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
  const esClave = (i: number, w: string) => CLAVES[i].some(c => c && (nz(w) === c || (c.length > 3 && nz(w).startsWith(c))));
  if (t < 2.6) return null;
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  const fr = F[i], tr = TROZOS[i];
  if (t > fr.words[fr.words.length - 1].b + 0.7 && i < F.length - 1) return null;
  let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  const vis = tr[n];
  if (!vis.length) return null;
  const a0 = fr.words[tr[n][0]].a - 0.04, p = interpolate(t, [a0, a0 + 0.12], [0.85, 1], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 170, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${p})`, background: 'rgba(11,18,32,0.9)', borderRadius: 12, padding: '14px 28px 12px', maxWidth: 960, textAlign: 'center'}}>
      <span style={{fontFamily: MONO, fontWeight: 800, fontSize: Math.min(76, Math.floor(1250 / Math.max(8, vis.map(j => fr.words[j].w).join(' ').length))), lineHeight: 1.12, color: '#fff', textTransform: 'uppercase', textWrap: 'balance' as any, display: 'inline-block'}}>
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : '#fff', marginLeft: k ? 22 : 0, display: 'inline-block', opacity: t >= fr.words[j].a - 0.04 ? 1 : 0.35}}>{fr.words[j].w.replace(/[«»"¿?]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};
const Ruido: React.FC<{f: number; k: number}> = ({f, k}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: k}}>
  <filter id="rnT"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rnT)" />
</svg>;
const Cifra: React.FC<{t: number; a: number; b: number; txt: string; sub?: string; y?: number; color?: string}> = ({t, a, b, txt, sub, y = 1150, color = AMAR}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.2, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 220, lineHeight: 1, color, textShadow: '0 0 30px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -4}}>{txt}</div>
    {sub && <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 18, textShadow: '0 0 16px #000, 3px 3px 0 #000', textTransform: 'uppercase'}}>{sub}</div>}
  </div>;
};
const Grande: React.FC<{t: number; a: number; b: number; txt: React.ReactNode; y?: number; color?: string; size?: number}> = ({t, a, b, txt, y = 1250, color = '#fff', size = 110}) => {
  if (t < a || t > b) return null;
  return <div style={{position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color,
    textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)', opacity: interpolate(t, [a, a + 0.1, b - 0.25, b], [0, 1, 1, 0], cl),
    transform: `scale(${interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK})})`}}>{txt}</div>;
};
const LUZ = 'contrast(1.08) brightness(1.75) saturate(0.8)';
// brillo por plano (los fijos de Blender salen lineales y oscuros)
const BRILLO: Record<string, number> = {pasillo: 1.25, hombro: 1.3, tuberia: 1.2, libreta: 1.2, duena: 1.25, duena2: 1.25, techo: 2.0, 'boli.mp4': 1.4, 'golpe.mp4': 1.2, 'escena.mp4': 1.3, 'sombra.mp4': 1.15, pared: 1.5, cuaderno: 1.0, 'fachada.mp4': 1.0, 'tabla.mp4': 1.4, 'tubo.mp4': 1.4, 'pisadas.mp4': 1.4};
const luzDe = (k: string) => `contrast(1.08) brightness(${BRILLO[k] ?? 1.75}) saturate(0.85)`;
const Fija: React.FC<{src: string; a: number; b: number; t: number; z0?: number; z1?: number; ox?: number; oy?: number; filtro?: string}> = ({src, a, b, t, z0 = 1.03, z1 = 1.12, ox = 50, oy = 50, filtro = LUZ}) => {
  if (t < a || t > b + 0.05) return null;
  const z = interpolate(t, [a, b], [z0, z1], {...cl, easing: Easing.inOut(Easing.sin)});
  return <AbsoluteFill style={{transform: `scale(${z}) translate(${Math.sin(t * 1.3) * 4}px, ${Math.sin(t * 0.9 + 1) * 4}px)`, transformOrigin: `${ox}% ${oy}%`, filter: filtro}}><Img src={staticFile('traductor/' + src)} style={{width: W, height: H}} /></AbsoluteFill>;
};


// ---- recursos 2D que se mezclan con el 3D ----
const TRAMA = 'radial-gradient(rgba(0,0,0,0.35) 28%, transparent 30%) 0 0 / 14px 14px';
const Onomato: React.FC<{t: number; a: number; txt: string; x: number; y: number; rot?: number; color?: string; size?: number}> = ({t, a, txt, x, y, rot = -8, color = AMAR, size = 130}) => {
  if (t < a || t > a + 1.4) return null;
  const p = interpolate(t, [a, a + 0.15], [2.2, 1], {...cl, easing: BACK}), o = interpolate(t, [a + 1.0, a + 1.4], [1, 0], cl);
  return <div style={{position: 'absolute', left: x, top: y, transform: `rotate(${rot}deg) scale(${p})`, opacity: o, fontFamily: SANS, fontWeight: 800, fontSize: size, color,
    WebkitTextStroke: '6px #0B1220', paintOrder: 'stroke', letterSpacing: -2, textShadow: '8px 8px 0 #0B1220'}}>{txt}</div>;
};
const Manual: React.FC<{t: number; a: number; b: number; n: string; txt: string}> = ({t, a, b, n, txt}) => {
  if (t < a || t > b) return null;
  const y = interpolate(t, [a, a + 0.3], [500, 0], {...cl, easing: Easing.out(Easing.cubic)}), o = interpolate(t, [b - 0.25, b], [1, 0], cl);
  const letras = Math.floor(interpolate(t, [a + 0.3, a + 1.6], [0, txt.length], cl));
  return <div style={{position: 'absolute', left: 90, right: 90, top: 1050, transform: `translateY(${y}px) rotate(-2deg)`, opacity: o, background: CLARO, borderRadius: 10,
    padding: '36px 44px', boxShadow: '0 30px 60px rgba(0,0,0,0.6)'}}>
    <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 34, color: GRIS, letterSpacing: 4}}>MANUAL DEL TRADUCTOR NOCTURNO</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 88, color: AMAR, lineHeight: 1.1, marginTop: 8}}>{n}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 54, color: FONDO, lineHeight: 1.15, marginTop: 14, minHeight: 130}}>{txt.slice(0, letras)}</div>
  </div>;
};
// las reglas se escriben a mano en el cuaderno del traductor
const Cuaderno: React.FC<{t: number; a: number; b: number; rs: [string, number, number, number][]}> = ({t, a, b, rs}) => {
  if (t < a || t > b) return null;
  const z = interpolate(t, [a, b], [1.0, 1.07], cl), o = interpolate(t, [a, a + 0.25], [0, 1], cl);
  return <AbsoluteFill style={{opacity: o, overflow: 'hidden'}}><AbsoluteFill style={{transform: `scale(${z}) rotate(${interpolate(t, [a, b], [-0.6, 0.4], cl)}deg)`}}>
    <Img src={staticFile('traductor/cuaderno.jpg')} style={{width: W, height: H, filter: luzDe('cuaderno')}} />
    {rs.map(([txt, a0, b0, top], i) => {const n = interpolate(t, [a0, b0], [0, txt.length], cl);
      return <div key={i} style={{position: 'absolute', left: 235, right: 95, top, fontFamily: "'Segoe Script', cursive", fontSize: 56, lineHeight: '70.4px', color: i ? '#1d2b4f' : '#1d2b4f', transform: 'rotate(-0.3deg)'}}>
        {txt.split('').map((c, k) => <span key={k} style={{opacity: k < n ? 0.9 : 0, color: c === '·' ? '#b8402e' : undefined}}>{c}</span>)}</div>;})}
  </AbsoluteFill></AbsoluteFill>;
};
const Vinetas: React.FC<{t: number; a: number; b: number; ps: [string, number, string][]}> = ({t, a, b, ps}) => {
  if (t < a || t > b) return null;
  return <AbsoluteFill style={{background: FONDO, padding: 34, display: 'flex', flexDirection: 'column', gap: 26}}>
    {ps.map(([img, ap, son], k) => {const v = t >= ap; const p = interpolate(t, [ap, ap + 0.18], [1.15, 1], {...cl, easing: BACK});
      return <div key={k} style={{flex: 1, position: 'relative', overflow: 'hidden', border: `6px solid ${CLARO}`, borderRadius: 6, transform: `rotate(${[-1.2, 0.8, -0.6][k]}deg) scale(${v ? p : 1})`, opacity: v ? 1 : 0.12}}>
        {img.endsWith('.mp4') ? <Sequence from={Math.round(ap * FPS)} layout="none"><OffthreadVideo src={staticFile('traductor/' + img)} muted style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: luzDe(img)}} /></Sequence>
          : <Img src={staticFile('traductor/' + img + '.jpg')} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 45%', filter: 'grayscale(0.5) contrast(1.4) brightness(2.8)'}} />}
        <div style={{position: 'absolute', inset: 0, background: TRAMA, mixBlendMode: 'multiply', opacity: 0.35}} />
        {v && <div style={{position: 'absolute', right: 34, bottom: 26, fontFamily: SANS, fontWeight: 800, fontSize: 78, color: AMAR, WebkitTextStroke: '5px #0B1220', paintOrder: 'stroke', transform: 'rotate(-6deg)'}}>{son}</div>}
      </div>;})}
  </AbsoluteFill>;
};
const Nombre: React.FC<{t: number; a: number; b: number}> = ({t, a, b}) => {
  if (t < a || t > b) return null;
  const L = 'TU NOMBRE'.split(''), L2 = 'TU DIRECCIÓN'.split('');
  const fila = (ls: string[], a0: number, col: string, sz: number) => <div style={{display: 'flex', justifyContent: 'center'}}>{ls.map((c, k) => {const ak = a0 + k * 0.045;
    return <span key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: sz, color: col, opacity: t >= ak ? 1 : 0, transform: `translateY(${interpolate(t, [ak, ak + 0.12], [-60, 0], cl)}px)`, display: 'inline-block', whiteSpace: 'pre'}}>{c}</span>;})}</div>;
  return <AbsoluteFill style={{background: FONDO, justifyContent: 'center'}}>
    <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 44, color: GRIS, textAlign: 'center', letterSpacing: 6, marginBottom: 30}}>TRADUCCIÓN</div>
    {fila(L, a, CLARO, 150)}{fila(L2, a + 0.6, AMAR, 120)}
  </AbsoluteFill>;
};

// tu nombre y tu dirección aparecen rayados en la pared, letra a letra
const Pared: React.FC<{t: number; a: number; b: number}> = ({t, a, b}) => {
  if (t < a - 0.6 || t > b) return null;
  const lineas: [string, number, number][] = [['TU NOMBRE', a, 118], ['TU DIRECCIÓN', a + 0.75, 84]];
  const dt = 0.06;
  let tem = 0;
  const filas = lineas.map(([txt, a0, sz], i) => <div key={i} style={{display: 'flex', justifyContent: 'center', marginTop: i ? 40 : 0, transform: `rotate(${i ? 2 : -3}deg)`}}>{txt.split('').map((c, k) => {
    const ak = a0 + k * dt; const p = interpolate(t, [ak, ak + 0.09], [0, 1], cl);
    if (t >= ak && t < ak + 0.08) tem = 1;
    const j = Math.sin(k * 12.9 + i * 7) * 4;
    return <span key={k} style={{display: 'inline-block', whiteSpace: 'pre', fontFamily: SANS, fontWeight: 300, fontSize: sz, letterSpacing: 2, color: 'rgba(22,12,6,0.85)',
      WebkitTextStroke: '1px rgba(20,10,4,0.6)', textShadow: '2px 3px 0 rgba(255,226,180,0.6), -3px 1px 0 rgba(28,16,8,0.45), 4px -2px 0 rgba(28,16,8,0.3)',
      transform: `translateY(${j}px) rotate(${j * 0.8}deg) skewX(-8deg)`, clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`}}>{c}</span>;})}</div>);
  const z = interpolate(t, [a - 0.6, b], [1.0, 1.12], cl);
  const sx = tem ? Math.sin(t * 90) * 5 : 0, sy = tem ? Math.cos(t * 70) * 4 : 0;
  return <AbsoluteFill style={{overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${z}) translate(${sx}px, ${sy}px)`}}>
      <Img src={staticFile('traductor/pared.jpg')} style={{width: W, height: H, filter: luzDe('pared')}} />
      <AbsoluteFill style={{justifyContent: 'center', top: 60}}>{filas}</AbsoluteFill>\n      <svg width={W} height={H} style={{position: 'absolute'}}>{[[150, 760, 420, 742, a + 0.3], [640, 1090, 930, 1120, a + 1.2], [200, 1180, 330, 1160, a + 1.4]].map(([x1, y1, x2, y2, ak], k) => {const p = interpolate(t, [ak, ak + 0.15], [0, 1], cl); return <line key={k} x1={x1} y1={y1} x2={x1 + (x2 - x1) * p} y2={y1 + (y2 - y1) * p} stroke="rgba(28,16,8,0.65)" strokeWidth={3} strokeLinecap="round" />;})}</svg>
    </AbsoluteFill>
  </AbsoluteFill>;
};

const Clip: React.FC<{t: number; src: string; a: number; b: number}> = ({t, src, a, b}) => {
  if (t < a || t > b) return null;
  return <Sequence from={Math.round(a * FPS)} layout="none"><AbsoluteFill style={{filter: luzDe(src)}}><OffthreadVideo src={staticFile('traductor/' + src)} muted style={{width: W, height: H}} /></AbsoluteFill></Sequence>;
};

// ---- config de cada parte: plano por frase [img, z0, z1, ox, oy, sepia], textos grandes y final ----
type Txt = {i: number; w: string; hasta?: number; cifra?: string; sub?: string; big?: React.ReactNode; color?: string; y?: number; size?: number};
type Cfg = {D: any; hook: [string, string, string]; planos: any[]; txt: Txt[]; golpes: [number, string][]; dilema?: [string, string]; pregunta?: React.ReactNode; portada: [string, string, string, string]; libreta?: [number, number]; corte?: number; extra?: (t: number, F: any, S: (k: number) => number) => React.ReactNode};
const P = (img: string, z0 = 1.0, z1 = 1.15, ox = 50, oy = 50, sep = 0) => [img, z0, z1, ox, oy, sep];
const DIL_P = ['SUBES POR LA TRAMPILLA', 'TE QUEDAS QUIETO, EN SILENCIO'] as [string, string];
export const CFG: Record<string, Cfg> = {
  '1': {D: J1, hook: ['PARTE 1 · EL TRADUCTOR DE CASAS', 'UNA CASA DICE', 'TU NOMBRE'],
    planos: [P('pasillo', 1.0, 1.2, 50, 45), P('tuberia', 1.0, 1.15), P('hombro', 1.0, 1.15), P('pasillo', 1.1, 1.25, 50, 40), P('hombro', 1.1, 1.25, 60, 40), P('tuberia', 1.1, 1.3),
      P('libreta', 1.0, 1.15), P('libreta', 1.15, 1.4), P('duena', 1.0, 1.15, 55, 55), P('duena2', 1.0, 1.12, 55, 50), P('duena2', 1.12, 1.25, 55, 50), P('duena2', 1.25, 1.3, 55, 50)],
    txt: [],
    extra: (t, F, S) => <>
      <Onomato t={t} a={kw(F, 1, 'crujidos')} txt="CRRRK" x={90} y={1150} />
      <Onomato t={t} a={kw(F, 1, 'tuberias')} txt="TONK" x={560} y={1320} rot={7} color={CIAN} />
      <Onomato t={t} a={kw(F, 1, 'pasos')} txt="TAP TAP" x={170} y={1500} rot={-4} color={CLARO} />
      <Cuaderno t={t} a={S(2)} b={S(4)} rs={[['Regla 1 · Nunca contestes a una casa con su mismo ruido.', S(2) + 0.2, S(3) - 0.3, 430], ['Regla 2 · Tres noches repitiendo lo mismo: ya no es un mensaje. Es una cita.', S(3) + 0.2, S(4) - 0.3, 1113]]} />
      <Vinetas t={t} a={S(5)} b={S(6)} ps={[['tabla.mp4', kw(F, 5, 'crujido') - 0.2, 'CRRRK'], ['tubo.mp4', kw(F, 5, 'golpes') - 0.2, 'TONK TONK'], ['pisadas.mp4', kw(F, 5, 'pasos') - 0.15, 'TAP·TAP·TAP']]} />
      <Clip t={t} src="fachada.mp4" a={0} b={S(1)} />
      <Pared t={t} a={kw(F, 7, 'nombre') - 0.1} b={S(8)} />
      <Clip t={t} src="boli.mp4" a={kw(F, 6, 'cae') - 0.15} b={S(7)} />
      <Clip t={t} src="sombra.mp4" a={S(8)} b={99} />
    </>,
    golpes: [[5, 'golpes'], [9, 'golpea']], dilema: ['LE CONTESTAS A LA CASA', 'LE MIENTES A LA DUEÑA Y TE VAS'],
    portada: ['fachada', 'LA CASA DICE', 'TU NOMBRE', 'PARTE 1'], libreta: [6, 8], corte: 10},
};
export const durTrad = (id: string) => {const C = CFG[id], F = C.D.frases; return Math.ceil((C.corte != null ? F[C.corte].words[F[C.corte].words.length - 1].b + 0.9 : C.D.total) * FPST);};

export const Traductor: React.FC<{id: string; audio?: string}> = ({id, audio = ''}) => {
  const C = CFG[id], D = C.D, F = D.frases, f = useCurrentFrame(), t = f / FPS;
  const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= T(k) - 0.05) i = k;
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const golpe = C.golpes.reduce((a, [k, w]) => a + Math.max(0, 1 - Math.abs(t - kw(F, k, w)) / 0.35), 0);
  const fin = C.dilema ? F.length - 2 : F.length - 1;   // desde aquí: dilema o pregunta final
  const pl = C.planos;
  const emer = 0.85 + 0.15 * Math.sin(t * 7) * (hash(Math.floor(t * 6)) > 0.8 ? 1 : 0.3);   // la luz de emergencia tiembla
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${(hash(f, 1) - 0.5) * 22 * golpe}px, ${(hash(f, 2) - 0.5) * 14 * golpe}px)`, filter: `brightness(${emer})`}}>
      {pl.map(([img, z0, z1, ox, oy, sep], k) => <Fija key={k} src={img + '.jpg'} a={S(k)} b={k === pl.length - 1 ? D.total + 0.1 : S(k + 1)} t={t} z0={z0} z1={z1} ox={ox} oy={oy}
        filtro={luzDe(img) + (sep ? ' sepia(0.7) blur(2px)' : '')} />)}
      {C.libreta && t >= S(C.libreta[0]) && t < S(C.libreta[1]) && (() => {const t0 = S(C.libreta[0]), z = interpolate(t, [t0, S(C.libreta[1])], [1.0, 1.4], cl);
        const lin = [['— — ~ ~ ~', 0.2], ['• •   ///', 0.8], ['• • •  ⌒', 1.4]];
        return <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: '50% 50%'}}>
          <div style={{position: 'absolute', left: 560, top: 620, width: 420, transform: 'rotate(-30deg)', fontFamily: 'Segoe Script, Comic Sans MS, cursive', color: '#1a1410', fontSize: 46, lineHeight: 1.5, opacity: 0.85}}>
            {lin.map(([l, d], k) => <div key={k} style={{opacity: interpolate(t, [t0 + (d as number), t0 + (d as number) + 0.3], [0, 1], cl)}}>{l}</div>)}
            {i >= C.libreta[0] + 1 && <div style={{color: '#8b1a12', fontSize: 54, marginTop: 10}}>= tu nombre<br />= tu calle</div>}
          </div></AbsoluteFill>;})()}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.65) 100%)'}} />
      <Ruido f={f} k={0.16} />
    </AbsoluteFill>
    {t < 2.7 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.4, 2.7], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 40, color: '#111', marginBottom: 18}}>{C.hook[0]}</div>
      {C.hook.slice(1).map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 108, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    {C.extra && C.extra(t, F, S)}
    {C.txt.map((x, k) => {const a = kw(F, x.i, x.w) - (x.big ? 0.05 : 0), b = x.hasta === x.i ? kw(F, x.i, 'setenta') - 0.1 : S(x.hasta ?? x.i + 1);
      return x.cifra ? <Cifra key={k} t={t} a={a} b={b} txt={x.cifra} sub={x.sub} /> : <Grande key={k} t={t} a={a} b={b} txt={x.big} size={x.size ?? 115} y={x.y ?? 1250} />;})}
    {i >= fin && <>
      <AbsoluteFill style={{background: 'linear-gradient(rgba(11,18,32,0.75), rgba(11,18,32,0.15) 55%, rgba(11,18,32,0))'}} />
      {C.dilema ? <div style={{position: 'absolute', left: 60, right: 60, top: 360}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 96, color: '#fff', textAlign: 'center', marginBottom: 50, textShadow: '0 0 30px #000'}}>¿QUÉ HACES?</div>
        {C.dilema.map((o, k) => {const ak = (F[fin].words.find(w => nz(w.w) === (k ? 'b' : 'a'))?.a ?? S(fin)) - 0.1; const p = interpolate(t, [ak, ak + 0.3], [0, 1], {...cl, easing: BACK});
          return <div key={k} style={{display: 'flex', alignItems: 'center', gap: 30, background: 'rgba(11,18,32,0.94)', border: `3px solid ${k ? GRIS : AMAR}`, borderRadius: 18, padding: '34px 36px', marginBottom: 40, transform: `scale(${p})`}}>
            <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 130, color: k ? CLARO : AMAR, lineHeight: 1}}>{k ? 'B' : 'A'}</div>
            <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 56, color: CLARO, lineHeight: 1.15, textWrap: 'balance' as any}}>{o}</div></div>;})}
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', textAlign: 'center', marginTop: 30, textShadow: '0 0 12px #000'}}>COMENTA A o B ▼</div>
      </div> : <div style={{position: 'absolute', left: 50, right: 50, top: 600, textAlign: 'center', transform: `scale(${interpolate(t, [S(fin), S(fin) + 0.3], [0.6, 1], {...cl, easing: BACK})})`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 112, lineHeight: 1.05, color: '#fff', textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>{C.pregunta}</div>
        <div style={{display: 'inline-block', marginTop: 60, background: AMAR, padding: '18px 36px 12px', fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#111'}}>RESPONDE EN COMENTARIOS ▼</div>
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', marginTop: 26, textShadow: '0 0 12px #000'}}></div>
      </div>}
    </>}
    {i < fin && <Subtitulo t={t} D={D} />}
    {audio && <Audio src={staticFile(audio)} />}
  </AbsoluteFill>;
};

export const TraductorPortada: React.FC<{id: string}> = ({id}) => {const [img, l1, l2, eti] = CFG[id].portada; return <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.15) brightness(1.05) saturate(0.95)'}}><Img src={staticFile('traductor/' + img + '.jpg')} style={{width: W, height: H, transform: 'scale(1.2)'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center'}}>
    {[l1, l2].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 132, lineHeight: 1.02, color: k ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1480, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 70, color: '#fff', textShadow: '0 0 30px #000'}}>{eti}</div>
</AbsoluteFill>;};
