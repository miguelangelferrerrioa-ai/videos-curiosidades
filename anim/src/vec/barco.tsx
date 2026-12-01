// Ilustraciones SVG del vídeo 10 (Mary Celeste): océano con olas, bergantín con velas, niebla, barril, bodega, bote,
// diario de a bordo, mesa con comida, mapa esquemático del Atlántico.
import React from 'react';
import {PAL, Sombra} from './arte';

const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

export const DefsMar: React.FC = () => <defs>
  <linearGradient id="gOceano" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2B3E9E" /><stop offset="1" stopColor="#14163A" /></linearGradient>
  <linearGradient id="gCielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#14163A" /><stop offset="1" stopColor="#3B2470" /></linearGradient>
  <linearGradient id="gMadera" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#B07A52" /><stop offset="1" stopColor="#6E4329" /></linearGradient>
  <linearGradient id="gVela" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#F4F1FF" /><stop offset="1" stopColor="#C9C1EE" /></linearGradient>
</defs>;

// mar abierto: cielo, luna, olas en capas que se desplazan
export const Mar: React.FC<{t: number; niebla?: number; horizonte?: number}> = ({t, niebla = 0, horizonte = 1150}) => <g>
  <rect width={1080} height={1920} fill="url(#gCielo)" />
  {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 397) % 1080} cy={(i * 211) % (horizonte - 200)} r={2} fill="#fff" opacity={0.25 + 0.4 * Math.abs(Math.sin(t / 900 + i))} />)}
  <circle cx={820} cy={360} r={85} fill="#FFE6F2" opacity={0.9} filter="url(#glow)" />
  <rect x={0} y={horizonte} width={1080} height={1920 - horizonte} fill="url(#gOceano)" />
  {[0, 1, 2, 3].map(k => {const y = horizonte + 40 + k * 170, off = ((t / (14 - k * 3)) + k * 200) % 240;
    return <path key={k} d={Array.from({length: 8}, (_, i) => `${i === 0 ? 'M' : 'Q'}${-240 + i * 240 + off - 120} ${y - 30} ${-240 + i * 240 + off} ${y}`).join(' ') + ` L1320 1920 L-240 1920Z`}
      fill={k % 2 ? '#24308F' : '#2B3E9E'} opacity={0.75} />;})}
  <rect x={0} y={horizonte} width={1080} height={8} fill="#6C8BFF" opacity={0.4} />
  {niebla > 0 && [0, 1, 2].map(i => <ellipse key={i} cx={540 + Math.sin(t / 3000 + i) * 300} cy={horizonte - 40 + i * 120} rx={700} ry={120} fill="#E3DEFF" opacity={0.18 * niebla} filter="url(#blur18)" />)}
</g>;

// bergantín: casco, dos mástiles, velas que se hinchan; balanceo con las olas
export const Barco: React.FC<{t: number; x: number; y: number; s?: number; bote?: boolean; nombre?: boolean}> = ({t, x, y, s = 1, bote = true, nombre}) => {
  const bal = Math.sin(t / 900) * 3, sube = Math.sin(t / 700) * 10, inf = 1 + Math.sin(t / 600) * 0.03;
  return <g transform={`translate(${x} ${y + sube}) rotate(${bal}) scale(${s})`}>
    <ellipse cx={0} cy={60} rx={360} ry={30} fill="#0A0820" opacity={0.35} filter="url(#blur18)" />
    {[-150, 110].map((mx, i) => <g key={i}>
      <rect x={mx - 9} y={-560 + i * 40} width={18} height={560 - i * 40} fill="#6E4329" />
      {[0, 1, 2].map(k => <path key={k} d={`M${mx - 130 + k * 15} ${-520 + i * 40 + k * 150} Q${mx + (i ? 40 : 30) * inf} ${-470 + i * 40 + k * 150} ${mx + 130 - k * 15} ${-520 + i * 40 + k * 150} L${mx + 120 - k * 15} ${-400 + i * 40 + k * 150} Q${mx + 30 * inf} ${-360 + i * 40 + k * 150} ${mx - 120 + k * 15} ${-400 + i * 40 + k * 150}Z`} fill="url(#gVela)" />)}
    </g>)}
    <path d="M-150 -540 L-300 -40 M110 -500 L330 -40" stroke="#B9AEE8" strokeWidth={4} opacity={0.6} />
    <path d="M-340 -40 L360 -40 Q330 50 260 70 L-260 70 Q-330 50 -340 -40Z" fill="url(#gMadera)" />
    <rect x={-330} y={-50} width={690} height={22} rx={8} fill="#8C5A3C" />
    {[-200, -80, 40, 160].map(k => <circle key={k} cx={k} cy={10} r={11} fill="#3B2470" />)}
    {nombre && <text x={-150} y={55} fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={30} fill={PAL.blanco} opacity={0.8}>MARY CELESTE</text>}
    {/* pescantes del bote: con bote o vacíos */}
    <path d="M220 -40 L220 -120 L300 -120" fill="none" stroke="#6E4329" strokeWidth={8} />
    {bote ? <path d="M200 -110 L320 -110 Q310 -80 260 -76 Q210 -80 200 -110Z" fill="#B07A52" />
      : <path d="M200 -110 L320 -110 Q310 -80 260 -76 Q210 -80 200 -110Z" fill="none" stroke={PAL.amar} strokeWidth={4} strokeDasharray="10 8" opacity={0.5 + 0.5 * Math.sin(t / 200)} />}
  </g>;
};

export const Barril: React.FC<{x: number; y: number; s?: number; vacio?: number}> = ({x, y, s = 1, vacio = 0}) =>
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={1 - vacio * 0.55}>
    <path d="M-60 -80 Q-80 0 -60 80 L60 80 Q80 0 60 -80Z" fill="url(#gMadera)" />
    {[-55, 0, 55].map(k => <rect key={k} x={-72} y={k - 7} width={144} height={14} rx={7} fill="#3B2470" opacity={0.8} />)}
    <ellipse cx={0} cy={-80} rx={60} ry={16} fill="#8C5A3C" />
    {vacio > 0.5 && <text x={0} y={20} textAnchor="middle" fontFamily='"Inter Display", Inter' fontWeight={900} fontSize={60} fill={PAL.amar}>0</text>}
  </g>;

// bodega llena de barriles; los 'vacios' (índices) se apagan; vapor verdoso que sube
export const Bodega: React.FC<{t: number; vacios: number; vapor: number}> = ({t, vacios, vapor}) => <g>
  <rect width={1080} height={1920} fill="#24184A" />
  {Array.from({length: 9}, (_, i) => <rect key={i} x={-20 + i * 130} y={500} width={30} height={1500} fill="#3B2470" />)}
  <rect x={0} y={1560} width={1080} height={360} fill="#1A1440" />
  {Array.from({length: 15}, (_, i) => {const c = i % 5, r = Math.floor(i / 5); return <Barril key={i} x={160 + c * 190} y={1460 - r * 190} s={0.95} vacio={i % 3 === 1 && i < 14 ? vacios : 0} />;})}
  {Array.from({length: 14}, (_, i) => {const ph = ((t / 2200) + rnd(i)) % 1; return <ellipse key={i} cx={150 + rnd(i + 3) * 780 + Math.sin(t / 600 + i) * 30} cy={1300 - ph * 800} rx={60 + ph * 60} ry={30 + ph * 30} fill="#6EE7B7" opacity={0.22 * vapor * Math.sin(ph * Math.PI)} filter="url(#blur6)" />;})}
  <ellipse cx={540} cy={700} rx={140} ry={40} fill={PAL.amar} opacity={0.18} filter="url(#blur18)" />
</g>;

// bote salvavidas a la deriva con siluetas
export const Bote: React.FC<{t: number; x: number; y: number; s?: number; o?: number}> = ({t, x, y, s = 1, o = 1}) =>
  <g transform={`translate(${x} ${y + Math.sin(t / 600) * 8}) rotate(${Math.sin(t / 800) * 5}) scale(${s})`} opacity={o}>
    {[-60, -20, 20, 60].map((k, i) => <g key={i}><circle cx={k} cy={-60} r={16} fill="#1A1440" /><rect x={k - 16} y={-48} width={32} height={40} rx={12} fill="#1A1440" /></g>)}
    <path d="M-120 -20 L120 -20 Q110 30 60 36 L-60 36 Q-110 30 -120 -20Z" fill="#B07A52" />
  </g>;

// diario de a bordo abierto con la última línea que parpadea
export const Diario: React.FC<{t: number; x: number; y: number; s?: number}> = ({t, x, y, s = 1}) =>
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Sombra cx={0} cy={210} rx={330} />
    <path d="M-320 -200 Q-160 -230 0 -190 L0 200 Q-160 160 -320 190Z" fill="#F4E9D4" /><path d="M320 -200 Q160 -230 0 -190 L0 200 Q160 160 320 190Z" fill="#EADBC0" />
    {Array.from({length: 7}, (_, i) => <rect key={i} x={-280} y={-150 + i * 45} width={230 - (i % 3) * 30} height={10} rx={5} fill="#8C7BD1" opacity={0.5} />)}
    {Array.from({length: 2}, (_, i) => <rect key={i} x={40} y={-150 + i * 45} width={220} height={10} rx={5} fill="#8C7BD1" opacity={0.5} />)}
    <rect x={40} y={-60} width={180} height={12} rx={6} fill="#E53950" opacity={0.5 + 0.5 * Math.sin(t / 250)} />
    <text x={160} y={150} textAnchor="middle" fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={34} fill="#5A1E3C">25 nov 1872</text>
  </g>;

export const Mesa: React.FC<{t: number}> = ({t}) => <g>
  <rect width={1080} height={1920} fill="#3A2766" />
  <rect x={0} y={1400} width={1080} height={520} fill="#24184A" />
  <circle cx={540} cy={600} r={60} fill={PAL.amar} opacity={0.5 + 0.2 * Math.sin(t / 300)} filter="url(#glow)" />
  <Sombra cx={540} cy={1420} rx={460} />
  <rect x={100} y={1150} width={880} height={50} rx={14} fill="url(#gMadera)" />
  {[160, 880].map(k => <rect key={k} x={k} y={1200} width={40} height={220} fill="#6E4329" />)}
  <ellipse cx={330} cy={1140} rx={110} ry={26} fill="#F4F1FF" /><circle cx={330} cy={1120} r={40} fill="#FFB534" />
  <rect x={520} y={1040} width={70} height={110} rx={12} fill="#9FE0FF" opacity={0.6} />
  <path d="M700 1150 L860 1150 L840 1060 L720 1060Z" fill="#E3DEFF" /><path d="M700 1060 Q780 1020 860 1060" fill={PAL.rosa} />
</g>;

// mapa esquemático: Nueva York → Azores → Génova (curva) con barco que avanza (k 0..1)
export const MapaRuta: React.FC<{t: number; k: number}> = ({t, k}) => {
  const P = [[150, 900], [560, 1050], [930, 820]];
  const pt = (u: number) => {const a = u < 0.5 ? P[0] : P[1], b = u < 0.5 ? P[1] : P[2], v = (u % 0.5) * 2; return [a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v];};
  const [bx, by] = pt(Math.min(0.999, k));
  return <g>
    <rect width={1080} height={1920} fill="#1E2A6C" />
    <path d="M-50 500 Q120 600 180 860 Q170 1100 -50 1300Z" fill="#3B2470" /><path d="M1130 500 Q950 620 900 800 Q920 1000 1130 1250Z" fill="#3B2470" />
    {[[540, 1060], [580, 1040], [610, 1070]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={10} fill="#3B2470" />)}
    <path d={`M${P[0][0]} ${P[0][1]} L${P[1][0]} ${P[1][1]} L${P[2][0]} ${P[2][1]}`} fill="none" stroke="#fff" strokeWidth={6} strokeDasharray="14 14" strokeDashoffset={-t / 20} opacity={0.6} />
    {P.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={14} fill={i === 1 ? PAL.amar : PAL.rosa} />)}
    <g transform={`translate(${bx} ${by - 20})`}><path d="M-30 0 L30 0 L20 16 L-20 16Z" fill="#B07A52" /><path d="M0 -50 L0 0 M0 -50 L26 -8 L0 -8Z" stroke="#F4F1FF" strokeWidth={4} fill="#F4F1FF" /></g>
  </g>;
};
