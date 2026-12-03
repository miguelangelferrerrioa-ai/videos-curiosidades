// Ilustraciones SVG del vídeo 15 "La señal Wow!": cielo, papel impreso, Big Ear, gráfica de la señal, dial, átomo,
// espectro con candado, Sagitario, nube de hidrógeno + magnetar, Tierra. Sin contornos negros; degradados y brillos.
import React from 'react';
import {interpolate} from 'remotion';

export const C = {n0: '#050A1A', n1: '#0D1B3D', acero: '#1A3A6E', cian: '#00E5FF', rojo: '#FF3B3B', papel: '#E9E2CF', papelS: '#CFC6AE', tinta: '#3A4A5E', violeta: '#6B4BD6'};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

export const DefsWow: React.FC = () => <defs>
  <linearGradient id="wCielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={C.n0} /><stop offset="0.7" stopColor={C.n1} /><stop offset="1" stopColor="#1B2F5E" /></linearGradient>
  <radialGradient id="wGlowC"><stop offset="0" stopColor={C.cian} stopOpacity="1" /><stop offset="0.4" stopColor={C.cian} stopOpacity="0.35" /><stop offset="1" stopColor={C.cian} stopOpacity="0" /></radialGradient>
  <radialGradient id="wGlowR"><stop offset="0" stopColor={C.rojo} stopOpacity="1" /><stop offset="0.4" stopColor={C.rojo} stopOpacity="0.35" /><stop offset="1" stopColor={C.rojo} stopOpacity="0" /></radialGradient>
  <radialGradient id="wGlowB"><stop offset="0" stopColor="#FFFFFF" stopOpacity="1" /><stop offset="0.3" stopColor="#BFEFFF" stopOpacity="0.5" /><stop offset="1" stopColor="#BFEFFF" stopOpacity="0" /></radialGradient>
  <radialGradient id="wLampara" cx="0.5" cy="0.2" r="0.8"><stop offset="0" stopColor="#FFD9A0" stopOpacity="0.55" /><stop offset="1" stopColor="#FFD9A0" stopOpacity="0" /></radialGradient>
  <linearGradient id="wPapel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#F3EEDD" /><stop offset="1" stopColor={C.papelS} /></linearGradient>
  <linearGradient id="wMetal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8FA8CC" /><stop offset="1" stopColor="#3B5680" /></linearGradient>
  <radialGradient id="wTierra" cx="0.35" cy="0.35"><stop offset="0" stopColor="#4FA3FF" /><stop offset="0.7" stopColor="#1E5AB8" /><stop offset="1" stopColor="#0E2C66" /></radialGradient>
  <radialGradient id="wNube"><stop offset="0" stopColor="#5E7BD9" stopOpacity="0.8" /><stop offset="0.6" stopColor="#34479E" stopOpacity="0.35" /><stop offset="1" stopColor="#34479E" stopOpacity="0" /></radialGradient>
  <radialGradient id="wNubeOn"><stop offset="0" stopColor="#B6FBFF" stopOpacity="0.95" /><stop offset="0.5" stopColor={C.cian} stopOpacity="0.45" /><stop offset="1" stopColor={C.cian} stopOpacity="0" /></radialGradient>
</defs>;

export const Glow: React.FC<{x: number; y: number; r: number; id?: string; o?: number}> = ({x, y, r, id = 'wGlowC', o = 0.6}) =>
  <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} />;

// cielo estrellado que gira despacio alrededor de un punto
export const Cielo: React.FC<{t: number; n?: number; giro?: number; cx?: number; cy?: number; base?: boolean}> = ({t, n = 160, giro = 0.6, cx = 540, cy = 2400, base = false}) => <g>
  {base && <rect width={1080} height={1920} fill="url(#wCielo)" />}
  <g transform={`rotate(${(t / 1000) * giro} ${cx} ${cy})`}>
    {Array.from({length: n}, (_, i) => {const x = rnd(i) * 2600 - 760, y = rnd(i + 99) * 2600 - 340, r = 0.8 + rnd(i + 7) * 2.6, tw = 0.55 + 0.45 * Math.sin(t / 400 + i);
      return <circle key={i} cx={x} cy={y} r={r} fill={i % 9 ? '#E6F3FF' : '#9FEFFF'} opacity={tw} />;})}
  </g>
  {/* vía láctea */}
  <ellipse cx={540} cy={700} rx={900} ry={120} transform="rotate(-28 540 700)" fill="url(#wNube)" opacity={0.35} />
</g>;

// papel continuo de 1977 con columnas de códigos; el 6EQUJ5 se rodea (k=0..1) y aparece «Wow!» (w=0..1)
const COLS = ['1', '6', 'E', 'Q', 'U', 'J', '5', '1', '1'];
export const Papel: React.FC<{x: number; y: number; s?: number; k?: number; w?: number; t: number}> = ({x, y, s = 1, k = 1, w = 1, t}) => {
  const filas = 14, fh = 64;
  const circ = 2 * Math.PI * 110;
  return <g transform={`translate(${x} ${y}) scale(${s}) rotate(-4)`}>
    <rect x={-330} y={-500} width={680} height={1020} rx={8} fill="#000" opacity={0.25} transform="translate(18 26)" />
    <rect x={-340} y={-510} width={680} height={1020} rx={6} fill="url(#wPapel)" />
    {/* perforaciones laterales */}
    {Array.from({length: 16}, (_, i) => <g key={i}><circle cx={-310} cy={-480 + i * 64} r={9} fill="#B8AF98" /><circle cx={310} cy={-480 + i * 64} r={9} fill="#B8AF98" /></g>)}
    {/* bandas verdes del papel pijama */}
    {Array.from({length: 8}, (_, i) => <rect key={i} x={-285} y={-510 + i * 128} width={570} height={64} fill="#BFD9B8" opacity={0.35} />)}
    {Array.from({length: filas}, (_, r) => <g key={r}>{Array.from({length: 9}, (_, c) => {
      const centro = c === 2 && r >= 4 && r <= 9;
      const ch = centro ? '6EQUJ5'[r - 4] : (rnd(r * 9 + c) > 0.55 ? String(Math.floor(rnd(r * 13 + c) * 4) + 1) : '1');
      return <text key={c} x={-250 + c * 62} y={-430 + r * fh} fontFamily="'Courier New', monospace" fontWeight={700} fontSize={46} fill={centro ? '#1E2A3A' : C.tinta} opacity={centro ? 1 : 0.7}>{ch}</text>;})}</g>)}
    {/* círculo rojo a mano */}
    <ellipse cx={-110} cy={-90} rx={70} ry={215} fill="none" stroke={C.rojo} strokeWidth={10} strokeLinecap="round"
      strokeDasharray={circ * 1.35} strokeDashoffset={circ * 1.35 * (1 - k)} transform="rotate(-3 -110 -90)" opacity={0.92} />
    {/* «Wow!» */}
    <g opacity={w} transform={`translate(70 -150) rotate(-10) scale(${0.6 + 0.4 * w})`}>
      <text x={0} y={0} fontFamily="Caveat, cursive" fontWeight={700} fontSize={190} fill={C.rojo}>Wow!</text>
    </g>
    {/* luz de flexo que respira */}
    <rect x={-340} y={-510} width={680} height={1020} fill="url(#wLampara)" opacity={0.6 + 0.1 * Math.sin(t / 700)} />
  </g>;
};

// Big Ear: reflector plano gigante en un campo, de noche
export const BigEar: React.FC<{t: number; y?: number; s?: number; onda?: number}> = ({t, y = 1250, s = 1, onda = 0}) => <g transform={`translate(540 ${y}) scale(${s})`}>
  <path d="M-900 120 Q0 40 900 120 L900 900 L-900 900 Z" fill="#0B1A33" />
  <path d="M-900 160 Q0 90 900 160 L900 900 L-900 900 Z" fill="#10264A" />
  {/* reflector inclinado */}
  <path d="M-470 60 L470 60 L430 -260 L-430 -260 Z" fill="url(#wMetal)" opacity={0.95} />
  {Array.from({length: 12}, (_, i) => <line key={i} x1={-430 + i * 78} y1={-258} x2={-470 + i * 85.5} y2={58} stroke="#2B4468" strokeWidth={4} opacity={0.6} />)}
  {Array.from({length: 5}, (_, i) => <line key={i} x1={-430 - i * 8} y1={-258 + i * 79} x2={430 + i * 8} y2={-258 + i * 79} stroke="#2B4468" strokeWidth={3} opacity={0.5} />)}
  {/* reflector plano de enfrente y suelo metálico */}
  <path d="M-520 70 L520 70 L560 130 L-560 130 Z" fill="#6E8DB8" opacity={0.7} />
  <rect x={-500} y={150} width={60} height={180} fill="#4D6B96" /><rect x={440} y={150} width={60} height={180} fill="#4D6B96" />
  <rect x={-500} y={150} width={1000} height={30} fill="#5C7BA6" />
  {/* edificio de control con ventana encendida */}
  <rect x={560} y={70} width={170} height={110} rx={6} fill="#22385E" /><rect x={600} y={100} width={60} height={40} fill="#FFD9A0" opacity={0.85 + 0.15 * Math.sin(t / 300)} />
  <ellipse cx={0} cy={190} rx={620} ry={30} fill="#000" opacity={0.3} />
  {/* onda que cae del cielo */}
  {onda > 0 && [0, 1, 2].map(i => {const k = ((t / 900 + i / 3) % 1); return <ellipse key={i} cx={0} cy={-260 - 900 * (1 - k)} rx={200 + 500 * k} ry={60 + 120 * k} fill="none" stroke={C.cian} strokeWidth={6} opacity={onda * (1 - k) * 0.8} />;})}
</g>;

// gráfica de la señal: ruido plano y una campana (k = 0..1 progreso del trazo)
export const Grafica: React.FC<{t: number; k: number; alto?: number}> = ({t, k, alto = 1}) => {
  const N = 160, x0 = 90, x1 = 990, y0 = 1250;
  const pts = Array.from({length: N + 1}, (_, i) => {
    const u = i / N, x = x0 + (x1 - x0) * u, campana = Math.exp(-Math.pow((u - 0.55) / 0.09, 2)) * 620 * alto;
    return [x, y0 - campana - (rnd(i + Math.floor(t / 90)) - 0.5) * 34];
  });
  const m = Math.max(2, Math.floor(N * k));
  const d = pts.slice(0, m).map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
  const last = pts[m - 1];
  return <g>
    <rect x={60} y={480} width={960} height={900} rx={30} fill="#08142B" />
    {Array.from({length: 9}, (_, i) => <line key={i} x1={60} x2={1020} y1={540 + i * 100} y2={540 + i * 100} stroke="#16305A" strokeWidth={2} />)}
    {Array.from({length: 10}, (_, i) => <line key={i} y1={480} y2={1380} x1={100 + i * 100} x2={100 + i * 100} stroke="#16305A" strokeWidth={2} />)}
    <line x1={60} x2={1020} y1={y0 - 20} y2={y0 - 20} stroke={C.acero} strokeWidth={3} strokeDasharray="12 10" />
    <path d={d} fill="none" stroke={C.cian} strokeWidth={14} opacity={0.25} strokeLinejoin="round" />
    <path d={d} fill="none" stroke={C.cian} strokeWidth={5} strokeLinejoin="round" />
    <Glow x={last[0]} y={last[1]} r={60} o={0.9} />
  </g>;
};

// dial de radio antiguo: a = frecuencia mostrada (1380..1460)
export const Dial: React.FC<{f: number; t: number}> = ({f, t}) => {
  const pos = interpolate(f, [1380, 1460], [140, 940], cl);
  return <g>
    <rect x={70} y={640} width={940} height={360} rx={40} fill="#3A2A1E" />
    <rect x={100} y={670} width={880} height={300} rx={26} fill="#E8D6A8" />
    <rect x={100} y={670} width={880} height={300} rx={26} fill="url(#wLampara)" opacity={0.6} />
    {Array.from({length: 41}, (_, i) => <line key={i} x1={140 + i * 20} x2={140 + i * 20} y1={720} y2={i % 5 ? 760 : 790} stroke="#5A4630" strokeWidth={i % 5 ? 3 : 5} />)}
    {[1380, 1400, 1420, 1440, 1460].map(v => <text key={v} x={interpolate(v, [1380, 1460], [140, 940])} y={850} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill={v === 1420 ? '#C2271E' : '#5A4630'}>{v}</text>)}
    <rect x={pos - 4} y={690} width={8} height={260} fill={C.rojo} />
    <Glow x={pos} y={820} r={90} id="wGlowR" o={0.35 + 0.1 * Math.sin(t / 200)} />
    <text x={540} y={935} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={30} fill="#5A4630" letterSpacing={8}>MHz</text>
  </g>;
};

// átomo de hidrógeno que vibra y suelta una onda
export const Atomo: React.FC<{x: number; y: number; t: number; s?: number}> = ({x, y, t, s = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <Glow x={0} y={0} r={260} o={0.35} />
  <circle r={60} fill="#FF6B6B" /><circle r={60} fill="url(#wGlowB)" opacity={0.4} />
  <ellipse rx={220} ry={90} fill="none" stroke="#7FD9FF" strokeWidth={4} opacity={0.6} transform={`rotate(${t / 30})`} />
  <circle cx={220 * Math.cos(t / 260)} cy={90 * Math.sin(t / 260)} r={22} fill={C.cian} transform={`rotate(${t / 30})`} />
  {[0, 1, 2].map(i => {const k = (t / 1200 + i / 3) % 1; return <circle key={i} r={120 + 500 * k} fill="none" stroke={C.cian} strokeWidth={5} opacity={(1 - k) * 0.7} />;})}
</g>;

// espectro de frecuencias con la banda protegida y un candado
export const Espectro: React.FC<{t: number; cierre: number}> = ({t, cierre}) => <g>
  {Array.from({length: 46}, (_, i) => {const x = 70 + i * 20.5, banda = i >= 21 && i <= 24, h = banda ? 40 : 120 + 380 * Math.abs(Math.sin(i * 1.7 + t / 260)) * (0.5 + rnd(i) * 0.5);
    return <rect key={i} x={x} y={1300 - h} width={14} height={h} rx={4} fill={banda ? C.rojo : C.acero} opacity={banda ? 0.9 : 0.85} />;})}
  <rect x={495} y={720} width={90} height={600} fill={C.rojo} opacity={0.12} />
  <g transform={`translate(540 ${640}) scale(${0.8 + 0.2 * cierre})`} opacity={Math.min(1, cierre * 2)}>
    <Glow x={0} y={20} r={200} id="wGlowR" o={0.45} />
    <path d={`M-60 0 L-60 ${-70 - 30 * (1 - cierre)} A60 60 0 0 1 60 ${-70 - 30 * (1 - cierre)} L60 ${-30 * (1 - cierre)}`} fill="none" stroke="#D9DDE8" strokeWidth={22} strokeLinecap="round" />
    <rect x={-100} y={0} width={200} height={160} rx={26} fill={C.rojo} />
    <circle cx={0} cy={65} r={18} fill="#7A1010" /><rect x={-7} y={70} width={14} height={45} rx={6} fill="#7A1010" />
  </g>
  <text x={540} y={1380} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={52} fill={C.rojo}>1.420 MHz</text>
</g>;

// Sagitario (estrellas principales aproximadas, «tetera») que se dibuja con k
const SAG: [number, number][] = [[300, 900], [420, 760], [560, 820], [520, 980], [380, 1060], [690, 700], [760, 860], [700, 1040], [830, 1150]];
const SAGL: [number, number][] = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [2, 5], [5, 6], [6, 3], [6, 7], [7, 3], [7, 8]];
export const Sagitario: React.FC<{t: number; k: number; punto?: number}> = ({t, k, punto = 0}) => <g>
  {SAGL.map(([a, b], i) => {const q = interpolate(k, [i / SAGL.length, (i + 1) / SAGL.length], [0, 1], cl), [x1, y1] = SAG[a], [x2, y2] = SAG[b];
    return <line key={i} x1={x1} y1={y1} x2={x1 + (x2 - x1) * q} y2={y1 + (y2 - y1) * q} stroke="#7FD9FF" strokeWidth={4} opacity={0.7} strokeLinecap="round" />;})}
  {SAG.map(([x, y], i) => <g key={i}><Glow x={x} y={y} r={40} o={0.6} /><circle cx={x} cy={y} r={9} fill="#FFFFFF" /></g>)}
  {punto > 0 && <g><Glow x={600} y={610} r={160 + 30 * Math.sin(t / 150)} id="wGlowR" o={punto * 0.8} /><circle cx={600} cy={610} r={14} fill="#FFFFFF" opacity={punto} /></g>}
</g>;

// antena pequeña que apunta y solo oye ruido
export const Antena: React.FC<{x: number; y: number; s?: number; ang?: number}> = ({x, y, s = 1, ang = -30}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x={-14} y={0} width={28} height={140} fill="#3B5680" /><rect x={-70} y={130} width={140} height={24} rx={8} fill="#2B4468" />
  <g transform={`rotate(${ang})`}><path d="M-120 -20 Q0 70 120 -20 Z" fill="url(#wMetal)" /><line x1={0} y1={20} x2={0} y2={-90} stroke="#8FA8CC" strokeWidth={6} /><circle cx={0} cy={-95} r={10} fill={C.cian} /></g>
</g>;

// nube de hidrógeno fría que se enciende (on) por el destello de un magnetar
export const NubeMagnetar: React.FC<{t: number; on: number; pulso: number}> = ({t, on, pulso}) => <g>
  {Array.from({length: 14}, (_, i) => {const x = 380 + rnd(i) * 520, y = 820 + rnd(i + 3) * 520, r = 160 + rnd(i + 5) * 200;
    return <g key={i} transform={`translate(${Math.sin(t / 2000 + i) * 20} ${Math.cos(t / 2400 + i) * 14})`}>
      <circle cx={x} cy={y} r={r} fill="url(#wNube)" opacity={0.7} /><circle cx={x} cy={y} r={r} fill="url(#wNubeOn)" opacity={on * 0.8} /></g>;})}
  {/* magnetar abajo a la izquierda: estrella de neutrones girando con haces */}
  <g transform="translate(200 1520)">
    <g transform={`rotate(${t / 6})`}>
      <path d="M0 0 L-40 -700 L40 -700 Z" fill={C.cian} opacity={0.25} /><path d="M0 0 L-40 700 L40 700 Z" fill={C.cian} opacity={0.25} />
    </g>
    <Glow x={0} y={0} r={160} id="wGlowB" o={0.9} /><circle r={30} fill="#FFFFFF" />
  </g>
  {/* frente de onda del destello hacia la nube */}
  {pulso > 0 && pulso < 1 && <circle cx={200} cy={1520} r={60 + 1100 * pulso} fill="none" stroke="#DFFBFF" strokeWidth={30 * (1 - pulso) + 4} opacity={(1 - pulso) * 0.9} />}
</g>;

// Tierra vista desde el espacio con una onda que llega
export const Tierra: React.FC<{x: number; y: number; r: number; t: number; onda?: number}> = ({x, y, r, t, onda = 0}) => <g>
  <Glow x={x} y={y} r={r * 1.5} o={0.35} />
  <circle cx={x} cy={y} r={r} fill="url(#wTierra)" />
  <g opacity={0.55} transform={`translate(${(t / 60) % 80 - 40} 0)`}>
    <path d={`M${x - r * 0.5} ${y - r * 0.3} q${r * 0.3} ${-r * 0.25} ${r * 0.55} 0 t${r * 0.2} ${r * 0.4} q${-r * 0.3} ${r * 0.2} ${-r * 0.6} ${-r * 0.1} Z`} fill="#3FB37F" />
    <path d={`M${x + r * 0.15} ${y + r * 0.2} q${r * 0.25} ${-r * 0.1} ${r * 0.4} ${r * 0.15} t${-r * 0.1} ${r * 0.35} q${-r * 0.3} 0 ${-r * 0.3} ${-r * 0.5} Z`} fill="#3FB37F" />
  </g>
  <circle cx={x - r * 0.25} cy={y - r * 0.3} r={r * 0.9} fill="#FFFFFF" opacity={0.06} />
  {onda > 0 && [0, 1, 2].map(i => {const k = (t / 700 + i / 3) % 1; return <circle key={i} cx={x} cy={y} r={r + (1 - k) * 700} fill="none" stroke={C.cian} strokeWidth={8} opacity={onda * k * 0.7} />;})}
</g>;

// ---------- FONDOS temáticos por escena (regla del canal: nunca estáticos ni repetidos; Ken Burns en Lienzo) ----------
export type FondoId = 'escritorio' | 'espacio' | 'campo' | 'control' | 'pared' | 'radio' | 'particulas' | 'alarma' | 'galaxia' | 'alba' | 'nebulosa' | 'abismo';
const Nebula: React.FC<{t: number; c1: string; c2: string; seed: number; o?: number}> = ({t, c1, c2, seed, o = 0.5}) => <g>
  {Array.from({length: 9}, (_, i) => {const x = rnd(seed + i) * 1300 - 110, y = rnd(seed + i + 40) * 2100 - 90, r = 260 + rnd(seed + i + 80) * 420;
    return <circle key={i} cx={x + Math.sin(t / 3000 + i) * 30} cy={y + Math.cos(t / 3500 + i) * 24} r={r} fill={i % 2 ? c1 : c2} opacity={o * (0.12 + rnd(seed + i + 9) * 0.18)} />;})}
</g>;
export const Fondo: React.FC<{id: FondoId; t: number}> = ({id, t}) => {
  const lin = (a: string, b: string, c?: string) => <><defs><linearGradient id={'fd_' + id} x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stopColor={a} /><stop offset={c ? 0.55 : 1} stopColor={c ? b : b} />{c && <stop offset="1" stopColor={c} />}</linearGradient></defs>
    <rect x={-200} y={-200} width={1480} height={2320} fill={`url(#fd_${id})`} /></>;
  switch (id) {
    case 'escritorio': return <g>{lin('#2A1A10', '#120A06')}{Array.from({length: 22}, (_, i) => <path key={i} d={`M-200 ${-150 + i * 105} C200 ${-120 + i * 105 + Math.sin(i) * 30} 700 ${-180 + i * 105} 1300 ${-140 + i * 105}`} stroke="#3B2616" strokeWidth={10 + (i % 3) * 6} fill="none" opacity={0.6} />)}
      <circle cx={540} cy={620} r={1000} fill="url(#wLampara)" opacity={0.75} /></g>;
    case 'espacio': return <g>{lin('#03050F', '#0A0F2A')}<Nebula t={t} c1="#6B4BD6" c2="#1E3A8A" seed={3} /><Cielo t={t} n={140} giro={0.3} /></g>;
    case 'campo': return <g>{lin('#020816', '#0A2140', '#123A5E')}<Nebula t={t} c1="#00E5FF" c2="#1A6B8A" seed={11} o={0.25} />
      <circle cx={830} cy={330} r={70} fill="#E8F1FF" /><circle cx={830} cy={330} r={220} fill="url(#wGlowB)" opacity={0.35} /><Cielo t={t} n={110} giro={0.4} /></g>;
    case 'control': return <g>{lin('#061022', '#0B1830')}{Array.from({length: 60}, (_, i) => <rect key={i} x={-200} y={-200 + i * 40} width={1480} height={2} fill="#00E5FF" opacity={0.04} />)}
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={40 + (i % 8) * 140} cy={i < 20 ? 140 + Math.floor(i / 8) * 60 : 1500 + Math.floor((i - 20) / 8) * 60} r={7} fill={i % 5 ? '#00E5FF' : '#FF3B3B'} opacity={0.25 + 0.6 * Math.max(0, Math.sin(t / 300 + i * 1.7))} />)}</g>;
    case 'pared': return <g>{lin('#2B2216', '#15100A')}{Array.from({length: 14}, (_, i) => <rect key={i} x={-200 + i * 110} y={-200} width={46} height={2320} fill="#3A2E1E" opacity={0.55} />)}
      <circle cx={540} cy={700} r={900} fill="url(#wLampara)" opacity={0.7} /><rect x={-200} y={1480} width={1480} height={700} fill="#1A120B" /></g>;
    case 'radio': return <g>{lin('#24160C', '#0E0805')}{Array.from({length: 30}, (_, i) => <path key={i} d={`M${-200 + i * 52} -200 C${-180 + i * 52 + Math.sin(i * 2) * 40} 700 ${-220 + i * 52} 1300 ${-200 + i * 52} 2200`} stroke="#3A2414" strokeWidth={6 + (i % 4) * 3} fill="none" opacity={0.7} />)}
      <circle cx={540} cy={820} r={800} fill="url(#wLampara)" opacity={0.5} /></g>;
    case 'particulas': return <g>{lin('#020A14', '#06283A')}{Array.from({length: 90}, (_, i) => {const y = ((rnd(i) * 2200 - t * (0.02 + rnd(i + 3) * 0.05)) % 2200 + 2200) % 2200 - 200;
      return <circle key={i} cx={rnd(i + 50) * 1300 - 100} cy={y} r={2 + rnd(i + 7) * 5} fill="#7FF6FF" opacity={0.2 + rnd(i + 9) * 0.5} />;})}
      <circle cx={540} cy={1060} r={900} fill="url(#wGlowC)" opacity={0.18} /></g>;
    case 'alarma': return <g>{lin('#16040A', '#05030C')}<circle cx={540} cy={800} r={1100} fill="url(#wGlowR)" opacity={0.18 + 0.06 * Math.sin(t / 250)} />
      {Array.from({length: 30}, (_, i) => <rect key={i} x={-200} y={-200 + i * 80 + (t / 20) % 80} width={1480} height={3} fill="#FF3B3B" opacity={0.06} />)}</g>;
    case 'galaxia': return <g>{lin('#05040E', '#160C1E')}<ellipse cx={600} cy={760} rx={900} ry={260} transform="rotate(-35 600 760)" fill="#FFB36B" opacity={0.12} />
      <ellipse cx={600} cy={760} rx={600} ry={120} transform="rotate(-35 600 760)" fill="#FFE2B0" opacity={0.12} /><Nebula t={t} c1="#B0522E" c2="#3A1E5E" seed={21} o={0.4} /><Cielo t={t} n={260} giro={0.25} /></g>;
    case 'alba': return <g>{lin('#060C24', '#241A4A', '#5A2E5E')}<Cielo t={t} n={90} giro={0.3} />
      <ellipse cx={540} cy={1560} rx={1100} ry={160} fill="#B05A7A" opacity={0.25} /><rect x={-200} y={1380} width={1480} height={300} fill="#C9A7FF" opacity={0.06} /></g>;
    case 'nebulosa': return <g>{lin('#040318', '#120A2E')}<Nebula t={t} c1="#6B4BD6" c2="#00A6C8" seed={31} o={0.55} /><Cielo t={t} n={150} giro={0.35} /></g>;
    case 'abismo': return <g>{lin('#000000', '#0A0414')}<Nebula t={t} c1="#FF3B3B" c2="#00E5FF" seed={41} o={0.3} /><Cielo t={t} n={220} giro={0.5} /></g>;
  }
};
