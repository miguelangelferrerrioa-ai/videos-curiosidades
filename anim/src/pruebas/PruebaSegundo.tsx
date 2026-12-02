// PRUEBA E — Cuerpo humano en PANTALLA DIVIDIDA: «Lo que hace tu cuerpo en 1 segundo».
// Técnica única: split screen que se reorganiza cada 1,8 s (2 columnas, 2 filas, cuadrícula de 4, 3 franjas, pantalla completa);
// los paneles entran deslizándose cada uno desde su lado con desfase (sin zooms ni whips de cámara). Cronómetro fijo arriba.
// Acento rojo fuego sobre carbón. Subtítulos en modo «corte» (palabras que suben cortadas por una máscara).
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {useMs} from '../lib/motion';
import D from './segundo.json';
import {Subs, tw, rnd, FONT, SNAP, cl} from './motor';

const FUEGO = '#FF3B1F', AMBAR = '#FFB23D', CARBON = '#140C0C', PANEL = '#24120F';
const miles = (n: number) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');

type C = (w: number, h: number, t: number, ms: number) => React.ReactNode;
const lat = (ms: number) => 1 + Math.max(0, Math.sin(ms / 833 * Math.PI * 2)) ** 8 * 0.22;

// --- iconos (centrados en 0,0; tamaño ~400) ---
const Corazon = ({ms}: {ms: number}) => <g transform={`scale(${lat(ms)})`}><circle r={230} fill={FUEGO} opacity={0.18} />
  <path d="M0 150 C -260 -10 -170 -230 0 -110 C 170 -230 260 -10 0 150Z" fill="url(#e_rojo)" /><ellipse cx={-80} cy={-90} rx={50} ry={30} fill="#fff" opacity={0.3} /></g>;
const Gota = () => <g><path d="M0 -180 C 90 -40 140 40 140 90 C 140 170 70 210 0 210 C -70 210 -140 170 -140 90 C -140 40 -90 -40 0 -180Z" fill="url(#e_rojo)" /><ellipse cx={-50} cy={60} rx={26} ry={50} fill="#fff" opacity={0.3} /></g>;
const Globulo = ({r = 120, o = 1}: {r?: number; o?: number}) => <g opacity={o}><circle r={r} fill="url(#e_rojo)" /><circle r={r * 0.5} fill="#B81E12" opacity={0.6} /><circle cx={-r * 0.35} cy={-r * 0.35} r={r * 0.2} fill="#fff" opacity={0.25} /></g>;
const Celula = ({ms, viva = 1}: {ms: number; viva?: number}) => <g transform={`scale(${1 + Math.sin(ms / 500) * 0.03})`}><circle r={160} fill={viva ? '#FF8A6A' : '#5A4440'} opacity={0.85} /><circle cx={20} cy={-10} r={60} fill={viva ? '#B8321E' : '#3A2A28'} /></g>;
const Rayo = () => <path d="M30 -200 L-90 20 L0 20 L-40 200 L110 -40 L20 -40Z" fill={AMBAR} />;
const Reloj = ({ms}: {ms: number}) => {const a = ((ms % 1000) / 1000) * 360; return <g><circle r={200} fill="#2E1814" /><circle r={200} fill="none" />
  <path d={`M0 0 L0 -180 A180 180 0 ${a > 180 ? 1 : 0} 1 ${Math.sin(a * Math.PI / 180) * 180} ${-Math.cos(a * Math.PI / 180) * 180}Z`} fill={FUEGO} opacity={0.85} /><circle r={22} fill="#fff" /></g>;};
const Vaso = ({k}: {k: number}) => <g><path d="M-130 -200 L130 -200 L110 200 L-110 200Z" fill="#3A2420" /><clipPath id="e_vaso"><path d="M-130 -200 L130 -200 L110 200 L-110 200Z" /></clipPath>
  <g clipPath="url(#e_vaso)"><rect x={-140} y={200 - 400 * k} width={280} height={400} fill="url(#e_rojo)" /></g>
  {[0, 1, 2, 3].map(i => <rect key={i} x={70} y={120 - i * 90} width={50} height={8} rx={4} fill="#fff" opacity={0.4} />)}</g>;
const Neurona = ({ms}: {ms: number}) => {const p = (ms % 700) / 700; return <g><circle cx={-170} r={60} fill="#FF8A6A" />
  {[-1, 0, 1].map(k => <rect key={k} x={-260} y={k * 50 - 6} width={90} height={12} rx={6} fill="#FF8A6A" transform={`rotate(${k * 30} -170 0)`} />)}
  <rect x={-110} y={-10} width={330} height={20} rx={10} fill="#FF8A6A" /><circle cx={-110 + p * 330} r={26} fill={AMBAR} /><circle cx={-110 + p * 330} r={50} fill={AMBAR} opacity={0.3} /></g>;};
const Velocimetro = ({k}: {k: number}) => {const a = -210 + k * 240; return <g><path d="M-190 80 A200 200 0 1 1 190 80" fill="none" stroke="#3A2420" strokeWidth={36} strokeLinecap="round" />
  <path d="M-190 80 A200 200 0 1 1 190 80" fill="none" stroke={FUEGO} strokeWidth={36} strokeLinecap="round" pathLength={1} strokeDasharray={`${k} 1`} />
  <rect x={-8} y={-170} width={16} height={170} rx={8} fill="#fff" transform={`rotate(${a + 90})`} /><circle r={26} fill="#fff" /></g>;};
const Ojo = ({ms, parp = 1}: {ms: number; parp?: number}) => {const x = [-60, 50, -20, 70][Math.floor(ms / 333) % 4]; return <g><ellipse rx={220} ry={130 * parp} fill="#F6EDE8" />
  {parp > 0.2 && <><circle cx={x} r={80 * Math.min(1, parp * 1.4)} fill="#8A3A20" /><circle cx={x} r={38 * Math.min(1, parp * 1.4)} fill="#140808" /><circle cx={x - 20} cy={-20} r={12} fill="#fff" /></>}</g>;};
const Num = ({v, suf = '', c = FUEGO, size = 150, y = 0}: {v: string; suf?: string; c?: string; size?: number; y?: number}) =>
  <text y={y} textAnchor="middle" dominantBaseline="middle" fontFamily={FONT} fontWeight={900} fontSize={size} fill={c}>{v}<tspan fontSize={size * 0.45}>{suf}</tspan></text>;

// ajusta un icono al panel
const enPanel = (w: number, h: number, nodo: React.ReactNode, esc = 1) => <g transform={`translate(${w / 2} ${h / 2}) scale(${Math.min(w, h) / 560 * esc})`}>{nodo}</g>;
const ic = (f: (t: number, ms: number) => React.ReactNode, esc = 1): C => (w, h, t, ms) => enPanel(w, h, f(t, ms), esc);

// --- disposiciones: rectángulos [x, y, w, h] dentro del área 1080×1100 (y desde 170) ---
const G = 14, Y0 = 170, AH = 1080;
const LAY: Record<string, [number, number, number, number][]> = {
  full: [[G, Y0, 1080 - 2 * G, AH]],
  v2: [[G, Y0, 540 - 1.5 * G, AH], [540 + G / 2, Y0, 540 - 1.5 * G, AH]],
  h2: [[G, Y0, 1080 - 2 * G, AH / 2 - G / 2], [G, Y0 + AH / 2 + G / 2, 1080 - 2 * G, AH / 2 - G / 2]],
  q4: [[G, Y0, 540 - 1.5 * G, AH / 2 - G / 2], [540 + G / 2, Y0, 540 - 1.5 * G, AH / 2 - G / 2], [G, Y0 + AH / 2 + G / 2, 540 - 1.5 * G, AH / 2 - G / 2], [540 + G / 2, Y0 + AH / 2 + G / 2, 540 - 1.5 * G, AH / 2 - G / 2]],
  s3: [0, 1, 2].map(i => [G, Y0 + i * (AH / 3 + G / 3), 1080 - 2 * G, AH / 3 - G * 0.66] as [number, number, number, number]),
};
const DIRS = ['L', 'R', 'T', 'B'];

// --- guion visual: 22 tiempos ---
const B: {lay: string; p: C[]}[] = [
  {lay: 'v2', p: [ic((t, ms) => <Reloj ms={ms} />), ic((t, ms) => <Corazon ms={ms} />)]},
  {lay: 'q4', p: [ic((t, ms) => <Corazon ms={ms} />), ic(() => <Gota />), ic((t, ms) => <Celula ms={ms} />), ic(() => <Rayo />)]},
  {lay: 'h2', p: [ic((t, ms) => <Corazon ms={ms} />, 1.1), (w, h, t, ms) => <g><path d={`M0 ${h / 2} ${Array.from({length: 60}, (_, i) => {const x = i * w / 59, f = ((((i / 59) * 4 - ms / 400) % 1) + 1) % 1, y = Math.abs(f - 0.5) < 0.03 ? -160 : Math.abs(f - 0.53) < 0.03 ? 90 : 0; return `L${x} ${h / 2 + y}`;}).join(' ')}`} fill="none" stroke={FUEGO} strokeWidth={10} strokeLinejoin="round" /></g>]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{enPanel(w, h, <Corazon ms={ms} />, 1.4)}<g transform={`translate(${w / 2} ${h - 150})`}><Num v="×1" c="#fff" size={170} /></g></g>]},
  {lay: 'v2', p: [ic((t, ms) => <Corazon ms={ms} />), ic(t => <Vaso k={tw(t, 100, 1400)} />)]},
  {lay: 'full', p: [(w, h, t) => <g>{enPanel(w, h, <Vaso k={tw(t, 0, 900)} />, 1.1)}<g transform={`translate(${w / 2} ${h - 140})`}><Num v={String(Math.round(80 * tw(t, 0, 900)))} suf=" ml" c="#fff" /></g></g>]},
  {lay: 'h2', p: [(w, h, t, ms) => <g transform={`translate(${w / 2} ${h / 2})`}><rect x={-380} y={-90} width={760} height={180} rx={90} fill="#F1E2D2" /><rect x={-330} y={-50} width={660} height={100} rx={50} fill="#B8321E" />
      {Array.from({length: 12}, (_, i) => <circle key={i} cx={-300 + ((i * 55 + ms / 5) % 600)} cy={Math.sin(i) * 20} r={14} fill={FUEGO} />)}</g>,
    (w, h, t, ms) => <g>{Array.from({length: 26}, (_, i) => <g key={i} transform={`translate(${rnd(i) * w} ${rnd(i + 3) * h}) scale(${tw(t, i * 40, 250) * 0.4})`}><Globulo /></g>)}</g>]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{Array.from({length: 40}, (_, i) => <g key={i} transform={`translate(${rnd(i) * w} ${((rnd(i + 2) * h + ms * 0.4 * (0.6 + rnd(i))) % (h + 100)) - 50}) rotate(${ms / 10 + i * 20}) scale(${0.35 + rnd(i) * 0.3})`}><Globulo /></g>)}
    <rect x={w / 2 - 430} y={h / 2 - 120} width={860} height={240} rx={40} fill={CARBON} opacity={0.85} /><g transform={`translate(${w / 2} ${h / 2})`}><Num v={miles(2000000 * tw(t, 0, 1200))} c="#fff" size={140} /></g></g>]},
  {lay: 's3', p: [0, 1, 2].map(k => (w: number, h: number, t: number, ms: number) => <g>{Array.from({length: 9}, (_, i) => <g key={i} transform={`translate(${60 + i * 120 + ((ms / (6 - k * 2)) % 120)} ${h / 2}) scale(0.42)`}><Globulo /></g>)}</g>)},
  {lay: 'v2', p: [ic((t, ms) => <Celula ms={ms} />), ic((t, ms) => <g transform={`scale(${1 - tw(t, 400, 900) * 0.6})`} opacity={1 - tw(t, 900, 500)}><Celula ms={ms} viva={0} /></g>)]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{Array.from({length: 70}, (_, i) => {const k = tw(t, i * 18, 300); return <g key={i} transform={`translate(${60 + (i % 10) * 98} ${80 + Math.floor(i / 10) * 140}) scale(${0.25 * (1 - k * 0.7)})`} opacity={1 - k * 0.8}><Celula ms={ms} viva={k < 0.5 ? 1 : 0} /></g>;})}
    <rect x={w / 2 - 430} y={h / 2 - 120} width={860} height={240} rx={40} fill={CARBON} opacity={0.88} /><g transform={`translate(${w / 2} ${h / 2})`}><Num v={'−' + miles(3800000 * tw(t, 200, 1200))} c="#fff" size={140} /></g></g>]},
  {lay: 'q4', p: [0, 1, 2, 3].map(k => ic((t, ms) => <g transform={`scale(${1 - tw(t, k * 300, 600) * 0.7})`} opacity={1 - tw(t, k * 300 + 300, 400)}><Celula ms={ms} viva={0} /></g>))},
  {lay: 'h2', p: [ic((t, ms) => <Neurona ms={ms} />, 1.2), ic(t => <Velocimetro k={tw(t, 200, 1200)} />)]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{Array.from({length: 30}, (_, i) => <rect key={i} x={((rnd(i) * w * 2 - ms * 3) % (w * 2) + w * 2) % (w * 2) - w / 2} y={rnd(i + 1) * h} width={260} height={10} rx={5} fill={i % 3 ? FUEGO : AMBAR} opacity={0.5} />)}
    <g transform={`translate(${w / 2} ${h / 2})`}><Num v={String(Math.round(432 * tw(t, 0, 1000)))} suf=" km/h" c="#fff" size={190} /></g></g>]},
  {lay: 'v2', p: [ic((t, ms) => <Neurona ms={ms} />, 1.3), (w, h, t) => <g><g transform={`translate(${w / 2} ${h / 2 - 120})`}><Num v="432" c={FUEGO} size={130} /></g><g transform={`translate(${w / 2} ${h / 2 + 120})`}><Num v="120" c="#8A6A60" size={130} /></g>
    <text x={w / 2} y={h / 2 + 230} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={40} fill="#8A6A60">coche en autopista</text></g>]},
  {lay: 'full', p: [ic((t, ms) => <Ojo ms={ms} />, 1.5)]},
  {lay: 'v2', p: [ic((t, ms) => <Ojo ms={ms} parp={t > 900 && t < 1100 ? 0.05 : 1} />), ic((t, ms) => <Num v={((t / 1000) * 1.67 + 0.01).toFixed(1)} suf=" s" c={FUEGO} size={160} />)]},
  {lay: 'q4', p: [ic((t, ms) => <><Corazon ms={ms} /><Num v="1" c="#fff" size={140} /></>), ic(() => <><Gota /><Num v="80" c="#fff" size={110} y={60} /></>), ic(() => <><Globulo r={200} /><Num v="2 M" c="#fff" size={110} /></>), ic((t, ms) => <><Celula ms={ms} viva={0} /><Num v="−4 M" c="#fff" size={100} /></>)]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{Array.from({length: 7}, (_, i) => <rect key={i} x={70 + i * 132} y={180} width={110} height={110} rx={20} fill={i < 7 * tw(t, 0, 900) ? FUEGO : '#3A2420'} />)}
    <g transform={`translate(${w / 2} ${h / 2 + 120})`}><Num v={miles(200000 * tw(t, 100, 1200))} suf=" M" c="#fff" size={140} /></g><text x={w / 2} y={h / 2 + 260} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={48} fill={AMBAR}>AL DÍA</text></g>]},
  {lay: 'v2', p: [ic((t, ms) => <g>{[0, 1, 2, 3].map(i => <g key={i} transform={`translate(${(i % 2) * 220 - 110} ${Math.floor(i / 2) * 220 - 110}) scale(${0.45 * tw(t, i * 150, 300)})`}><Celula ms={ms} /></g>)}</g>),
    (w, h, t) => <g transform={`translate(${w / 2} ${h / 2})`}><Num v={miles(330 * tw(t, 0, 900))} c="#fff" size={120} /><Num v=".000 M" c={AMBAR} size={70} y={110} /></g>]},
  {lay: 'full', p: [(w, h, t, ms) => <g>{enPanel(w, h, <Reloj ms={ms} />, 1.4)}<g transform={`translate(${w / 2} ${h - 130})`}><Num v={`×${Math.round(36 * tw(t, 0, 1000))}`} c="#fff" size={150} /></g></g>]},
  {lay: 'v2', p: [ic((t, ms) => <Reloj ms={ms} />), ic((t, ms) => <Corazon ms={ms} />)]},
];

const Panel: React.FC<{r: [number, number, number, number]; i: number; t: number; ms: number; c: C; n: number}> = ({r, i, t, ms, c, n}) => {
  const [x, y, w, h] = r, d = DIRS[(i + n) % 4], k = n === 0 ? 1 : tw(t, i * 90, 420, SNAP);
  const dx = d === 'L' ? -1200 : d === 'R' ? 1200 : 0, dy = d === 'T' ? -1300 : d === 'B' ? 1300 : 0;
  return <g transform={`translate(${x + dx * (1 - k)} ${y + dy * (1 - k)})`}>
    <svg x={0} y={0} width={w} height={h} overflow="hidden">
      <rect width={w} height={h} rx={28} fill="url(#e_panel)" />
      {c(w, h, t, ms)}
    </svg>
  </g>;
};

export const PruebaSegundo: React.FC = () => {
  const ms = useMs(), P = D.planos;
  let n = 0; while (n < P.length - 2 && ms >= P[n + 1]) n++;
  const t = ms - P[n], b = B[n], seg = Math.floor(ms / 1000), frac = (ms % 1000) / 1000;
  return <AbsoluteFill style={{background: CARBON}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <linearGradient id="e_rojo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FF6A3D" /><stop offset="1" stopColor="#C21E12" /></linearGradient>
        <radialGradient id="e_panel" cx="0.5" cy="0.4" r="0.9"><stop offset="0" stopColor="#3A1A14" /><stop offset="1" stopColor={PANEL} /></radialGradient>
      </defs>
      {/* cronómetro fijo: segundos transcurridos + barra que se llena cada segundo */}
      <text x={540} y={118} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={84} fill="#fff">0:{String(seg).padStart(2, '0')}</text>
      <rect x={340} y={140} width={400} height={10} rx={5} fill="#3A2420" /><rect x={340} y={140} width={400 * frac} height={10} rx={5} fill={FUEGO} />
      {LAY[b.lay].map((r, i) => <Panel key={n + '-' + i} r={r} i={i} t={t} ms={ms} c={b.p[i] ?? b.p[0]} n={n} />)}
      <circle cx={540} cy={1700} r={0} />
    </svg>
    <Subs ms={ms} subs={D.subs as any} acento={FUEGO} modo="corte" top={1330} size={92} />
  </AbsoluteFill>;
};
