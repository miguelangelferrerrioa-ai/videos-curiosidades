// Estilo RECORTES DE PAPEL (stop-motion): mismas piezas que la pizarra (vec/pizarra.tsx) pero como papel recortado:
// bordes irregulares, sombra de capa, textura de fibra, letras recortadas, todo entra "a saltos" (12 fps) como animación con papel.
import React from 'react';
import {interpolate} from 'remotion';
export {ROT, TINTA, ABEJA, CABEZA, TRIGO, MAIZ, ARROZ, VIENTO, ALMENDRA, MANZANA, FRESA, CEREZA, TAZA, VACA, LECHE, ALFALFA, ALGODON, CAMISETA, ARBOL, ESCALERA,
  PERSONA, ETIQUETA, FLOR, TARTA} from './pizarra';
import {ROT, TINTA} from './pizarra';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};
const paso = (t: number) => Math.floor(t / 83) * 83; // 12 fps

// fondo: cartulina kraft con fibras + definiciones de filtros de papel
export const Pizarra: React.FC<{t: number}> = ({t}) => <g>
  <defs>
    <filter id="papel" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves={2} seed={3} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={7} result="d" />
      <feDropShadow in="d" dx={6} dy={9} stdDeviation={4} floodColor="#3B2A1A" floodOpacity={0.35} />
    </filter>
    <filter id="fibra"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={3} seed={7} /><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.33  0 0 0 0 0.2  0 0 0 0.25 0" /></filter>
  </defs>
  <rect width={1080} height={1920} fill="#D9B98C" />
  <rect width={1080} height={1920} filter="url(#fibra)" />
  {Array.from({length: 7}, (_, i) => <rect key={i} x={rnd(i) * 900} y={rnd(i + 9) * 1800} width={140} height={34} fill="#F4E9D4" opacity={0.55} transform={`rotate(${rnd(i + 3) * 60 - 30} ${rnd(i) * 900} ${rnd(i + 9) * 1800})`} />)}
</g>;

// pieza de papel: entra cayendo con giro (a saltos de 12 fps) y luego "respira" un poco
const Pieza: React.FC<{t: number; at: number; seed: number; children: React.ReactNode}> = ({t, at, seed, children}) => {
  const ts = paso(t), k = interpolate(ts, [at, at + 330], [0, 1], cl);
  if (k <= 0) return null;
  const rot = (1 - k) * (rnd(seed) * 40 - 20) + Math.sin(ts / 900 + seed) * 1.2, dy = (1 - k) * -120;
  return <g transform={`translate(0 ${dy}) rotate(${rot})`} opacity={Math.min(1, k * 2)} filter="url(#papel)">{children}</g>;
};

export const Trazo: React.FC<{t: number; d: string; at: number; dur?: number; w?: number; c?: string; fill?: string}> = ({t, d, at, w = 9, c = TINTA, fill}) =>
  <Pieza t={t} at={at} seed={d.length}>{fill
    ? <><path d={d} fill="#FFFFFF" stroke="#FFFFFF" strokeWidth={14} strokeLinejoin="round" /><path d={d} fill={fill} /></>
    : <path d={d} fill="none" stroke={c === TINTA ? '#3B2A1A' : c} strokeWidth={Math.max(14, w * 1.8)} strokeLinecap="round" strokeLinejoin="round" />}</Pieza>;

export const Dibujo: React.FC<{t: number; at: number; trazos: {d: string; dur?: number; w?: number; c?: string; fill?: string}[]; x?: number; y?: number; s?: number}> =
  ({t, at, trazos, x = 0, y = 0, s = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
    {trazos.map((tr, i) => <Trazo key={i} t={t} at={at + i * 160} {...tr} />)}</g>;

// letras recortadas de revista: cada una en su papelito, con giro y color propios
export const Escrito: React.FC<{t: number; text: string; x: number; y: number; at: number; size?: number; c?: string; dur?: number; sub?: string; ancla?: 'middle' | 'start'}> =
  ({t, text, x, y, at, size = 110, c = TINTA}) => {
  const ch = Array.from(text).filter(c => c.codePointAt(0)! < 0x2000).join('').trim().split(''), w = size * 0.62, x0 = x - (ch.length * w) / 2, fondos = ['#FFFFFF', '#FFF4C2', '#FFE1EA', '#E1F0FF', '#FFFFFF'];
  return <g>{ch.map((L, i) => L === ' ' ? null : <Pieza key={i} t={t} at={at + i * 70} seed={i + text.length * 7}>
    <g transform={`translate(${x0 + i * w + w / 2} ${y}) rotate(${rnd(i + text.length) * 14 - 7})`}>
      <rect x={-w / 2 + 2} y={-size * 0.82} width={w - 4} height={size * 1.05} fill={fondos[i % 5]} />
      <text x={0} y={0} textAnchor="middle" fontFamily='"Inter Display", Inter' fontWeight={900} fontSize={size * (0.8 + rnd(i) * 0.2)} fill={c === TINTA ? '#1F1B2E' : c}>{L}</text>
    </g></Pieza>)}</g>;
};

export const Tachon: React.FC<{t: number; x: number; y: number; r: number; at: number}> = ({t, x, y, r, at}) => <g>
  <Trazo t={t} d={`M${x - r} ${y - r} L${x + r} ${y + r}`} at={at} w={18} c={ROT.rosa} />
  <Trazo t={t} d={`M${x + r} ${y - r} L${x - r} ${y + r}`} at={at + 160} w={18} c={ROT.rosa} />
</g>;

export const Flecha: React.FC<{t: number; x1: number; y1: number; x2: number; y2: number; at: number; c?: string}> = ({t, x1, y1, x2, y2, at, c = TINTA}) => {
  const a = Math.atan2(y2 - y1, x2 - x1), h = 40;
  return <g><Trazo t={t} d={`M${x1} ${y1} L${x2} ${y2}`} at={at} w={12} c={c} />
    <Trazo t={t} d={`M${x2 - h * Math.cos(a - 0.6)} ${y2 - h * Math.sin(a - 0.6)} L${x2 + 8 * Math.cos(a)} ${y2 + 8 * Math.sin(a)} L${x2 - h * Math.cos(a + 0.6)} ${y2 - h * Math.sin(a + 0.6)}Z`} at={at + 160} fill={c === TINTA ? '#3B2A1A' : c} /></g>;
};
