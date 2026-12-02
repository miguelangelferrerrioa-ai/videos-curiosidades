// DEMO estilo 5 — Animales y naturaleza (flat orgánico). Tema: el pulpo tiene tres corazones y sangre azul. Sin voz ni música.
// Fondo marino que respira (rayos de luz, burbujas, algas), pulpo en bucle natural (tentáculos, parpadeo, respiración), grano suave.
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const WS = palabras([[0, 'El *pulpo* tiene *tres* *corazones*.'], [5600, 'Dos bombean a las *branquias*…'], [8600, '…y uno, al *resto* del *cuerpo*.'],
  [12600, 'Su sangre es *azul*: lleva *cobre*, no hierro.'], [18000, 'Y al nadar, su corazón principal se *para*.'], [22200, 'Tres *corazones*.']]);

// tentáculo afilado: polígono alrededor de una curva que ondula
const tentaculo = (bx: number, by: number, ang: number, len: number, ms: number, i: number, w0 = 34) => {
  const n = 18, izq: string[] = [], der: string[] = [];
  let x = bx, y = by, a = ang;
  for (let k = 0; k <= n; k++) {
    const f = k / n, w = w0 * (1 - f * 0.92);
    a = ang + Math.sin(ms / 650 + i * 1.7 - f * 3) * 0.9 * f;
    const nx = Math.cos(a + Math.PI / 2), ny = Math.sin(a + Math.PI / 2);
    izq.push(`${x + nx * w / 2},${y + ny * w / 2}`); der.unshift(`${x - nx * w / 2},${y - ny * w / 2}`);
    x += Math.cos(a) * len / n; y += Math.sin(a) * len / n;
  }
  return izq.concat(der).join(' ');
};

const Pulpo: React.FC<{ms: number; x: number; y: number; s?: number; rayos?: number; nadar?: number}> = ({ms, x, y, s = 1, rayos = 0, nadar = 0}) => {
  const resp = 1 + Math.sin(ms / 700) * 0.04, parp = (ms % 3800) < 140 ? 0.1 : 1;
  const latido = (fase: number, rit = 520) => 1 + Math.max(0, Math.sin((ms + fase) / rit * Math.PI)) ** 6 * 0.35;
  const paro = interpolate(ms, [18800, 19300], [1, 0], cl) + interpolate(ms, [21800, 22300], [0, 1], cl);
  return <g transform={`translate(${x} ${y + Math.sin(ms / 900) * 20}) scale(${s})`}>
    <ellipse cx={0} cy={520} rx={260} ry={40} fill="#03222E" opacity={0.35} />
    {Array.from({length: 8}, (_, i) => {const ang = Math.PI / 2 + (i - 3.5) * 0.28 * (1 - nadar * 0.6);
      return <polygon key={i} points={tentaculo((i - 3.5) * 26, 90, ang, 360 + (i % 3) * 40 + nadar * 80, ms, i)} fill={i % 2 ? '#E0567A' : '#EC6B8A'} />;})}
    {/* manto */}
    <g transform={`scale(${resp} ${1 / resp})`}>
      <path d="M-150 60 C-170 -160 -90 -290 0 -290 C 90 -290 170 -160 150 60 C 90 120 -90 120 -150 60Z" fill="url(#a_manto)" />
      <path d="M-60 -230 C-20 -260 40 -250 70 -210" stroke="#FFB0C4" strokeWidth={18} strokeLinecap="round" fill="none" opacity={0.45} />
      {Array.from({length: 9}, (_, i) => <circle key={i} cx={-90 + rnd(i) * 180} cy={-200 + rnd(i + 4) * 220} r={6 + rnd(i + 2) * 8} fill="#B93A60" opacity={0.5 * (1 - rayos)} />)}
      {/* corazones (rayos X) */}
      <g opacity={rayos}>
        <path d="M-150 60 C-170 -160 -90 -290 0 -290 C 90 -290 170 -160 150 60 C 90 120 -90 120 -150 60Z" fill="#1A0F3A" opacity={0.55} />
        <path d="M0 -170 C -50 -150 -70 -120 -80 -90 M0 -170 C 50 -150 70 -120 80 -90 M-80 -90 L-110 60 M80 -90 L110 60" stroke="#4FA3FF" strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.8}
          strokeDasharray="22 16" strokeDashoffset={-ms / 15} />
        {[[-80, -90, 0], [80, -90, 260]].map(([hx, hy, ph], i) => <g key={i} transform={`translate(${hx} ${hy}) scale(${latido(ph)})`}><circle r={30} fill="#FF4F7B" /><circle r={30} fill="#FFD0DC" opacity={0.25} /></g>)}
        <g transform={`translate(0 -170) scale(${paro > 0.5 ? latido(130, 600) : 1})`}><circle r={44} fill={paro > 0.5 ? '#FF4F7B' : '#6B5A7A'} /><circle r={44} fill="#FFD0DC" opacity={0.2} /></g>
      </g>
    </g>
    {/* ojos */}
    {[-1, 1].map(k => <g key={k} transform={`translate(${k * 78} 10)`}>
      <ellipse rx={36} ry={36 * parp} fill="#FFF4E0" /><ellipse cx={k * 4} rx={20} ry={11 * parp} fill="#2A1730" /></g>)}
  </g>;
};

export const Demo4Animales: React.FC = () => {
  const ms = useMs(), rayos = interpolate(ms, [5400, 6000, 17600, 18200], [0, 1, 1, 1], cl) * interpolate(ms, [22000, 22600], [1, 0], cl);
  const zoom = interpolate(ms, [0, 5400, 6200, 12000, 12800, 17800, 24000], [1, 1.08, 1.45, 1.5, 1.2, 1.25, 1.05], {...cl, easing: EASE.inOut});
  const nadar = interpolate(ms, [19000, 19600, 21000, 21800], [0, 1, 1, 0], cl), subeY = interpolate(ms, [19000, 21400, 22600], [0, -260, 0], {...cl, easing: EASE.inOut});
  const sangre = tw(ms, 12400, 600) * interpolate(ms, [17600, 18200], [1, 0], cl);
  return <AbsoluteFill style={{background: '#04364A'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <linearGradient id="a_agua" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1FA2B8" /><stop offset="0.55" stopColor="#0A5A75" /><stop offset="1" stopColor="#032838" /></linearGradient>
        <radialGradient id="a_manto" cx="0.4" cy="0.3"><stop offset="0" stopColor="#FF8FA8" /><stop offset="1" stopColor="#C83E66" /></radialGradient>
        <linearGradient id="a_rayo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#E9FFF8" stopOpacity={0.35} /><stop offset="1" stopColor="#E9FFF8" stopOpacity={0} /></linearGradient>
        <filter id="a_blur"><feGaussianBlur stdDeviation={10} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="url(#a_agua)" />
      {/* rayos de luz filtrada */}
      {Array.from({length: 6}, (_, i) => {const x = 80 + i * 190 + Math.sin(ms / 2200 + i) * 40;
        return <polygon key={i} points={`${x},-50 ${x + 70},-50 ${x + 260},1500 ${x + 80},1500`} fill="url(#a_rayo)" opacity={0.5 + 0.5 * Math.sin(ms / 1300 + i * 2)} filter="url(#a_blur)" />;})}
      <g transform={`translate(540 1100) scale(${zoom}) translate(-540 -1100)`}>
        {/* fondo: rocas y algas que se mecen */}
        <path d="M-50 1700 Q200 1560 420 1640 Q640 1700 820 1600 Q1000 1540 1130 1620 L1130 2000 L-50 2000Z" fill="#06303F" />
        {Array.from({length: 9}, (_, i) => {const bx = 40 + i * 125, h = 260 + rnd(i) * 220, sw = Math.sin(ms / 1100 + i) * 50;
          return <path key={i} d={`M${bx - 14} 1700 Q${bx + sw} ${1700 - h / 2} ${bx + sw * 1.6} ${1700 - h} Q${bx + sw + 14} ${1700 - h / 2} ${bx + 14} 1700Z`} fill={i % 2 ? '#1E8A5C' : '#2FAE6E'} opacity={0.9} />;})}
        <Pulpo ms={ms} x={540} y={1080 + subeY} rayos={rayos} nadar={nadar} />
        {/* sangre azul por un vaso */}
        {sangre > 0 && <g opacity={sangre}>
          <path d="M540 920 C 700 900 820 820 860 700" stroke="#2D6BFF" strokeWidth={26} fill="none" strokeLinecap="round" opacity={0.4} />
          {Array.from({length: 7}, (_, i) => {const f = ((ms / 1400) + i / 7) % 1, bx = 540 + (860 - 540) * f + Math.sin(f * 3) * 60, by = 920 - 220 * f * f;
            return <circle key={i} cx={bx} cy={by} r={12} fill="#58A8FF" />;})}
          <g transform="translate(880 640)"><circle r={60} fill="#2D6BFF" /><text y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill="#fff">Cu</text></g>
        </g>}
      </g>
      {/* etiquetas de los corazones */}
      <g fontFamily={SANS} fontWeight={800} fill="#fff" opacity={tw(ms, 6200, 400) * interpolate(ms, [12200, 12600], [1, 0], cl)}>
        <text x={90} y={1380} fontSize={60}>2 × branquias</text>
        <text x={600} y={760} fontSize={60} opacity={tw(ms, 9000, 400)}>1 × cuerpo</text>
      </g>
      {/* burbujas */}
      {Array.from({length: 24}, (_, i) => {const p = ((ms / (5000 + rnd(i) * 4000)) + rnd(i + 3)) % 1;
        return <circle key={i} cx={rnd(i + 8) * 1080 + Math.sin(ms / 500 + i) * 14} cy={1900 - p * 2000} r={5 + rnd(i + 1) * 12} fill="none" stroke="#C8F6FF" strokeWidth={3} opacity={0.5 * (1 - p)} />;})}
    </svg>
    <Subs ms={ms} ws={WS} top={240} clave="#7CF2C8" />
    <Grain amount={0.06} />
  </AbsoluteFill>;
};
