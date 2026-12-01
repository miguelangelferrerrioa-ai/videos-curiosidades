// Ilustraciones SVG del vídeo 11 (móvil antes de dormir): dormitorio de noche, persona en la cama con el móvil (cara iluminada
// de azul), moléculas de melatonina, hipnograma, notificaciones, reloj que gira, luna/modo noche.
import React from 'react';
import {PAL, Sombra} from './arte';

const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};
const PIEL = ['#F2B48C', '#F8C9A6', '#D98E6C'];

export const Dormitorio: React.FC<{t: number; luz?: number}> = ({t, luz = 0}) => <g>
  <rect width={1080} height={1920} fill="#1E1650" />
  <rect x={620} y={320} width={340} height={460} rx={24} fill="#14163A" />
  {Array.from({length: 12}, (_, i) => <circle key={i} cx={650 + rnd(i) * 280} cy={350 + rnd(i + 4) * 400} r={2.5} fill="#fff" opacity={0.3 + 0.5 * Math.abs(Math.sin(t / 800 + i))} />)}
  <circle cx={860} cy={430} r={50} fill="#FFE6F2" opacity={0.9} /><circle cx={882} cy={415} r={46} fill="#14163A" />
  <rect x={780} y={320} width={14} height={460} fill="#2A1B4F" /><rect x={620} y={540} width={340} height={14} fill="#2A1B4F" />
  <rect x={0} y={1560} width={1080} height={360} fill="#140F3A" />
  {luz > 0 && <ellipse cx={420} cy={1100} rx={420} ry={360} fill="#6C8BFF" opacity={0.28 * luz} filter="url(#blur18)" />}
</g>;

// persona tumbada en la cama, mirando el móvil (brazo arriba); luz = brillo azul en la cara; ojos 0 abiertos .. 1 cerrados
export const EnCama: React.FC<{t: number; luz?: number; ojos?: number; movil?: boolean}> = ({t, luz = 1, ojos = 0, movil = true}) => {
  const resp = Math.sin(t / 1400) * 6;
  return <g>
    <Sombra cx={540} cy={1600} rx={520} />
    <rect x={60} y={1260} width={960} height={330} rx={40} fill="#3B2470" />
    <rect x={40} y={1080} width={60} height={520} rx={24} fill="#5B3A9E" /><rect x={980} y={1200} width={60} height={400} rx={24} fill="#5B3A9E" />
    <ellipse cx={250} cy={1250} rx={170} ry={70} fill="#E3DEFF" />
    {/* cabeza */}
    <circle cx={300} cy={1180} r={95} fill={PIEL[0]} /><circle cx={330} cy={1200} r={80} fill={PIEL[2]} opacity={0.35} />
    <path d="M205 1170 Q215 1070 310 1080 Q390 1085 395 1150 Q330 1110 260 1140Z" fill="#2A1B4F" />
    {[0, 1].map(k => ojos > 0.5 ? <rect key={k} x={318 + k * 44 - 14} y={1170} width={28} height={6} rx={3} fill={PAL.noche1} /> : <ellipse key={k} cx={318 + k * 44} cy={1172} rx={9} ry={12 * (1 - ojos)} fill={PAL.noche1} />)}
    {luz > 0 && <ellipse cx={340} cy={1180} rx={90} ry={80} fill="#6C8BFF" opacity={0.35 * luz} />}
    {/* manta */}
    <path d={`M180 ${1260 + resp} Q500 ${1180 + resp} 1000 ${1240 + resp} L1000 1500 Q560 1540 120 1500Z`} fill="#3F5BD9" />
    <path d={`M560 ${1220 + resp} Q800 ${1200 + resp} 1000 ${1240 + resp} L1000 1500 Q780 1520 560 1510Z`} fill="#000" opacity={0.15} />
    {movil && <g transform={`translate(${430} ${1010 + Math.sin(t / 900) * 4}) rotate(-15)`}>
      <rect x={-20} y={60} width={50} height={140} rx={24} fill="#3F5BD9" /><circle cx={6} cy={60} r={26} fill={PIEL[0]} />
      <rect x={-45} y={-60} width={95} height={170} rx={16} fill="#1A1440" /><rect x={-38} y={-52} width={81} height={154} rx={10} fill="#9FE0FF" opacity={0.6 + 0.4 * luz} />
      <ellipse cx={0} cy={20} rx={160} ry={180} fill="#6C8BFF" opacity={0.18 * luz} filter="url(#blur18)" />
    </g>}
  </g>;
};

// moléculas de melatonina (hexágonos) que suben del cerebro; 'freno' 0..1 las detiene y apaga
export const Melatonina: React.FC<{t: number; x: number; y: number; freno?: number}> = ({t, x, y, freno = 0}) =>
  <g>{Array.from({length: 12}, (_, i) => {const ph = ((t / 2600) * (1 - freno * 0.85) + rnd(i)) % 1, xx = x - 260 + rnd(i + 2) * 520, yy = y - ph * 600;
    return <polygon key={i} points={Array.from({length: 6}, (_, k) => `${xx + Math.cos(k * Math.PI / 3) * 28},${yy + Math.sin(k * Math.PI / 3) * 28}`).join(' ')} fill="#B9AEE8"
      opacity={(1 - freno * 0.8) * Math.sin(ph * Math.PI)} />;})}</g>;

// rayos de luz azul que salen de un punto
export const Rayos: React.FC<{t: number; x: number; y: number; k: number}> = ({t, x, y, k}) =>
  <g opacity={k}>{Array.from({length: 9}, (_, i) => {const a = -Math.PI / 2 + (i - 4) * 0.22, L = 700 + Math.sin(t / 300 + i) * 40;
    return <line key={i} x1={x} y1={y} x2={x + Math.cos(a) * L} y2={y + Math.sin(a) * L} stroke="#6C8BFF" strokeWidth={22} strokeLinecap="round" opacity={0.35} />;})}</g>;

// hipnograma: barras por fase; 'rem' escala las barras de REM
export const Hipnograma: React.FC<{k: number; rem: number}> = ({k, rem}) => {
  const fases = [1, 2, 3, 2, 4, 1, 2, 3, 4, 2, 1, 4, 2, 4];
  return <g transform="translate(110 900)">
    <rect x={-30} y={-80} width={920} height={620} rx={30} fill="#14163A" opacity={0.6} />
    {fases.map((f, i) => {const r = f === 4, h = (r ? 300 * rem : f * 90) * Math.min(1, Math.max(0, k * fases.length - i));
      return <rect key={i} x={i * 62} y={460 - h} width={46} height={h} rx={12} fill={r ? PAL.rosa : '#6C8BFF'} opacity={r ? 1 : 0.7} />;})}
    <text x={0} y={520} fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={36} fill="#E3DEFF">fases del sueño</text>
    <rect x={560} y={490} width={30} height={30} rx={8} fill={PAL.rosa} /><text x={600} y={518} fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={36} fill={PAL.rosa}>REM</text>
  </g>;
};

// pila de notificaciones que aparecen (n de 0..N)
export const Notis: React.FC<{t: number; n: number}> = ({t, n}) => {
  const L = [['💬', 'Nuevo mensaje'], ['❤️', 'Le gusta tu vídeo'], ['▶️', 'Vídeo recomendado'], ['🔔', '3 notificaciones'], ['📸', 'Nueva historia'], ['💬', 'Grupo: 12 mensajes']];
  return <g>{L.slice(0, Math.ceil(n)).map(([e, s], i) => {const p = Math.min(1, n - i);
    return <g key={i} transform={`translate(${140 + (1 - p) * 300} ${560 + i * 150})`} opacity={p}>
      <rect x={0} y={0} width={800} height={120} rx={32} fill="#F4F1FF" opacity={0.95} /><text x={40} y={80} fontSize={56}>{e}</text>
      <text x={130} y={76} fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={44} fill="#1A1440">{s}</text></g>;})}</g>;
};

// reloj que gira rápido (horas que se van)
export const Reloj: React.FC<{t: number; x: number; y: number; r: number; vel?: number}> = ({t, x, y, r, vel = 1}) => <g>
  <circle cx={x} cy={y} r={r} fill="#F4F1FF" /><circle cx={x} cy={y} r={r * 0.9} fill="#E3DEFF" />
  {Array.from({length: 12}, (_, i) => <rect key={i} x={x - 5} y={y - r * 0.85} width={10} height={r * 0.12} rx={5} fill="#5B3A9E" transform={`rotate(${i * 30} ${x} ${y})`} />)}
  <rect x={x - 8} y={y - r * 0.5} width={16} height={r * 0.5} rx={8} fill="#1A1440" transform={`rotate(${(t / 40) * vel / 12} ${x} ${y})`} />
  <rect x={x - 5} y={y - r * 0.75} width={10} height={r * 0.75} rx={5} fill={PAL.rosa} transform={`rotate(${(t / 40) * vel} ${x} ${y})`} />
  <circle cx={x} cy={y} r={14} fill="#1A1440" />
</g>;

// móvil grande con brillo que baja y luna (modo noche)
export const MovilNoche: React.FC<{t: number; x: number; y: number; brillo: number; luna: number}> = ({t, x, y, brillo, luna}) => <g transform={`translate(${x} ${y})`}>
  <Sombra cx={0} cy={420} rx={220} o={0.3} />
  <rect x={-200} y={-380} width={400} height={760} rx={56} fill="#1A1440" />
  <rect x={-180} y={-360} width={360} height={720} rx={40} fill={`rgb(${Math.round(60 + 160 * brillo)},${Math.round(80 + 150 * brillo)},${Math.round(140 + 110 * brillo)})`} />
  <rect x={-140} y={200} width={280} height={24} rx={12} fill="#fff" opacity={0.4} /><rect x={-140} y={200} width={280 * brillo} height={24} rx={12} fill={PAL.amar} />
  <g opacity={luna} transform={`translate(0 -80) scale(${0.8 + 0.2 * luna})`}><circle cx={0} cy={0} r={110} fill="#FFE6F2" /><circle cx={45} cy={-30} r={100} fill={`rgb(${Math.round(60 + 160 * brillo)},${Math.round(80 + 150 * brillo)},${Math.round(140 + 110 * brillo)})`} /></g>
  <ellipse cx={0} cy={0} rx={320} ry={480} fill="#6C8BFF" opacity={0.15 * brillo} filter="url(#blur18)" />
</g>;
