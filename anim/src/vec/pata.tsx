// Ilustraciones SVG del vídeo 16 "La Pata de Elefante de Chernóbil" + FONDOS temáticos por escena (Ken Burns y desenfoque
// los aplica el Lienzo del componente). Sin contornos negros; degradados, luz volumétrica.
import React from 'react';
import {interpolate} from 'remotion';

export const K = {n0: '#07090A', horm: '#3A3F3A', hormL: '#5A6058', verde: '#7CFF6B', amar: '#FFD23F', nar: '#FF7A1A', lava: '#FF4D0A', roca: '#1C1714', rocaL: '#3A302A', azul: '#1B2A3A'};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

export const DefsPata: React.FC = () => <defs>
  <radialGradient id="pGlowN"><stop offset="0" stopColor={K.nar} stopOpacity="1" /><stop offset="0.4" stopColor={K.nar} stopOpacity="0.35" /><stop offset="1" stopColor={K.nar} stopOpacity="0" /></radialGradient>
  <radialGradient id="pGlowV"><stop offset="0" stopColor={K.verde} stopOpacity="1" /><stop offset="0.4" stopColor={K.verde} stopOpacity="0.3" /><stop offset="1" stopColor={K.verde} stopOpacity="0" /></radialGradient>
  <radialGradient id="pGlowB"><stop offset="0" stopColor="#FFF6D8" stopOpacity="1" /><stop offset="0.35" stopColor="#FFE3A0" stopOpacity="0.4" /><stop offset="1" stopColor="#FFE3A0" stopOpacity="0" /></radialGradient>
  <linearGradient id="pHaz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#FFF1C8" stopOpacity="0.55" /><stop offset="1" stopColor="#FFF1C8" stopOpacity="0" /></linearGradient>
  <linearGradient id="pRoca" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#4A3E36" /><stop offset="0.5" stopColor={K.roca} /><stop offset="1" stopColor="#0C0907" /></linearGradient>
  <linearGradient id="pLava" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFD45A" /><stop offset="0.5" stopColor={K.lava} /><stop offset="1" stopColor="#8A1A00" /></linearGradient>
  <linearGradient id="pEdif" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6A7378" /><stop offset="1" stopColor="#2E3438" /></linearGradient>
  <linearGradient id="pArco" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#5D6C78" /><stop offset="0.5" stopColor="#C9D3DB" /><stop offset="1" stopColor="#5D6C78" /></linearGradient>
</defs>;
export const G: React.FC<{x: number; y: number; r: number; id?: string; o?: number}> = ({x, y, r, id = 'pGlowN', o = 0.6}) => <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} />;

// ---------------- primer plano ----------------
// la Pata de Elefante: masa de lava negra con pliegues; luz = intensidad de la linterna; grietas 0..1
export const Pata: React.FC<{x: number; y: number; s?: number; t: number; luz?: number; grietas?: number; brillo?: number}> = ({x, y, s = 1, t, luz = 1, grietas = 0, brillo = 0.4}) =>
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={300} rx={420} ry={60} fill="#000" opacity={0.5} />
    <G x={0} y={100} r={520} id="pGlowV" o={0.18 * brillo + 0.04 * Math.sin(t / 300)} />
    <path d="M-400 300 C-420 250 -350 230 -330 180 C-310 60 -280 -40 -220 -120 C-200 -220 -120 -300 -20 -290 C60 -330 150 -280 190 -190 C260 -120 290 -20 300 90 C320 170 400 220 390 300 C330 330 260 300 200 320 C120 345 40 310 -40 330 C-140 350 -220 300 -300 330 C-360 340 -400 330 -400 300 Z" fill="url(#pRoca)" />
    {/* pliegues */}
    {Array.from({length: 9}, (_, i) => {const y0 = -230 + i * 58, w = 250 + Math.min(i, 5) * 22;
      return <path key={i} d={`M${-w} ${y0 + 20} C${-w / 2} ${y0 - 18} ${w / 2} ${y0 + 34} ${w} ${y0 + 6}`} stroke={i % 2 ? '#0A0705' : '#4D4038'} strokeWidth={i % 2 ? 14 : 7} fill="none" opacity={0.75} strokeLinecap="round" />;})}
    {/* goterones solidificados */}
    {[-300, -170, -40, 90, 230].map((dx, i) => <ellipse key={i} cx={dx} cy={300 + (i % 2) * 10} rx={70 - i * 3} ry={38} fill="#2A221D" />)}
    {[-250, -60, 140].map((dx, i) => <path key={i} d={`M${dx} -40 q-20 ${90 + i * 20} 10 ${180 + i * 30}`} stroke="#0E0A08" strokeWidth={22} fill="none" strokeLinecap="round" opacity={0.7} />)}
    {/* luz de linterna desde la izquierda */}
    <path d="M-330 300 C-360 120 -300 -60 -230 -170 C-170 -260 -60 -320 30 -300 C-60 -200 -150 0 -150 300 Z" fill="#FFE8B8" opacity={0.14 * luz} />
    {/* grietas verdosas */}
    {grietas > 0 && [[-150, -120, -60, 40, -90, 160], [80, -200, 140, -60, 110, 100], [-20, -60, 30, 60, -10, 200]].map((p, i) =>
      <path key={i} d={`M${p[0]} ${p[1]} L${p[2]} ${p[3]} L${p[4]} ${p[5]}`} stroke={K.verde} strokeWidth={6} fill="none" opacity={grietas * (0.6 + 0.3 * Math.sin(t / 200 + i))}
        strokeDasharray={600} strokeDashoffset={600 * (1 - grietas)} />)}
  </g>;

// contador Geiger: aguja + lectura
export const Geiger: React.FC<{x: number; y: number; v: number; t: number; s?: number}> = ({x, y, v, t, s = 1}) => {
  const a = interpolate(v, [0, 1], [-60, 60], cl) + Math.sin(t / 40) * 4 * v;
  return <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-150} y={-110} width={300} height={220} rx={30} fill="#C9A227" /><rect x={-125} y={-90} width={250} height={130} rx={16} fill="#F2E6C4" />
    <path d="M-95 20 A110 110 0 0 1 95 20" stroke="#5A4A1A" strokeWidth={5} fill="none" /><path d="M40 -60 A110 110 0 0 1 95 20" stroke="#D8341E" strokeWidth={10} fill="none" />
    <line x1={0} y1={30} x2={0} y2={-75} stroke="#222" strokeWidth={6} strokeLinecap="round" transform={`rotate(${a} 0 30)`} />
    <circle cx={0} cy={30} r={12} fill="#333" /><circle cx={-90} cy={80} r={14} fill={v > 0.7 && Math.sin(t / 60) > 0 ? '#FF3B1E' : '#5A2A1A'} />
    <rect x={-40} y={110} width={80} height={60} rx={10} fill="#8A6E18" /><path d="M0 170 q60 60 -20 120" stroke="#222" strokeWidth={10} fill="none" />
  </g>;
};

// trabajador con traje y linterna (perfil), paso = fase de caminar
export const Trabajador: React.FC<{x: number; y: number; s?: number; paso: number; luz?: boolean}> = ({x, y, s = 1, paso, luz = true}) => {
  const b = Math.sin(paso) * 18;
  return <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={250} rx={90} ry={16} fill="#000" opacity={0.45} />
    {luz && <path d="M60 -40 L900 -260 L900 260 Z" fill="url(#pHaz)" opacity={0.75} />}
    <rect x={-30 + b * 0.4} y={110} width={34} height={140} rx={16} fill="#5C6A52" transform={`rotate(${b * 0.6} -13 110)`} />
    <rect x={-4 - b * 0.4} y={110} width={34} height={140} rx={16} fill="#6C7A60" transform={`rotate(${-b * 0.6} 13 110)`} />
    <rect x={-55} y={-60} width={110} height={190} rx={40} fill="#7E8C70" />
    <circle cx={0} cy={-110} r={58} fill="#8C9A7E" /><rect x={10} y={-130} width={52} height={38} rx={14} fill="#26313A" opacity={0.85} />
    <circle cx={-6} cy={-80} r={24} fill="#5C6A52" /><rect x={-14} y={-60} width={16} height={46} rx={8} fill="#4A5640" />
    <rect x={20} y={-30} width={70} height={26} rx={10} fill="#7E8C70" transform={`rotate(-12 20 -30)`} />
    <rect x={70} y={-58} width={40} height={30} rx={8} fill="#2A2A2A" /><circle cx={110} cy={-44} r={14} fill="#FFF1C8" />
  </g>;
};

// sección del edificio del reactor con la masa naranja que baja (k = 0..1)
export const Seccion: React.FC<{t: number; k: number}> = ({t, k}) => {
  const pisos = 6, top = 520, h = 190;
  return <g>
    <rect x={180} y={top - 60} width={720} height={pisos * h + 60} fill="url(#pEdif)" opacity={0.9} />
    {Array.from({length: pisos + 1}, (_, i) => <rect key={i} x={180} y={top + i * h - 12} width={720} height={24} fill="#8A9298" />)}
    <rect x={180} y={top - 60} width={24} height={pisos * h + 60} fill="#8A9298" /><rect x={876} y={top - 60} width={24} height={pisos * h + 60} fill="#8A9298" />
    {/* hueco del reactor destruido */}
    <path d="M400 460 L470 420 L520 470 L600 410 L680 470 L680 520 L400 520 Z" fill={K.n0} />
    {(() => {const yb = top + k * pisos * h; return <g>
      <G x={540} y={yb} r={260} o={0.8} />
      <path d={`M440 ${top} L640 ${top} C650 ${yb - 120} 690 ${yb - 40} 660 ${yb} C620 ${yb + 50} 470 ${yb + 50} 430 ${yb} C400 ${yb - 50} 440 ${yb - 140} 440 ${top} Z`} fill="url(#pLava)" />
      {Array.from({length: 6}, (_, i) => {const q = ((t / 600 + i / 6) % 1); return <circle key={i} cx={460 + rnd(i) * 160} cy={yb - q * 200} r={8 + rnd(i + 2) * 10} fill="#FFE08A" opacity={1 - q} />;})}
    </g>;})()}
  </g>;
};

// central nuclear de noche con el reactor 4 que estalla (e = 0..1)
export const Central: React.FC<{t: number; e: number}> = ({t, e}) => <g>
  <rect x={-100} y={1350} width={1300} height={700} fill="#0E0C0B" />
  <rect x={80} y={1060} width={380} height={300} fill="#3C4246" /><rect x={460} y={980} width={480} height={380} fill="#4A5156" />
  {Array.from({length: 7}, (_, i) => <rect key={i} x={110 + i * 50} y={1120} width={22} height={30} fill="#FFD98A" opacity={0.7} />)}
  <rect x={300} y={760} width={70} height={300} fill="#5A6268" /><rect x={300} y={760} width={70} height={30} fill="#C23B2A" /><rect x={300} y={860} width={70} height={30} fill="#C23B2A" />
  <g opacity={e}>
    <G x={700} y={960} r={600 * e} o={0.9} /><G x={700} y={960} r={260} id="pGlowB" o={e} />
    <path d={`M600 980 L650 ${960 - 900 * e} L760 ${960 - 900 * e} L800 980 Z`} fill="#FFE6A0" opacity={0.25} />
    {Array.from({length: 26}, (_, i) => {const a = rnd(i) * Math.PI - Math.PI, d = 600 * e * (0.4 + rnd(i + 5) * 0.8);
      return <rect key={i} x={700 + Math.cos(a) * d} y={960 + Math.sin(a) * d} width={14 + rnd(i) * 30} height={10 + rnd(i + 1) * 20} fill="#6A6E70" transform={`rotate(${t / 5 + i * 40} ${700 + Math.cos(a) * d} ${960 + Math.sin(a) * d})`} />;})}
  </g>
  <rect x={460} y={980} width={480} height={380} fill="#4A5156" opacity={1 - e} />
</g>;

// taladro que no entra (chispas) y mira con disparo (d = 0..1 momento del disparo)
export const Taladro: React.FC<{x: number; y: number; t: number}> = ({x, y, t}) => <g transform={`translate(${x} ${y})`}>
  <rect x={-420} y={-50} width={300} height={100} rx={20} fill="#C9A227" /><rect x={-130} y={-20} width={150} height={40} fill="#9AA3A8" transform={`translate(${Math.sin(t / 25) * 4} 0)`} />
  {Array.from({length: 14}, (_, i) => {const q = (t / 300 + rnd(i)) % 1, a = -1.4 + rnd(i + 3) * 2.8;
    return <line key={i} x1={20} y1={0} x2={20 - Math.cos(a) * 200 * q} y2={Math.sin(a) * 200 * q} stroke="#FFD45A" strokeWidth={4} opacity={1 - q} />;})}
</g>;
export const Mira: React.FC<{d: number; t: number}> = ({d, t}) => <g>
  <circle cx={540} cy={1000} r={360} fill="none" stroke="#000" strokeWidth={900} opacity={0.45} />
  <circle cx={540} cy={1000} r={360} fill="none" stroke="#1A1A1A" strokeWidth={14} />
  <line x1={180} y1={1000} x2={900} y2={1000} stroke="#111" strokeWidth={4} /><line x1={540} y1={640} x2={540} y2={1360} stroke="#111" strokeWidth={4} />
  {d > 0 && <g><G x={540} y={1000} r={200 * (1 - d) + 30} id="pGlowB" o={1 - d} />
    {Array.from({length: 10}, (_, i) => {const a = rnd(i) * 6.28; return <rect key={i} x={540 + Math.cos(a) * 260 * d} y={1000 + Math.sin(a) * 260 * d} width={16} height={12} fill="#2A221C" transform={`rotate(${i * 50 + t / 4} ${540 + Math.cos(a) * 260 * d} ${1000 + Math.sin(a) * 260 * d})`} />;})}</g>}
</g>;

// cristales de chernobilita que brotan (k)
export const Cristales: React.FC<{t: number; k: number}> = ({t, k}) => <g>
  <path d="M220 1300 C200 1000 340 820 540 800 C760 790 880 1000 860 1300 Z" fill="url(#pRoca)" />
  {Array.from({length: 11}, (_, i) => {const x = 330 + i * 42, h = (90 + rnd(i) * 220) * interpolate(k, [i / 14, i / 14 + 0.4], [0, 1], cl), a = -30 + rnd(i + 4) * 60;
    return <g key={i} transform={`translate(${x} ${1110 - rnd(i + 8) * 80}) rotate(${a})`}>
      <path d={`M-18 0 L0 ${-h} L18 0 L0 24 Z`} fill="#B8FFB0" opacity={0.85} /><path d={`M0 ${-h} L18 0 L0 24 Z`} fill="#5ED65A" opacity={0.85} />
      <G x={0} y={-h / 2} r={h * 0.6 + 10} id="pGlowV" o={0.4 + 0.2 * Math.sin(t / 250 + i)} /></g>;})}
</g>;

// el arco del Nuevo Confinamiento Seguro
export const Arco: React.FC<{t: number}> = ({t}) => <g>
  <path d="M60 1380 C60 760 1020 760 1020 1380 Z" fill="url(#pArco)" />
  {Array.from({length: 9}, (_, i) => <path key={i} d={`M${60 + i * 120} 1380 C${60 + i * 120} ${1000 - Math.sin((i / 8) * Math.PI) * 200} ${120 + i * 120} ${1000 - Math.sin((i / 8) * Math.PI) * 200} ${120 + i * 120} 1380`} stroke="#8899A6" strokeWidth={3} fill="none" opacity={0.5} />)}
  <rect x={-100} y={1380} width={1300} height={700} fill="#1A1E22" />
  <ellipse cx={540} cy={1385} rx={520} ry={24} fill="#000" opacity={0.4} />
</g>;

// ---------------- FONDOS por escena (nunca repetidos) ----------------
export type FondoP = 'pasillo' | 'incendio' | 'magma' | 'goteras' | 'basalto' | 'radiacion' | 'acero' | 'micro' | 'niebla' | 'pasilloOsc' | 'interior' | 'eternidad';
export const FondoPata: React.FC<{id: FondoP; t: number}> = ({id, t}) => {
  const lg = (a: string, b: string) => <><defs><linearGradient id={'fp_' + id} x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient></defs>
    <rect x={-300} y={-300} width={1680} height={2520} fill={`url(#fp_${id})`} /></>;
  const polvo = (c: string, n = 60) => Array.from({length: n}, (_, i) => {const y = ((rnd(i) * 2300 - t * (0.01 + rnd(i + 2) * 0.03)) % 2300 + 2300) % 2300 - 200;
    return <circle key={i} cx={rnd(i + 30) * 1300 - 100 + Math.sin(t / 900 + i) * 20} cy={y} r={1.5 + rnd(i + 5) * 4} fill={c} opacity={0.15 + rnd(i + 7) * 0.4} />;});
  switch (id) {
    case 'pasillo': case 'pasilloOsc': return <g>{lg(id === 'pasillo' ? '#1E2420' : '#0B0E0C', id === 'pasillo' ? '#0A0C0A' : '#030403')}
      <path d="M-300 -300 L380 820 L700 820 L1380 -300 Z" fill="#262C27" opacity={0.6} /><path d="M-300 2220 L380 1100 L700 1100 L1380 2220 Z" fill="#141814" />
      <rect x={380} y={820} width={320} height={280} fill="#060706" />
      {Array.from({length: 6}, (_, i) => <line key={i} x1={-300} y1={-100 + i * 60} x2={380 + i * 4} y2={830 + i * 8} stroke="#4A524A" strokeWidth={18 - i * 2} opacity={0.6} />)}
      <path d="M-200 700 L1300 300 L1300 1300 L-200 1100 Z" fill="#FFF1C8" opacity={id === 'pasillo' ? 0.06 : 0.025} />{polvo('#FFF1C8')}</g>;
    case 'incendio': return <g>{lg('#1A0602', '#3A1406')}<G x={700} y={1100} r={1100} o={0.35} />
      {Array.from({length: 8}, (_, i) => <circle key={i} cx={300 + rnd(i) * 700} cy={((900 - t * 0.05 - i * 140) % 1400 + 1400) % 1400 - 300} r={180 + rnd(i + 3) * 160} fill="#2A2220" opacity={0.5} />)}{polvo('#FFB35A', 80)}</g>;
    case 'magma': return <g>{lg('#200500', '#4A1000')}{Array.from({length: 14}, (_, i) => <path key={i} d={`M-300 ${-200 + i * 170} C200 ${-150 + i * 170 + Math.sin(t / 900 + i) * 60} 800 ${-260 + i * 170} 1400 ${-180 + i * 170}`} stroke={i % 2 ? '#FF6A1A' : '#2A0800'} strokeWidth={i % 2 ? 14 : 70} fill="none" opacity={i % 2 ? 0.35 + 0.15 * Math.sin(t / 400 + i) : 0.7} />)}</g>;
    case 'goteras': return <g>{lg('#16201C', '#070B09')}{Array.from({length: 9}, (_, i) => <rect key={i} x={-300 + i * 190} y={-300} width={12} height={2520} fill="#2C3A33" opacity={0.6} />)}
      {Array.from({length: 18}, (_, i) => {const q = ((t / 1400 + rnd(i)) % 1); return <ellipse key={i} cx={rnd(i + 9) * 1080} cy={-100 + q * 2100} rx={4} ry={14} fill="#9FD8C0" opacity={0.4 * (1 - q)} />;})}
      {[200, 880].map((x, i) => <G key={i} x={x} y={260} r={260} id="pGlowN" o={0.25 + 0.2 * Math.max(0, Math.sin(t / 500 + i * 2))} />)}</g>;
    case 'basalto': return <g>{lg('#141110', '#050404')}{Array.from({length: 40}, (_, i) => <path key={i} d={`M${rnd(i) * 1500 - 200} ${rnd(i + 1) * 2400 - 200} l${80 + rnd(i + 2) * 200} ${-40 + rnd(i + 3) * 80}`} stroke="#3A302A" strokeWidth={3 + rnd(i + 4) * 8} opacity={0.6} />)}
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={rnd(i + 50) * 1300 - 100} cy={rnd(i + 60) * 2300 - 200} r={6 + rnd(i + 70) * 30} fill="#0A0807" opacity={0.7} />)}</g>;
    case 'radiacion': return <g>{lg('#04140A', '#020804')}<G x={540} y={900} r={1100} id="pGlowV" o={0.18 + 0.05 * Math.sin(t / 180)} />{polvo('#B8FF9F', 120)}
      {Array.from({length: 40}, (_, i) => <rect key={i} x={-300} y={-300 + i * 64 + (t / 15) % 64} width={1680} height={2} fill="#7CFF6B" opacity={0.05} />)}</g>;
    case 'acero': return <g>{lg('#2A2E31', '#101214')}{Array.from({length: 7}, (_, i) => <rect key={i} x={-300} y={-300 + i * 380} width={1680} height={360} fill={i % 2 ? '#2F3438' : '#25292C'} />)}
      {Array.from({length: 60}, (_, i) => <line key={i} x1={rnd(i) * 1500 - 200} y1={rnd(i + 1) * 2400 - 200} x2={rnd(i) * 1500 - 50} y2={rnd(i + 1) * 2400 - 190} stroke="#6A7176" strokeWidth={2} opacity={0.5} />)}
      {Array.from({length: 7}, (_, i) => <rect key={i} x={-300} y={-120 + i * 380} width={1680} height={6} fill="#4A5055" />)}</g>;
    case 'micro': return <g>{lg('#03100A', '#000402')}{Array.from({length: 14}, (_, i) => <g key={i}><line x1={-300 + i * 120} y1={-300} x2={-300 + i * 120} y2={2220} stroke="#2A5A3A" strokeWidth={1.5} opacity={0.4} /><line x1={-300} y1={-300 + i * 180} x2={1380} y2={-300 + i * 180} stroke="#2A5A3A" strokeWidth={1.5} opacity={0.4} /></g>)}
      {Array.from({length: 22}, (_, i) => <circle key={i} cx={rnd(i + 3) * 1300 - 100} cy={rnd(i + 13) * 2300 - 200} r={30 + rnd(i + 23) * 90} fill="#7CFF6B" opacity={0.06 + 0.06 * Math.sin(t / 500 + i)} />)}</g>;
    case 'interior': return <g>{lg('#141C24', '#050709')}{Array.from({length: 5}, (_, i) => <path key={i} d={`M${100 + i * 220} -300 L${40 + i * 220 + Math.sin(t / 2000 + i) * 30} 2220 L${160 + i * 220 + Math.sin(t / 2000 + i) * 30} 2220 L${170 + i * 220} -300 Z`} fill="#C9D8E8" opacity={0.05} />)}{polvo('#C9D8E8', 50)}</g>;
    case 'eternidad': return <g>{lg('#060A14', '#000000')}<path d="M440 -300 L640 -300 L760 2220 L320 2220 Z" fill="#BFD4FF" opacity={0.05} />{polvo('#BFD4FF', 90)}</g>;
    case 'niebla': return <g>{lg('#4A5866', '#1C232A')}<G x={820} y={600} r={500} id="pGlowB" o={0.3} />
      {Array.from({length: 6}, (_, i) => <ellipse key={i} cx={((i * 400 + t * 0.03) % 1800) - 300} cy={1250 + i * 40} rx={600} ry={70} fill="#C8D2DA" opacity={0.12} />)}
      <path d="M-300 1400 L200 1300 L320 1360 L520 1290 L800 1370 L1380 1310 L1380 2220 L-300 2220 Z" fill="#20262B" /></g>;
  }
};
