// Estilo PIZARRA (whiteboard): trazos de rotulador que se dibujan solos (pathLength + dashoffset), relleno de color que entra
// después como coloreado a mano, texto escrito de izquierda a derecha, rotulador que sigue al trazo.
import React from 'react';
import {interpolate, Easing} from 'remotion';
import '@fontsource/caveat/700.css';

export const TINTA = '#1F1B2E';
export const ROT = {amarillo: '#FFC83D', rosa: '#FF5F8F', verde: '#35C48A', azul: '#3F8CFF', naranja: '#FF8A3D', marron: '#B07A52'};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EO = Easing.bezier(0.45, 0, 0.25, 1);

// fondo: pizarra blanca con brillo, borde de aluminio y bandeja con rotuladores
export const Pizarra: React.FC<{t: number}> = ({t}) => <g>
  <rect width={1080} height={1920} fill="#E9E6DF" />
  <rect x={30} y={40} width={1020} height={1840} rx={24} fill="#C9CCD3" />
  <rect x={48} y={58} width={984} height={1804} rx={14} fill="#FBFAF7" />
  <path d="M48 58 L600 58 L48 900Z" fill="#fff" opacity={0.6} />
  {Array.from({length: 6}, (_, i) => <path key={i} d={`M${120 + i * 160} ${300 + (i % 3) * 400} q60 -10 120 4`} stroke="#000" strokeWidth={3} opacity={0.03} fill="none" />)}
  <rect x={48} y={1820} width={984} height={42} fill="#B8BCC5" />
  {[ROT.azul, ROT.rosa, TINTA].map((c, i) => <g key={i} transform={`translate(${700 + i * 90} 1818)`}><rect x={0} y={-16} width={80} height={22} rx={10} fill={c} /><rect x={60} y={-16} width={20} height={22} rx={6} fill="#F4F1FF" /></g>)}
</g>;

// un trazo que se dibuja entre 'at' y 'at+dur' (ms)
export const Trazo: React.FC<{t: number; d: string; at: number; dur?: number; w?: number; c?: string; fill?: string; fillAt?: number; cap?: 'round' | 'butt'}> =
  ({t, d, at, dur = 600, w = 9, c = TINTA, fill, fillAt}) => {
  const k = interpolate(t, [at, at + dur], [0, 1], {...cl, easing: EO});
  const f = fill ? interpolate(t, [fillAt ?? at + dur, (fillAt ?? at + dur) + 350], [0, 1], cl) : 0;
  if (k <= 0) return null;
  return <g>
    {fill && f > 0 && <path d={d} fill={fill} opacity={0.85 * f} />}
    <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - k} />
  </g>;
};

// varios trazos en cadena: cada uno empieza cuando acaba el anterior
export const Dibujo: React.FC<{t: number; at: number; trazos: {d: string; dur?: number; w?: number; c?: string; fill?: string}[]; x?: number; y?: number; s?: number}> =
  ({t, at, trazos, x = 0, y = 0, s = 1}) => {
  let acc = at;
  return <g transform={`translate(${x} ${y}) scale(${s})`}>{trazos.map((tr, i) => {const a = acc; acc += (tr.dur ?? 500) * 0.85;
    return <Trazo key={i} t={t} at={a} {...tr} fillAt={at + trazos.reduce((s2, z) => s2 + (z.dur ?? 500) * 0.85, 0)} />;})}</g>;
};

// texto "escrito a mano": se revela de izquierda a derecha y lleva un subrayado que se dibuja
export const Escrito: React.FC<{t: number; text: string; x: number; y: number; at: number; size?: number; c?: string; dur?: number; sub?: string; ancla?: 'middle' | 'start'}> =
  ({t, text, x, y, at, size = 110, c = TINTA, dur, sub, ancla = 'middle'}) => {
  const D = dur ?? 120 + text.length * 55, k = interpolate(t, [at, at + D], [0, 1], cl), wApprox = text.length * size * 0.42;
  const x0 = ancla === 'middle' ? x - wApprox / 2 : x;
  if (k <= 0) return null;
  const id = `clip${Math.round(x)}_${Math.round(y)}_${Math.round(at)}`;
  return <g>
    <clipPath id={id}><rect x={x0 - 20} y={y - size} width={(wApprox + 40) * k} height={size * 1.4} /></clipPath>
    <text x={x} y={y} textAnchor={ancla} clipPath={`url(#${id})`} fontFamily='Caveat, "Inter Display", Inter' fontWeight={700} fontSize={size} fill={c}
      transform={`rotate(-2 ${x} ${y})`}>{text}</text>
    {sub && <Trazo t={t} d={`M${x0} ${y + size * 0.22} Q${x0 + wApprox / 2} ${y + size * 0.32} ${x0 + wApprox} ${y + size * 0.18}`} at={at + D} dur={350} w={10} c={sub} />}
  </g>;
};

// tachón rojo en X
export const Tachon: React.FC<{t: number; x: number; y: number; r: number; at: number}> = ({t, x, y, r, at}) => <g>
  <Trazo t={t} d={`M${x - r} ${y - r} L${x + r} ${y + r}`} at={at} dur={250} w={22} c={ROT.rosa} />
  <Trazo t={t} d={`M${x + r} ${y - r} L${x - r} ${y + r}`} at={at + 220} dur={250} w={22} c={ROT.rosa} />
</g>;

// flecha dibujada
export const Flecha: React.FC<{t: number; x1: number; y1: number; x2: number; y2: number; at: number; c?: string}> = ({t, x1, y1, x2, y2, at, c = TINTA}) => {
  const a = Math.atan2(y2 - y1, x2 - x1), h = 40;
  return <g><Trazo t={t} d={`M${x1} ${y1} Q${(x1 + x2) / 2} ${(y1 + y2) / 2 - 40} ${x2} ${y2}`} at={at} dur={400} w={10} c={c} />
    <Trazo t={t} d={`M${x2 - h * Math.cos(a - 0.5)} ${y2 - h * Math.sin(a - 0.5)} L${x2} ${y2} L${x2 - h * Math.cos(a + 0.5)} ${y2 - h * Math.sin(a + 0.5)}`} at={at + 380} dur={200} w={10} c={c} /></g>;
};

// ---------- iconos (en coordenadas locales ~ -100..100) ----------
export const ABEJA = [
  {d: 'M-90 0 C-90 -55 90 -55 90 0 C90 55 -90 55 -90 0Z', dur: 600, fill: ROT.amarillo},
  {d: 'M-40 -44 Q-30 0 -40 44 M0 -48 Q10 0 0 48 M40 -44 Q50 0 40 44', dur: 500, w: 14},
  {d: 'M-90 0 C-130 -40 -150 30 -100 30', dur: 300},
  {d: 'M-20 -45 C-80 -150 40 -170 10 -48', dur: 400, fill: '#DDEFFF'},
  {d: 'M20 -45 C40 -140 140 -130 50 -40', dur: 400, fill: '#DDEFFF'},
  {d: 'M90 0 L120 0', dur: 200, w: 10},
  {d: 'M-110 -10 m-6 0 a6 6 0 1 0 12 0 a6 6 0 1 0 -12 0', dur: 150, w: 10},
];
export const CABEZA = [ // cabeza de científico despeinado
  {d: 'M-80 0 C-80 -110 80 -110 80 0 C80 90 -80 90 -80 0Z', dur: 600, fill: '#FFE1C8'},
  {d: 'M-80 -30 q-40 -30 -10 -60 q-10 -50 40 -40 q20 -40 60 -10 q50 -20 50 30 q40 20 10 60', dur: 700, w: 10},
  {d: 'M-35 -5 a12 12 0 1 0 1 0 M35 -5 a12 12 0 1 0 1 0', dur: 300},
  {d: 'M-45 40 Q0 70 45 40 M-50 30 q50 -20 100 0', dur: 400, w: 10},
];
export const TRIGO = [{d: 'M0 120 L0 -100', dur: 300}, ...[-80, -40, 0, 40].map(y => ({d: `M0 ${y} q-40 -20 -40 -60 q30 10 40 50 M0 ${y} q40 -20 40 -60 q-30 10 -40 50`, dur: 250, fill: ROT.amarillo}))];
export const MAIZ = [{d: 'M-35 -100 C-60 0 -40 90 0 110 C40 90 60 0 35 -100 C20 -130 -20 -130 -35 -100Z', dur: 500, fill: ROT.amarillo},
  {d: 'M-60 110 Q-90 0 -50 -60 M60 110 Q90 0 50 -60', dur: 400, fill: ROT.verde}];
export const ARROZ = [{d: 'M0 120 Q-10 0 40 -100', dur: 300}, ...[0, 1, 2, 3, 4].map(i => ({d: `M${8 + i * 8} ${40 - i * 35} m-10 0 a12 20 30 1 0 22 0 a12 20 30 1 0 -22 0`, dur: 120, fill: '#F4F1E8'}))];
export const VIENTO = [0, 1, 2].map(i => ({d: `M-200 ${-60 + i * 60} q80 -30 160 0 q60 20 60 -30 q0 -40 -40 -30`, dur: 400, c: ROT.azul, w: 8}));
export const ALMENDRA = [{d: 'M0 -90 C60 -60 70 50 0 90 C-70 50 -60 -60 0 -90Z', dur: 500, fill: ROT.marron}, {d: 'M-10 -50 Q0 0 -10 50', dur: 200, w: 6}];
export const MANZANA = [{d: 'M0 -50 C-120 -110 -130 80 0 90 C130 80 120 -110 0 -50Z', dur: 600, fill: ROT.rosa}, {d: 'M0 -50 L10 -100', dur: 150}, {d: 'M10 -85 q40 -30 60 0 q-30 20 -60 0', dur: 200, fill: ROT.verde}];
export const FRESA = [{d: 'M0 90 C-100 0 -80 -70 0 -60 C80 -70 100 0 0 90Z', dur: 500, fill: ROT.rosa}, {d: 'M-40 -62 L-20 -90 L0 -65 L20 -90 L40 -62', dur: 300, fill: ROT.verde}];
export const CEREZA = [{d: 'M-40 40 a40 40 0 1 0 1 0 M50 50 a40 40 0 1 0 1 0', dur: 500, fill: '#E53950'}, {d: 'M-40 0 Q0 -100 40 -110 Q40 -40 50 10', dur: 300}];
export const TAZA = [{d: 'M-80 -40 L80 -40 L60 80 L-60 80Z', dur: 500, fill: '#F4F1E8'}, {d: 'M80 -20 q50 0 40 40 q-10 30 -50 20', dur: 300}, {d: 'M-60 -40 Q0 -20 60 -40', dur: 200, w: 14, c: ROT.marron},
  {d: 'M-20 -70 q-15 -25 0 -50 M20 -70 q-15 -25 0 -50', dur: 300, c: '#9A93A8', w: 6}];
export const VACA = [{d: 'M-130 -40 L80 -40 Q110 -40 110 0 L110 50 L-130 50 Q-150 50 -150 10 Q-150 -40 -130 -40Z', dur: 700, fill: '#F4F1E8'},
  {d: 'M80 -40 C80 -110 190 -110 190 -40 C190 10 80 10 80 -40Z', dur: 400, fill: '#F4F1E8'}, {d: 'M-120 50 L-120 120 M-60 50 L-60 120 M20 50 L20 120 M80 50 L80 120', dur: 400},
  {d: 'M-80 -30 q30 -10 40 20 q-30 30 -40 -20 M10 0 q40 0 40 30 q-40 10 -40 -30', dur: 300, fill: TINTA}, {d: 'M150 -50 a8 8 0 1 0 1 0', dur: 100, w: 10}];
export const LECHE = [{d: 'M-50 -60 L-30 -110 L30 -110 L50 -60 L50 110 L-50 110Z', dur: 500, fill: '#F4F1E8'}, {d: 'M-50 -10 L50 -10', dur: 200, c: ROT.azul}];
export const ALFALFA = [{d: 'M0 120 L0 -60', dur: 300}, ...[-40, 0, 40].map((y, i) => ({d: `M0 ${y} q${i % 2 ? 60 : -60} -20 ${i % 2 ? 60 : -60} -50 q${i % 2 ? -50 : 50} 0 ${i % 2 ? -60 : 60} 50`, dur: 250, fill: ROT.verde})),
  {d: 'M0 -60 a20 20 0 1 0 1 0', dur: 200, fill: '#B98CFF'}];
export const ALGODON = [{d: 'M-60 0 a45 45 0 1 1 40 -50 a45 45 0 1 1 80 0 a45 45 0 1 1 40 50 a45 45 0 1 1 -40 50 a45 45 0 1 1 -80 0 a45 45 0 1 1 -40 -50Z', dur: 700, fill: '#FFFFFF'},
  {d: 'M-40 60 L0 140 L40 60', dur: 300, fill: ROT.marron}];
export const CAMISETA = [{d: 'M-60 -100 L-130 -60 L-100 0 L-70 -20 L-70 120 L70 120 L70 -20 L100 0 L130 -60 L60 -100 Q0 -60 -60 -100Z', dur: 800, fill: ROT.azul}];
export const ARBOL = [{d: 'M-25 200 L-20 0 L20 0 L25 200Z', dur: 400, fill: ROT.marron},
  {d: 'M0 20 C-200 30 -200 -150 -80 -170 C-60 -280 120 -270 120 -170 C230 -150 200 30 0 20Z', dur: 800, fill: '#BDEBC9'},
  ...[[-90, -80], [20, -180], [90, -60], [-20, -40]].map(([x, y]) => ({d: `M${x} ${y} a18 18 0 1 0 1 0`, dur: 120, fill: '#FFFFFF'}))];
export const ESCALERA = [{d: 'M-40 200 L10 -60 M40 200 L90 -60', dur: 400}, {d: 'M-30 150 L50 150 M-18 90 L62 90 M-6 30 L74 30 M6 -30 L86 -30', dur: 400}];
export const PERSONA = [{d: 'M0 -60 a30 30 0 1 0 1 0', dur: 300, fill: '#FFE1C8'}, {d: 'M0 -30 L0 60 M0 60 L-30 130 M0 60 L30 130', dur: 400}, {d: 'M0 0 L-40 40 M0 0 L60 -40', dur: 300},
  {d: 'M60 -40 L100 -80', dur: 200, c: ROT.marron, w: 12}, {d: 'M100 -80 l10 -14', dur: 100, c: ROT.amarillo, w: 18}];
export const ETIQUETA = [{d: 'M-120 -60 L80 -60 L140 0 L80 60 L-120 60Z', dur: 600, fill: ROT.verde}, {d: 'M90 0 a10 10 0 1 0 1 0', dur: 100}];
export const FLOR = (c: string) => [{d: 'M0 200 Q-10 100 0 0', dur: 300, c: ROT.verde}, ...[0, 72, 144, 216, 288].map(a => ({d: `M0 0 C${40 * Math.cos((a - 25) * Math.PI / 180) * 2} ${40 * Math.sin((a - 25) * Math.PI / 180) * 2} ${40 * Math.cos((a + 25) * Math.PI / 180) * 2} ${40 * Math.sin((a + 25) * Math.PI / 180) * 2} 0 0`, dur: 150, fill: c})),
  {d: 'M0 0 m-18 0 a18 18 0 1 0 36 0 a18 18 0 1 0 -36 0', dur: 150, fill: ROT.amarillo}];
export const TARTA = (k: number) => {const a = -Math.PI / 2 + k * 2 * Math.PI; return [{d: 'M0 0 m-180 0 a180 180 0 1 0 360 0 a180 180 0 1 0 -360 0', dur: 700},
  {d: `M0 0 L0 -180 A180 180 0 ${k > 0.5 ? 1 : 0} 1 ${180 * Math.cos(a)} ${180 * Math.sin(a)} Z`, dur: 600, fill: ROT.amarillo}];};
