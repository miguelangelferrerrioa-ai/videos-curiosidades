// PRUEBA 25 s — estilo «ilustración cinematográfica»: fondos vectoriales 2.5D (capas con paralaje y desenfoque por
// profundidad), luz atmosférica (atardecer, penumbra, brasas, linterna, alba) y subtítulos GRANDES EN EL CENTRO con cambio de
// color instantáneo en números y palabras clave. Tema: Pompeya. Voz: motor/voz_alvaro_dan.py.
import React from 'react';
import {AbsoluteFill, interpolate, Easing, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';

const FPS = 30, W = 1080, H = 1920, FONT = 'Montserrat, sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const IO = Easing.bezier(0.45, 0, 0.55, 1), SNAP = Easing.bezier(0.16, 1, 0.3, 1);
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

// ---------- subtítulos: [segundo, texto con *clave*, segundo en que la clave cambia de color] ----------
const SUBS: [number, string, number?][] = [
  [0.0, 'En el año'], [0.4, '*79*'], [1.38, 'una ciudad entera'], [2.2, 'quedó *congelada*', 2.48], [2.92, 'en el tiempo…'],
  [4.04, 'en cuestión de *horas*', 4.62], [5.34, '*POMPEYA*'], [6.22, 'unos *11.000*', 6.38], [6.86, 'habitantes'],
  [7.8, 'y un *volcán*', 8.16], [8.44, 'que creían *dormido*', 8.86], [9.66, 'el *Vesubio*', 9.76], [10.62, 'la *ceniza*', 10.74],
  [11.18, 'la enterró'], [11.52, 'bajo *6 metros*', 11.68], [12.82, 'y allí esperó…'], [13.98, 'casi *1.700 años*', 14.2],
  [15.8, 'en *1863*', 15.9], [17.48, 'alguien rellenó'], [18.14, 'de *yeso*', 18.22], [18.48, 'los huecos'], [18.92, 'de la ceniza…'],
  [20.08, 'y *aparecieron*', 20.2], [20.72, '*ellos*'], [21.52, '¿Qué harías *tú*', 21.9], [22.06, 'en tus *últimas horas?*', 22.24],
];
const Subs: React.FC<{t: number; color: string}> = ({t, color}) => {
  let i = -1; SUBS.forEach(([a], k) => {if (t >= a) i = k;});
  if (i < 0 || t > 24.2) return null;
  const [a, txt, kt = a] = SUBS[i], p = interpolate(t, [a, a + 0.16], [0, 1], {...cl, easing: SNAP}), on = t >= kt;
  return <div style={{position: 'absolute', top: 860, left: 60, right: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 118,
    lineHeight: 1.05, letterSpacing: -2, transform: `scale(${0.82 + 0.18 * p})`, opacity: Math.min(1, p * 2)}}>
    {txt.split(/(\*[^*]+\*)/).filter(Boolean).map((s, k) => {const key = s.startsWith('*'); const w = s.replace(/\*/g, '');
      // cambio INSTANTÁNEO: blanco -> color en el fotograma en que se pronuncia (sin fundido), con un golpe de escala
      const c = key && on ? color : '#FFFFFF', sc = key && on ? 1 + 0.12 * interpolate(t, [kt, kt + 0.08, kt + 0.3], [0, 1, 0], cl) : 1;
      return <span key={k} style={{display: 'inline-block', color: c, transform: `scale(${sc})`, margin: '0 .12em',
        textShadow: `0 6px 0 rgba(0,0,0,.55), 0 0 50px rgba(0,0,0,.65)${key && on ? `, 0 0 40px ${color}aa` : ''}`}}>{key ? w.toUpperCase() : w}</span>;})}
  </div>;
};

// ---------- capas 2.5D: cada una se desplaza/escala según su profundidad y se desenfoca si está lejos ----------
const Capa: React.FC<{k: number; d: number; blur?: number; dir?: number; children: React.ReactNode}> = ({k, d, blur = 0, dir = 1, children}) =>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', filter: blur ? `blur(${blur}px)` : undefined,
    transform: `translateX(${-dir * d * 90 * k}px) scale(${1.04 + d * 0.1 * k})`, transformOrigin: '50% 60%'}}>{children}</svg>;
const Cielo: React.FC<{c: string[]}> = ({c}) => <><defs><linearGradient id={'c' + c.join('').replace(/#/g, '')} x1="0" y1="0" x2="0" y2="1">
  {c.map((x, i) => <stop key={i} offset={i / (c.length - 1)} stopColor={x} />)}</linearGradient></defs>
  <rect width={W} height={H} fill={`url(#c${c.join('').replace(/#/g, '')})`} /></>;
const Halo: React.FC<{x: number; y: number; r: number; c: string; o?: number}> = ({x, y, r, c, o = 0.7}) => {
  const id = 'h' + c.replace('#', '') + Math.round(r);
  return <><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={1} /><stop offset=".35" stopColor={c} stopOpacity={.4} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></>;
};
const Vesubio: React.FC<{x: number; y: number; s: number; c: string; humo?: number; t: number; fuego?: number}> = ({x, y, s, c, humo = 0.4, t, fuego = 0}) =>
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {fuego > 0 && <Halo x={0} y={-330} r={500} c="#FF5A1A" o={fuego} />}
    <defs><radialGradient id={'hm' + (fuego ? 'f' : 'n')}><stop offset="0" stopColor={fuego ? '#4A3530' : '#D8C8D8'} stopOpacity={1} /><stop offset="0.6" stopColor={fuego ? '#4A3530' : '#D8C8D8'} stopOpacity={0.35} /><stop offset="1" stopColor={fuego ? '#4A3530' : '#D8C8D8'} stopOpacity={0} /></radialGradient></defs>
    {Array.from({length: 14}, (_, i) => {const q = ((t / 7 + i / 14) % 1); return <ellipse key={i} cx={Math.sin(i * 2.3 + t * 0.5) * 70 * q + q * 120} cy={-330 - q * (650 + fuego * 600)} rx={(80 + q * (260 + fuego * 300)) * (0.8 + 0.4 * rnd(i))} ry={70 + q * (200 + fuego * 240)} fill={`url(#hm${fuego ? 'f' : 'n'})`} opacity={humo * Math.sin(q * Math.PI) * 0.9} />;})}
    <path d="M-700 200 L-160 -300 L-90 -330 L-30 -300 L40 -340 L120 -300 L700 200 Z" fill={c} />
    {fuego > 0 && <path d="M-60 -320 L-20 -250 L20 -300 L60 -240 L90 -310" stroke="#FFB04A" strokeWidth={10} fill="none" opacity={fuego} />}
  </g>;
// ciudad romana en silueta (tejados, columnas); luces = ventanas encendidas
const Ciudad: React.FC<{y: number; c: string; luces?: number; seed?: number; s?: number}> = ({y, c, luces = 0, seed = 1, s = 1}) =>
  <g transform={`translate(0 ${y}) scale(1 ${s})`}>
    {Array.from({length: 14}, (_, i) => {const x = -60 + i * 90, h = 90 + rnd(i + seed) * 150, w = 80 + rnd(i + seed * 3) * 40;
      return <g key={i}><rect x={x} y={-h} width={w} height={h + 400} fill={c} />
        <path d={`M${x - 10} ${-h} L${x + w / 2} ${-h - 40} L${x + w + 10} ${-h} Z`} fill={c} />
        {luces > 0 && rnd(i + seed * 7) > 0.35 && <rect x={x + w * 0.35} y={-h + 40} width={18} height={26} fill="#FFC46B" opacity={luces * (0.7 + 0.3 * rnd(i))} />}</g>;})}
    {[180, 520, 880].map((x, i) => <g key={i}><rect x={x} y={-260} width={160} height={30} fill={c} />{[0, 1, 2, 3].map(j => <rect key={j} x={x + 8 + j * 42} y={-232} width={20} height={240} fill={c} />)}</g>)}
  </g>;
const Columnas: React.FC<{c: string; luz: string}> = ({c, luz}) => <g>
  {[-40, 940].map((x, i) => <g key={i}><rect x={x} y={-100} width={180} height={2200} fill={c} />
    {Array.from({length: 6}, (_, j) => <rect key={j} x={x + 14 + j * 28} y={-100} width={8} height={2200} fill={luz} opacity={0.18} />)}
    <rect x={x - 30} y={-100} width={240} height={120} fill={c} /></g>)}
  <rect x={-50} y={1780} width={1180} height={200} fill={c} />
</g>;
const Ceniza: React.FC<{t: number; n: number; c?: string; v?: number}> = ({t, n, c = '#BDB2A8', v = 60}) => <g>
  {Array.from({length: n}, (_, i) => {const y = ((rnd(i) * 2100 + t * v * (0.6 + rnd(i + 2))) % 2100) - 100;
    return <circle key={i} cx={(rnd(i + 9) * 1200 - 60 + Math.sin(t + i) * 30)} cy={y} r={2 + rnd(i + 4) * 5} fill={c} opacity={0.35 + rnd(i + 5) * 0.5} />;})}
</g>;
// figura de yeso (persona acurrucada, sin detalles) iluminada por la linterna
const Yeso: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <ellipse cx={0} cy={80} rx={340} ry={36} fill="#000" opacity={0.5} />
  <g fill="#E9E0D0">
    <circle cx={-250} cy={-10} r={58} />
    <ellipse cx={-60} cy={10} rx={170} ry={70} transform="rotate(-6 -60 10)" />
    <path d="M90 -10 C170 -40 250 -20 260 30 C265 60 230 70 200 60 C160 50 120 40 90 40 Z" />
    <path d="M200 60 C170 70 120 80 80 75 C70 70 72 55 85 50 C120 52 160 48 200 40 Z" />
    <path d="M-170 -30 C-210 -80 -270 -90 -300 -60 C-310 -45 -295 -35 -280 -40 C-250 -55 -215 -50 -190 -15 Z" />
  </g>
  <path d="M-300 -40 C-250 -80 -180 -60 -150 -50 C-60 -70 60 -60 120 -40 C190 -55 250 -30 262 20" fill="none" stroke="#FFF8EA" strokeWidth={7} opacity={0.7} />
  <path d="M-120 40 C-60 70 20 70 80 50" fill="none" stroke="#B9AC96" strokeWidth={8} opacity={0.6} />
</g>;

type Escena = {a: number; b: number; draw: (t: number, k: number) => React.ReactNode};
const ESC: Escena[] = [
  // 1 atardecer dorado en una calle de Pompeya (fotograma 0 lleno)
  {a: 0, b: 5.25, draw: (t, k) => <>
    <Capa k={k} d={0.15} blur={5}><Cielo c={['#2B1E4A', '#B2456A', '#FF9A4A', '#FFD08A']} /><Halo x={720} y={1080} r={520} c="#FFD38A" o={0.8} /></Capa>
    <Capa k={k} d={0.3} blur={4}><Vesubio x={700} y={1150} s={1.1} c="#6A3A55" t={t} humo={0.35} /></Capa>
    <Capa k={k} d={0.55} blur={2}><Ciudad y={1420} c="#3A2034" luces={0.4} /></Capa>
    <Capa k={k} d={1}><Columnas c="#1C1018" luz="#FFB46A" /></Capa></>},
  // 2 penumbra violeta: la ciudad viva y el volcán «dormido»
  {a: 5.25, b: 10.5, draw: (t, k) => <>
    <Capa k={k} d={0.15} blur={5} dir={-1}><Cielo c={['#0E0B22', '#2A1E4F', '#5A3A6E']} />{Array.from({length: 70}, (_, i) => <circle key={i} cx={rnd(i) * W} cy={rnd(i + 3) * 900} r={1 + rnd(i + 5) * 2} fill="#FFF" opacity={0.6} />)}</Capa>
    <Capa k={k} d={0.35} blur={3} dir={-1}><Vesubio x={540} y={1250} s={1.5 + 0.2 * k} c="#241A38" t={t} humo={0.25} /></Capa>
    <Capa k={k} d={0.7} blur={1} dir={-1}><Ciudad y={1600} c="#120E1E" luces={1} seed={5} /><Halo x={540} y={1600} r={700} c="#FFB25A" o={0.25} /></Capa></>},
  // 3 brasas y ceniza: la erupción entierra la ciudad
  {a: 10.5, b: 15.7, draw: (t, k) => <>
    <Capa k={k} d={0.15} blur={6}><Cielo c={['#0A0606', '#3A1410', '#7A2A14']} /></Capa>
    <Capa k={k} d={0.3} blur={4}><Vesubio x={540} y={1150} s={1.3} c="#1A0E0C" t={t} humo={0.9} fuego={0.9} /></Capa>
    <Capa k={k} d={0.6} blur={1}><Ciudad y={1600} c="#140C0A" seed={9} />{(() => {const y0 = 1600 - 420 * interpolate(t, [11.5, 13.5], [0, 1], {...cl, easing: IO});
        return <path d={`M0 ${y0 + 20} ${Array.from({length: 13}, (_, j) => `Q${j * 90 + 45} ${y0 - 30 + rnd(j) * 40} ${(j + 1) * 90} ${y0 + 10 + rnd(j + 3) * 30}`).join(' ')} L${W} ${H} L0 ${H} Z`} fill="#5A4E48" />;})()}
      <Halo x={540} y={1500} r={800} c="#FF6A2A" o={0.18} /></Capa>
    <Capa k={k} d={1}><Ceniza t={t} n={140} /></Capa></>},
  // 4 1863: excavación de noche, linterna y la figura de yeso
  {a: 15.7, b: 21.4, draw: (t, k) => <>
    <Capa k={k} d={0.15} blur={6} dir={-1}><Cielo c={['#05070C', '#0E1622', '#1A2230']} /></Capa>
    <Capa k={k} d={0.4} blur={3} dir={-1}><rect x={0} y={900} width={W} height={1020} fill="#2A2620" />{Array.from({length: 9}, (_, i) => <rect key={i} x={0} y={980 + i * 90} width={W} height={4} fill="#3A342C" />)}</Capa>
    <Capa k={k} d={0.8} dir={-1}><Halo x={700} y={1300} r={760 * interpolate(t, [15.8, 16.6], [0.3, 1], cl)} c="#FFC878" o={0.9} />
      <g opacity={interpolate(t, [20.1, 20.6], [0, 1], cl)}><Yeso x={540} y={1420} s={1.25} /></g>
      <g transform="translate(840 1080)"><rect x={-24} y={0} width={48} height={70} rx={8} fill="#3A2A1A" /><Halo x={0} y={30} r={70} c="#FFE0A0" o={1} /></g></Capa>
    <Capa k={k} d={1.1} dir={-1}><Ceniza t={t} n={40} c="#FFE6B8" v={12} /></Capa></>},
  // 5 alba azul-neón sobre las ruinas: la pregunta final
  {a: 21.4, b: 25.2, draw: (t, k) => <>
    <Capa k={k} d={0.15} blur={5}><Cielo c={['#0A1A3A', '#1E4E7A', '#7ACFE0']} /><Halo x={540} y={1250} r={600} c="#9FF0FF" o={0.45} /></Capa>
    <Capa k={k} d={0.3} blur={3}><Vesubio x={540} y={1260} s={1.2} c="#163052" t={t} humo={0.2} /></Capa>
    <Capa k={k} d={0.8}><Ciudad y={1640} c="#0B1A2E" seed={13} s={0.8} /><Columnas c="#071222" luz="#7ACFE0" /></Capa></>},
];

export const PruebaPompeya: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const i = Math.max(0, ESC.findIndex(e => t >= e.a && t < e.b)), e = ESC[i];
  const k = interpolate(t, [e.a, e.b], [0, 1], {...cl, easing: IO});
  // transición: barrido de luz + zoom de entrada de 0,35 s en cada escena (salvo la primera)
  const p = i === 0 ? 1 : interpolate(t, [e.a, e.a + 0.35], [0, 1], {...cl, easing: SNAP});
  const color = ['#FFD23F', '#FFD23F', '#FF8A3D', '#FFD23F', '#7FF6FF'][i];
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${1.12 - 0.12 * p})`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined}}>{e.draw(t, k)}</AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 35%, rgba(0,0,0,.35) 50%, rgba(0,0,0,0) 65%)'}} />
    <AbsoluteFill style={{background: '#FFF4E0', opacity: i === 0 ? 0 : interpolate(t, [e.a, e.a + 0.06, e.a + 0.3], [0.35, 0.35, 0], cl), mixBlendMode: 'screen'}} />
    <Subs t={t} color={color} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.6) 100%)'}} />
    <AbsoluteFill style={{opacity: interpolate(t, [24.4, 25.2], [0, 1], cl), background: '#000'}} />
  </AbsoluteFill>;
};
