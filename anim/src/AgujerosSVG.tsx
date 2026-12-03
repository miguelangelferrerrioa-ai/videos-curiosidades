// Vídeo 18 "Los agujeros negros dormidos" — estilo «ilustración cinematográfica» 2.5D (prueba de Pompeya aprobada como base):
// capas vectoriales con paralaje y desenfoque por profundidad, luz atmosférica distinta en cada escena, subtítulos GRANDES en el
// centro con cambio de color INSTANTÁNEO en cifras y palabras clave (tiempos reales de Whisper sobre la voz de Dan).
import React from 'react';
import {AbsoluteFill, interpolate, Easing, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import D from './agujeros.json';
import {Portada} from './lib/cine';

const FPS = 30, W = 1080, H = 1920, FONT = 'Montserrat, sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const IO = Easing.bezier(0.45, 0, 0.55, 1), SNAP = Easing.bezier(0.16, 1, 0.3, 1);
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const F = D.frases;
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const ini = (i: number) => (i === 0 ? 0 : F[i].a - 0.15), fin = (i: number) => (i < F.length - 1 ? F[i + 1].a - 0.15 : D.total);
const AMAR = '#FFD23F';

// ---------- subtítulos centrados: grupos de 1–3 palabras; la clave/cifra cambia de color en el fotograma en que se dice ----------
type Pal = {w: string; a: number; b: number; key: boolean};
const GRUPOS: {a: number; b: number; ws: Pal[]}[] = (() => {
  const out: {a: number; b: number; ws: Pal[]}[] = [];
  F.forEach((f, i) => {
    const keys = (f.clave || '').split('|').map(nz).filter(Boolean);
    let g: Pal[] = [], len = 0;
    const cierra = () => {if (g.length) out.push({a: g[0].a, b: g[g.length - 1].b, ws: g}); g = []; len = 0;};
    f.words.forEach(p => {
      const key = /\d/.test(p.w) || keys.some(k => nz(p.w) === k || (k.length > 4 && nz(p.w).startsWith(k)));
      if (g.length >= 3 || (g.length && len + p.w.length > 16)) cierra();
      g.push({w: p.w, a: p.a, b: p.b, key}); len += p.w.length;
      if (/[.,;:?!…]$/.test(p.w) && !(g.length === 1 && p.w.length <= 3)) cierra();
    });
    cierra();
  });
  return out;
})();
const Subs: React.FC<{t: number; color: string}> = ({t, color}) => {
  let i = -1; GRUPOS.forEach((g, k) => {if (t >= g.a - 0.05 || k === 0) i = Math.max(i, k);});
  if (i < 0) return null;
  const g = GRUPOS[i], next = GRUPOS[i + 1]?.a ?? g.b + 1.2;
  if (t > Math.min(next, g.b + 1.2)) return null;
  const p = i === 0 ? 1 : interpolate(t, [g.a - 0.05, g.a + 0.12], [0, 1], {...cl, easing: SNAP});
  return <div style={{position: 'absolute', top: 800, left: 50, right: 50, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 112,
    lineHeight: 1.06, letterSpacing: -2, transform: `scale(${0.84 + 0.16 * p})`, opacity: Math.min(1, p * 2)}}>
    {g.ws.map((w, k) => {const on = w.key && t >= w.a, txt = w.w.replace(/…$/, '…');
      const sc = on ? 1 + 0.12 * interpolate(t, [w.a, w.a + 0.07, w.a + 0.3], [0, 1, 0], cl) : 1;
      return <span key={k} style={{display: 'inline-block', margin: '0 .12em', color: on ? color : '#FFFFFF', transform: `scale(${sc})`,
        textShadow: `0 6px 0 rgba(0,0,0,.55), 0 0 50px rgba(0,0,0,.7)${on ? `, 0 0 40px ${color}aa` : ''}`}}>{w.key ? txt.toUpperCase() : txt}</span>;})}
  </div>;
};

// ---------- piezas 2.5D ----------
const Capa: React.FC<{k: number; d: number; blur?: number; dir?: number; children: React.ReactNode}> = ({k, d, blur = 0, dir = 1, children}) =>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', filter: blur ? `blur(${blur}px)` : undefined,
    transform: `translateX(${-dir * d * 90 * k}px) scale(${1.04 + d * 0.1 * k})`, transformOrigin: '50% 60%'}}>{children}</svg>;
const Cielo: React.FC<{c: string[]}> = ({c}) => {const id = 'c' + c.join('').replace(/#/g, '');
  return <><defs><linearGradient id={id} x1="0" y1="0" x2="0.25" y2="1">{c.map((x, i) => <stop key={i} offset={i / (c.length - 1)} stopColor={x} />)}</linearGradient></defs>
    <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={`url(#${id})`} /></>;};
const Halo: React.FC<{x: number; y: number; r: number; c: string; o?: number}> = ({x, y, r, c, o = 0.7}) => {
  const id = 'h' + c.replace('#', '');
  return <><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={1} /><stop offset=".35" stopColor={c} stopOpacity={.4} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></>;
};
const Estrellas: React.FC<{n: number; seed: number; t: number; c?: string; r?: number}> = ({n, seed, t, c = '#FFFFFF', r = 2.2}) => <g>
  {Array.from({length: n}, (_, i) => <circle key={i} cx={rnd(i + seed) * (W + 200) - 100} cy={rnd(i + seed + 500) * (H + 200) - 100} r={(0.5 + rnd(i + seed + 900)) * r}
    fill={i % 7 ? c : '#9FDFFF'} opacity={0.45 + 0.5 * Math.abs(Math.sin(t * 1.3 + i))} />)}
</g>;
const Nube: React.FC<{x: number; y: number; rx: number; ry: number; c: string; o?: number; rot?: number}> = ({x, y, rx, ry, c, o = 0.35, rot = 0}) => {
  const id = 'n' + c.replace('#', '');
  return <><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={0.9} /><stop offset=".6" stopColor={c} stopOpacity={.25} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <ellipse cx={x} cy={y} rx={rx} ry={ry} fill={`url(#${id})`} opacity={o} transform={`rotate(${rot} ${x} ${y})`} /></>;
};
// agujero negro: sombra + anillo de fotones + disco de acreción inclinado (an = 0..1 cuánto brilla)
const Agujero: React.FC<{x: number; y: number; r: number; t: number; an?: number; disco?: number; c?: string}> = ({x, y, r, t, an = 1, disco = 1, c = '#FFB35A'}) => <g>
  <Halo x={x} y={y} r={r * 3.2} c={c} o={0.35 * an * disco} />
  {disco > 0 && <ellipse cx={x} cy={y} rx={r * 2.6} ry={r * 0.55} fill="none" stroke={c} strokeWidth={r * 0.32} opacity={0.75 * an * disco} transform={`rotate(-12 ${x} ${y})`} />}
  <circle cx={x} cy={y} r={r * 1.16} fill="none" stroke="#FFE7B8" strokeWidth={r * 0.1} opacity={0.9 * an} />
  <circle cx={x} cy={y} r={r * 1.3} fill="none" stroke={c} strokeWidth={r * 0.18} opacity={0.35 * an} />
  <circle cx={x} cy={y} r={r} fill="#000" />
  {disco > 0 && <path d={`M${x - r * 2.6} ${y + r * 0.25} A${r * 2.6} ${r * 0.55} 0 0 0 ${x + r * 2.6} ${y - r * 0.25}`} fill="none" stroke="#FFE2A8" strokeWidth={r * 0.13}
    opacity={(0.75 + 0.15 * Math.sin(t * 3)) * an * disco} transform={`rotate(-12 ${x} ${y})`} strokeLinecap="round" />}
</g>;
// «lente»: estrellas desplazadas en anillo alrededor de un hueco invisible
const Lente: React.FC<{x: number; y: number; r: number; t: number; o: number}> = ({x, y, r, t, o}) => <g opacity={o}>
  {Array.from({length: 36}, (_, i) => {const a = (i / 36) * Math.PI * 2 + t * 0.15, rr = r * (1.05 + 0.25 * rnd(i));
    return <ellipse key={i} cx={x + Math.cos(a) * rr} cy={y + Math.sin(a) * rr} rx={6} ry={2} fill="#DDEBFF" opacity={0.75}
      transform={`rotate(${(a * 180) / Math.PI + 90} ${x + Math.cos(a) * rr} ${y + Math.sin(a) * rr})`} />;})}
  <circle cx={x} cy={y} r={r * 0.85} fill="#02030A" opacity={0.9} />
</g>;
const Estrella: React.FC<{x: number; y: number; r: number; c?: string}> = ({x, y, r, c = '#FFD98A'}) => <g>
  <Halo x={x} y={y} r={r * 4} c={c} o={0.7} /><circle cx={x} cy={y} r={r} fill="#FFF6DC" /></g>;
const Gaia: React.FC<{x: number; y: number; s: number; t: number}> = ({x, y, s, t}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(t * 0.5) * 4})`}>
  <ellipse cx={0} cy={60} rx={260} ry={60} fill="#C9A13A" /><ellipse cx={0} cy={52} rx={260} ry={60} fill="#E9C46A" />
  {Array.from({length: 12}, (_, i) => <line key={i} x1={0} y1={52} x2={Math.cos(i / 12 * Math.PI * 2) * 255} y2={52 + Math.sin(i / 12 * Math.PI * 2) * 58} stroke="#B48A2C" strokeWidth={3} />)}
  <rect x={-70} y={-130} width={140} height={180} rx={18} fill="#D8DEE6" /><rect x={-70} y={-130} width={50} height={180} rx={18} fill="#AEB6C2" />
  <rect x={-40} y={-170} width={80} height={50} rx={10} fill="#3A4A6A" /><circle cx={0} cy={-145} r={14} fill="#9FE8FF" />
</g>;
const Galaxia: React.FC<{x: number; y: number; s: number; t: number; tilt?: number}> = ({x, y, s, t, tilt = 0.55}) => <g transform={`translate(${x} ${y}) scale(${s} ${s * tilt})`}>
  <Halo x={0} y={0} r={520} c="#7A5AC8" o={0.35} /><Halo x={0} y={0} r={230} c="#FFD9A0" o={0.95} />
  {Array.from({length: 520}, (_, i) => {const arm = i % 2, q = rnd(i) ** 0.7, a = q * 4.4 + arm * Math.PI + t * 0.05 + (rnd(i + 3) - 0.5) * 0.5, rr = 40 + q * 430;
    return <circle key={i} cx={Math.cos(a) * rr} cy={Math.sin(a) * rr} r={1 + rnd(i + 7) * 2.6} fill={q < 0.3 ? '#FFE6B8' : i % 5 ? '#BFD8FF' : '#FFB0D8'} opacity={0.5 + 0.5 * rnd(i + 9)} />;})}
</g>;
const Silueta: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`} fill="#03060E">
  <circle cx={0} cy={-170} r={34} /><path d="M-40 -130 C-60 -60 -55 0 -45 80 L-20 80 L-10 -10 L10 -10 L20 80 L45 80 C55 0 60 -60 40 -130 Z" />
  <path d="M30 -120 C60 -150 75 -190 80 -230 L92 -225 C90 -180 72 -135 45 -105 Z" />
</g>;
// constelación del Águila (forma simplificada) que se dibuja con k
const AGUILA: [number, number][] = [[540, 380], [600, 470], [660, 560], [480, 460], [380, 520], [720, 470], [820, 420], [560, 620], [580, 760]];
const AGL: [number, number][] = [[0, 1], [1, 2], [1, 3], [3, 4], [1, 5], [5, 6], [2, 7], [7, 8]];
const Aguila: React.FC<{k: number}> = ({k}) => <g>
  {AGL.map(([a, b], i) => {const q = interpolate(k, [i / AGL.length, (i + 1) / AGL.length], [0, 1], cl), [x1, y1] = AGUILA[a], [x2, y2] = AGUILA[b];
    return <line key={i} x1={x1} y1={y1} x2={x1 + (x2 - x1) * q} y2={y1 + (y2 - y1) * q} stroke="#9FDFFF" strokeWidth={3} opacity={0.7} />;})}
  {AGUILA.map(([x, y], i) => <g key={i} opacity={k > 0 ? 1 : 0}><Halo x={x} y={y} r={22} c="#BFE8FF" o={0.8} /><circle cx={x} cy={y} r={5} fill="#FFF" /></g>)}
</g>;
const Tag: React.FC<{t: number; at: number; x: number; y: number; text: string; c?: string; size?: number}> = ({t, at, x, y, text, c = '#E8F1FF', size = 42}) => {
  const p = interpolate(t, [at, at + 0.25], [0, 1], {...cl, easing: SNAP}); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, opacity: p, background: 'rgba(4,8,20,.6)',
    borderRadius: 999, padding: '10px 26px', fontFamily: FONT, fontWeight: 800, fontSize: size, color: c, boxShadow: `inset 0 0 0 2px ${c}66, 0 8px 30px rgba(0,0,0,.5)`, whiteSpace: 'nowrap'}}>{text}</div>;
};
const miles = (n: number) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');

type Esc = {a: number; b: number; luz: string; draw: (t: number, k: number) => React.ReactNode; over?: (t: number) => React.ReactNode};
const ESC: Esc[] = [
  // 1 el agujero negro ya en pantalla (fotograma 0), Vía Láctea en tres capas
  {a: ini(0), b: fin(0), luz: AMAR, draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={6}><Cielo c={['#04030C', '#120A2A', '#2A1238']} /><Nube x={540} y={700} rx={900} ry={180} c="#8A5AC8" o={0.5} rot={-30} /><Estrellas n={160} seed={1} t={t} r={1.6} /></Capa>
    <Capa k={k} d={0.4} blur={2}><Nube x={300} y={1300} rx={500} ry={200} c="#3A6AD8" o={0.35} rot={20} /><Estrellas n={70} seed={7} t={t} r={2.4} /></Capa>
    <Capa k={k} d={0.8}><Agujero x={540} y={1300} r={150} t={t} /></Capa></>},
  // 2 dormidos: el disco se apaga y solo queda la lente
  {a: ini(1), b: fin(1), luz: '#C9A8FF', draw: (t, k) => {const off = interpolate(t, [kw(1, 'tragan'), kw(1, 'brillan') + 0.4], [1, 0], {...cl, easing: IO});
    return <>
      <Capa k={k} d={0.12} blur={6} dir={-1}><Cielo c={['#05030E', '#1A0E34', '#3A1A5A']} /><Nube x={700} y={500} rx={600} ry={300} c="#B06AD8" o={0.4} rot={15} /><Estrellas n={140} seed={11} t={t} r={1.5} /></Capa>
      <Capa k={k} d={0.45} blur={1} dir={-1}><Estrellas n={60} seed={17} t={t} r={2.6} /></Capa>
      <Capa k={k} d={0.8} dir={-1}><Agujero x={540} y={1300} r={150} t={t} an={off} disco={off} /><Lente x={540} y={1300} r={170} t={t} o={1 - off} /></Capa></>;}},
  // 3 ¿cómo lo encuentras? aparece la estrella vecina
  {a: ini(2), b: fin(2), luz: AMAR, draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={6}><Cielo c={['#020812', '#0A1E3A', '#123A5E']} /><Estrellas n={150} seed={21} t={t} r={1.5} /></Capa>
    <Capa k={k} d={0.5} blur={2}><Nube x={800} y={1500} rx={500} ry={220} c="#2A8AD8" o={0.3} /><Estrellas n={50} seed={27} t={t} r={2.6} /></Capa>
    <Capa k={k} d={0.9}><Lente x={430} y={1320} r={120} t={t} o={0.8} />
      <g opacity={interpolate(t, [kw(2, 'estrella') - 0.2, kw(2, 'estrella') + 0.3], [0, 1], cl)}><Estrella x={interpolate(t, [kw(2, 'estrella') - 0.2, fin(2)], [1100, 720], {...cl, easing: SNAP})} y={1260} r={40} /></g></Capa></>},
  // 4 la estrella baila alrededor de la nada
  {a: ini(3), b: fin(3), luz: '#7FF6FF', draw: (t, k) => {const a = (t - ini(3)) * 1.9;
    return <>
      <Capa k={k} d={0.12} blur={6} dir={-1}><Cielo c={['#010A10', '#06222E', '#0A3A44']} /><Estrellas n={150} seed={31} t={t} r={1.5} /></Capa>
      <Capa k={k} d={0.8} dir={-1}>
        <ellipse cx={540} cy={1300} rx={300} ry={110} fill="none" stroke="#7FF6FF" strokeWidth={3} strokeDasharray="10 14" opacity={0.5} />
        {Array.from({length: 22}, (_, j) => {const b = a - j * 0.06; return <circle key={j} cx={540 + Math.cos(b) * 300} cy={1300 + Math.sin(b) * 110} r={30 * (1 - j / 22)} fill="#FFE2A0" opacity={0.25 * (1 - j / 22)} />;})}
        <Lente x={540 - Math.cos(a) * 40} y={1300 - Math.sin(a) * 15} r={70} t={t} o={0.7} />
        <Estrella x={540 + Math.cos(a) * 300} y={1300 + Math.sin(a) * 110} r={36} /></Capa></>;},
    over: t => <Tag t={t} at={kw(3, '10')} x={540} y={1620} text="≈ 10 × ☉" c="#7FF6FF" size={60} />},
  // 5 Gaia y el más cercano: 1.560 años luz
  {a: ini(4), b: fin(4), luz: AMAR, draw: (t, k) => {const l = interpolate(t, [kw(4, 'cercano'), kw(4, '1.560') + 0.6], [0, 1], {...cl, easing: IO});
    return <>
      <Capa k={k} d={0.12} blur={6}><Cielo c={['#0A0618', '#3A1A4A', '#C2582E']} /><Halo x={540} y={1650} r={800} c="#FF9A4A" o={0.45} /><Estrellas n={90} seed={41} t={t} r={1.4} /></Capa>
      <Capa k={k} d={0.5} blur={1}><Gaia x={interpolate(t, [ini(4), fin(4)], [380, 560], cl)} y={520} s={0.75} t={t} />
        <path d={`M${interpolate(t, [ini(4), fin(4)], [380, 560], cl)} 600 L200 1500 L900 1500 Z`} fill="#9FE8FF" opacity={0.08} /></Capa>
      <Capa k={k} d={0.9}><circle cx={180} cy={1350} r={34} fill="#3F8CFF" /><Halo x={180} y={1350} r={80} c="#3F8CFF" o={0.5} />
        <line x1={220} y1={1350} x2={220 + 650 * l} y2={1350} stroke="#FFD23F" strokeWidth={5} strokeDasharray="16 12" />
        <Agujero x={900} y={1350} r={55} t={t} an={0.35} disco={0} /><Lente x={900} y={1350} r={70} t={t} o={0.6} /></Capa></>;},
    over: t => <><Tag t={t} at={kw(4, 'gaia')} x={540} y={270} text="SATÉLITE GAIA (ESA)" /><Tag t={t} at={kw(4, '1.560')} x={540} y={1500} text="GAIA BH1 · 1.560 años luz" c={AMAR} /></>},
  // 6 2024: el gigante de 33 soles en el Águila
  {a: ini(5), b: fin(5), luz: '#FF8A3D', draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={6} dir={-1}><Cielo c={['#0A0204', '#2A0608', '#5A1408']} /><Estrellas n={120} seed={51} t={t} r={1.5} /><Aguila k={interpolate(t, [kw(5, 'aguila') - 0.8, fin(5)], [0, 1], cl)} /></Capa>
    <Capa k={k} d={0.8} dir={-1}>
      {Array.from({length: 33}, (_, i) => {const at = kw(5, '33') + i * 0.05, q = interpolate(t, [at, at + 1.4], [0, 1], {...cl, easing: Easing.in(Easing.quad)}), a = i * 0.7 + q * 4;
        return q > 0 && q < 1 ? <circle key={i} cx={540 + Math.cos(a) * 520 * (1 - q)} cy={1330 + Math.sin(a) * 260 * (1 - q)} r={10 * (1 - q) + 2} fill="#FFE2A0" /> : null;})}
      <Agujero x={540} y={1330} r={interpolate(t, [kw(5, 'gigante') - 0.2, kw(5, 'gigante') + 0.4], [110, 210], {...cl, easing: SNAP})} t={t} c="#FF6A2A" /></Capa></>,
    over: t => <><Tag t={t} at={kw(5, '2024')} x={540} y={270} text="GAIA BH3 · 2024" /><Tag t={t} at={kw(5, '33')} x={540} y={1650} text="33 × ☉" c="#FF8A3D" size={64} /></>},
  // 7 el gran catálogo: mapa holográfico que se llena
  {a: ini(6), b: fin(6), luz: '#7FD8FF', draw: (t, k) => {const n = Math.floor(interpolate(t, [kw(6, '20') - 0.3, kw(6, 'nuevos') + 0.4], [0, 20], cl));
    return <>
      <Capa k={k} d={0.12} blur={5}><Cielo c={['#01040C', '#04122A', '#0A2450']} />{Array.from({length: 16}, (_, i) => <line key={i} x1={-100} x2={W + 100} y1={200 + i * 110} y2={200 + i * 110} stroke="#2A6AD8" strokeWidth={1.5} opacity={0.3} />)}
        {Array.from({length: 12}, (_, i) => <line key={i} y1={-100} y2={H + 100} x1={i * 100} x2={i * 100} stroke="#2A6AD8" strokeWidth={1.5} opacity={0.3} />)}</Capa>
      <Capa k={k} d={0.6}><Galaxia x={540} y={1300} s={0.95} t={t} tilt={0.5} />
        {Array.from({length: 20}, (_, i) => {const a = rnd(i + 3) * 6.28, rr = 80 + rnd(i + 8) * 360, x = 540 + Math.cos(a) * rr, y = 1300 + Math.sin(a) * rr * 0.5;
          return i < n ? <g key={i}><circle cx={x} cy={y} r={16} fill="none" stroke="#7FD8FF" strokeWidth={3} /><circle cx={x} cy={y} r={5} fill="#000" stroke="#FFD23F" strokeWidth={2} /></g> : null;})}</Capa></>;},
    over: t => <><Tag t={t} at={kw(6, 'catalogo')} x={540} y={270} text="GAIA DR4 · DIC 2026" c="#7FD8FF" /><Tag t={t} at={kw(6, '20')} x={540} y={1650} text={`+${Math.floor(interpolate(t, [kw(6, '20') - 0.3, kw(6, 'nuevos') + 0.4], [0, 20], cl))} DORMIDOS`} c={AMAR} size={54} /></>},
  // 8 cien millones en la galaxia
  {a: ini(7), b: fin(7), luz: AMAR, draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={6} dir={-1}><Cielo c={['#030208', '#100A20', '#20123A']} /><Estrellas n={200} seed={61} t={t} r={1.3} /></Capa>
    <Capa k={k} d={0.7} dir={-1}><Galaxia x={540} y={1320} s={interpolate(t, [ini(7), fin(7)], [1.25, 0.85], {...cl, easing: IO})} t={t} tilt={0.62} /></Capa></>,
    over: t => <div style={{position: 'absolute', top: 1560, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 104, color: AMAR,
      opacity: interpolate(t, [kw(7, '100') - 0.1, kw(7, '100') + 0.1], [0, 1], cl), textShadow: `0 0 40px ${AMAR}88, 0 8px 30px rgba(0,0,0,.7)`}}>
      {miles(interpolate(t, [kw(7, '100') - 0.1, kw(7, 'millones') + 0.8], [0, 1e8], {...cl, easing: Easing.in(Easing.cubic)}))}</div>},
  // 9 casi todos dormidos: puntos que se apagan
  {a: ini(8), b: fin(8), luz: '#C9D8FF', draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={5}><Cielo c={['#000000', '#05060E', '#0A0C18']} /></Capa>
    <Capa k={k} d={0.6}>{Array.from({length: 90}, (_, i) => {const off = interpolate(t, [ini(8) + rnd(i) * 3.4, ini(8) + rnd(i) * 3.4 + 0.3], [1, 0], cl);
      const x = 120 + rnd(i + 5) * 840, y = 1000 + rnd(i + 9) * 650; return <g key={i}><Halo x={x} y={y} r={26} c="#FFC46B" o={0.6 * off} /><circle cx={x} cy={y} r={6} fill="#02030A" /></g>;})}</Capa></>},
  // 10 cierre propio: alguien mira el cielo al alba
  {a: ini(9), b: D.total, luz: '#7FF6FF', draw: (t, k) => <>
    <Capa k={k} d={0.12} blur={5}><Cielo c={['#03081A', '#0E2A5A', '#2E7AA8', '#9FE0E8']} /><Estrellas n={120} seed={71} t={t} r={1.5} /><Lente x={760} y={520} r={60} t={t} o={0.5} /></Capa>
    <Capa k={k} d={0.4} blur={2}><path d="M-100 1560 Q300 1440 600 1520 T1180 1480 L1180 2020 L-100 2020 Z" fill="#081830" /></Capa>
    <Capa k={k} d={0.8}><path d="M-100 1650 Q350 1560 700 1640 T1180 1620 L1180 2020 L-100 2020 Z" fill="#030914" /><Silueta x={380} y={1620} s={1.1} /></Capa></>},
];

export const AgujerosSVG: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const i = Math.max(0, ESC.findIndex(e => t >= e.a && t < e.b)), e = ESC[i] ?? ESC[ESC.length - 1];
  const k = interpolate(t, [e.a, e.b], [0, 1], {...cl, easing: IO});
  const p = i === 0 ? 1 : interpolate(t, [e.a, e.a + 0.35], [0, 1], {...cl, easing: SNAP});
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${1.12 - 0.12 * p})`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined}}>{e.draw(t, k)}</AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 33%, rgba(0,0,0,.35) 48%, rgba(0,0,0,0) 62%)'}} />
    {e.over?.(t)}
    <AbsoluteFill style={{background: '#EAF4FF', opacity: i === 0 ? 0 : interpolate(t, [e.a, e.a + 0.06, e.a + 0.3], [0.3, 0.3, 0], cl), mixBlendMode: 'screen'}} />
    <Subs t={t} color={e.luz} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.6) 100%)'}} />
    <AbsoluteFill style={{opacity: interpolate(t, [D.total - 0.9, D.total], [0, 1], cl), background: '#000'}} />
  </AbsoluteFill>;
};

// portada: el agujero negro con su disco + titular
export const AgujerosPortada: React.FC = () => <Portada l1="NO HACEN" l2="RUIDO" color={AMAR} top={520}>{ESC[0].draw(2, 0.4)}</Portada>;
