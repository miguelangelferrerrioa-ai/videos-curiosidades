// DEMO estilo 8 — Comida y química (vectorial apetecible + zoom microscópico). Tema: por qué explotan las palomitas. Sin voz ni música.
// Paleta cálida (dorados, rojos, cremas) sobre degradados limpios; vapor, burbujas, moléculas elásticas; zoomThrough al interior del grano.
import React from 'react';
import {AbsoluteFill, interpolate, interpolateColors, spring, useCurrentFrame} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const ORO = '#FFC23D', ROJO = '#E8403A', CREMA = '#FFF3DC';
const WS = palabras([[0, '¿Por qué *explotan* las *palomitas*?'], [5600, 'Dentro de cada grano hay una gota de *agua*.'], [9400, 'A *180* *grados* se vuelve *vapor*…'],
  [13200, '…y la presión sube a *9* *atmósferas*.'], [17400, '*¡POP!* El almidón estalla en *espuma*.'], [21400, 'Por eso *explotan*.']], 240);

const Palomita: React.FC<{x: number; y: number; s: number; r?: number; seed?: number}> = ({x, y, s, r = 0, seed = 0}) =>
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
    {[[0, 0, 34], [-26, -14, 26], [24, -18, 28], [-10, -36, 24], [18, 14, 22], [-24, 16, 20]].map(([cx, cy, rr], i) =>
      <circle key={i} cx={cx} cy={cy} r={rr * (0.9 + rnd(i + seed) * 0.2)} fill={i === 0 ? '#FFF8EA' : CREMA} />)}
    <circle cx={-6} cy={-8} r={10} fill="#FFFFFF" opacity={0.8} />
    <ellipse cx={6} cy={30} rx={14} ry={8} fill={ORO} />
  </g>;

const Grano: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M0 -40 C 30 -40 38 -5 30 20 C 22 40 -22 40 -30 20 C -38 -5 -30 -40 0 -40Z" fill="url(#c_grano)" />
  <ellipse cx={-10} cy={-14} rx={8} ry={14} fill="#FFF1B0" opacity={0.7} /><path d="M-8 30 C -4 40 4 40 8 30Z" fill="#FFF0D0" />
</g>;

// escena 1 y final: el bol
const Bol: React.FC<{ms: number; t0: number}> = ({ms, t0}) => {
  const t = ms - t0;
  return <g>
    {/* vapor */}
    {Array.from({length: 5}, (_, i) => {const p = ((ms / 2600) + i / 5) % 1, x = 380 + i * 80 + Math.sin(ms / 500 + i) * 30;
      return <path key={i} d={`M${x} ${1080 - p * 380} q 30 -40 0 -80 q -30 -40 0 -80`} stroke="#FFFFFF" strokeWidth={22} strokeLinecap="round" fill="none" opacity={0.25 * Math.sin(p * Math.PI)} filter="url(#c_blur)" />;})}
    <ellipse cx={540} cy={1500} rx={360} ry={46} fill="#7A2E10" opacity={0.25} />
    {Array.from({length: 26}, (_, i) => <Palomita key={i} x={260 + rnd(i) * 560} y={1120 + rnd(i + 30) * 120 - Math.abs(Math.sin((i / 26) * Math.PI)) * 80} s={1.2} r={rnd(i + 4) * 360} seed={i} />)}
    <path d="M200 1180 L880 1180 L800 1480 L280 1480Z" fill="url(#c_bol)" />
    {[0, 1, 2, 3, 4].map(i => <rect key={i} x={250 + i * 130} y={1180} width={65} height={300} fill="#FFFFFF" opacity={0.85} transform={`skewX(${(i - 2) * -6})`} style={{transformOrigin: `${283 + i * 130}px 1330px`}} />)}
    {/* palomitas saltando */}
    {Array.from({length: 7}, (_, i) => {const per = 1300 + rnd(i) * 900, p = ((t + rnd(i + 9) * per) % per) / per, h = 380 + rnd(i + 2) * 260;
      return <Palomita key={i} x={300 + rnd(i + 5) * 480 + (rnd(i) - 0.5) * 300 * p} y={1150 - 4 * h * p * (1 - p)} s={1.3} r={p * 540} seed={i + 40} />;})}
  </g>;
};

// interior del grano (microscópico)
const Interior: React.FC<{ms: number}> = ({ms}) => {
  const calor = tw(ms, 9400, 3500, EASE.inOut), presion = tw(ms, 13200, 3400, EASE.inOut), vel = 1 + calor * 3 + presion * 5;
  const temp = Math.round(20 + 160 * calor), atm = (1 + 8 * presion).toFixed(1);
  const grieta = tw(ms, 16200, 1000);
  const R = 400;
  return <g>
    <circle cx={540} cy={1080} r={R + 60} fill={interpolateColors(calor, [0, 1], ['#FFE6A8', '#FF7A3A'])} opacity={0.35} filter="url(#c_blur)" />
    {/* cáscara (pericarpio) */}
    <circle cx={540} cy={1080} r={R} fill="url(#c_cascara)" />
    <circle cx={540} cy={1080} r={R - 46} fill="#FFF4D2" />
    {/* gránulos de almidón */}
    {Array.from({length: 30}, (_, i) => {const a = rnd(i) * Math.PI * 2, d = rnd(i + 7) * (R - 110);
      return <ellipse key={i} cx={540 + Math.cos(a) * d} cy={1080 + Math.sin(a) * d} rx={34 + rnd(i) * 18} ry={26 + rnd(i + 1) * 14} fill="#FFE08A" opacity={0.75}
        transform={`rotate(${rnd(i + 2) * 180 + Math.sin(ms / 300 + i) * 4 * vel} ${540 + Math.cos(a) * d} ${1080 + Math.sin(a) * d})`} />;})}
    {/* moléculas de agua: rebotan elásticas, más rápido con el calor */}
    {Array.from({length: 18}, (_, i) => {const fx = Math.sin(ms / 1000 * vel * (0.8 + rnd(i)) + i * 3), fy = Math.cos(ms / 1000 * vel * (0.7 + rnd(i + 2)) + i * 5);
      const x = 540 + fx * (R - 120) * 0.8, y = 1080 + fy * (R - 120) * 0.8, vap = calor > 0.6;
      return <g key={i} transform={`translate(${x} ${y})`}>
        <circle r={vap ? 22 : 16} fill={vap ? '#FFFFFF' : '#3DA5FF'} opacity={vap ? 0.85 : 1} />
        {!vap && <><circle cx={-16} cy={-12} r={8} fill="#BFE3FF" /><circle cx={16} cy={-12} r={8} fill="#BFE3FF" /></>}
      </g>;})}
    {/* grietas */}
    {grieta > 0 && [0, 1, 2, 3].map(k => {const a = k * 1.6 + 0.4, x1 = 540 + Math.cos(a) * (R - 40), y1 = 1080 + Math.sin(a) * (R - 40);
      return <path key={k} d={`M${x1} ${y1} l ${Math.cos(a) * 30 + 14} ${Math.sin(a) * 30 - 10} l ${Math.cos(a) * 30 - 12} ${Math.sin(a) * 30 + 12}`} stroke="#FFF7D6" strokeWidth={10 * grieta} fill="none" strokeLinecap="round" />;})}
    {/* termómetro y manómetro */}
    <g fontFamily={SANS} fontWeight={900} opacity={tw(ms, 9400, 400)}>
      <rect x={80} y={1560} width={420} height={150} rx={30} fill="#FFFFFF" opacity={0.9} />
      <text x={290} y={1665} textAnchor="middle" fontSize={92} fill={interpolateColors(calor, [0, 1], ['#3DA5FF', ROJO])}>{temp} ºC</text>
    </g>
    <g fontFamily={SANS} fontWeight={900} opacity={tw(ms, 13200, 400)} transform="translate(800 1635)">
      <circle r={115} fill="#FFFFFF" opacity={0.9} />
      <path d="M-80 40 A 90 90 0 1 1 80 40" stroke="#F1D9B0" strokeWidth={14} fill="none" strokeLinecap="round" />
      <line x1={0} y1={0} x2={Math.cos(Math.PI * 0.8 + presion * Math.PI * 1.4) * 78} y2={Math.sin(Math.PI * 0.8 + presion * Math.PI * 1.4) * 78} stroke={ROJO} strokeWidth={10} strokeLinecap="round" />
      <text y={86} textAnchor="middle" fontSize={44} fill={ROJO}>{atm} atm</text>
    </g>
  </g>;
};

export const Demo7Comida: React.FC = () => {
  const ms = useMs(), f = useCurrentFrame();
  // zoomThrough: del bol a un grano (5.0–5.6 s) y estallido (17.4 s) de vuelta al bol
  const zIn = interpolate(ms, [4300, 5600], [1, 14], {...cl, easing: EASE.in});
  const dentro = ms >= 5600 && ms < 17400;
  const pop = spring({frame: f - (17400 / 1000) * 30, fps: 30, config: {damping: 9, stiffness: 120}});
  const fondo = dentro ? '#FFE7B8' : '#FFD9A8';
  return <AbsoluteFill style={{background: fondo}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="c_fondo" cx="0.5" cy="0.4"><stop offset="0" stopColor="#FFF1D6" /><stop offset="1" stopColor="#FFB86B" /></radialGradient>
        <linearGradient id="c_bol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F04A3E" /><stop offset="1" stopColor="#B82222" /></linearGradient>
        <radialGradient id="c_grano" cx="0.35" cy="0.3"><stop offset="0" stopColor="#FFD860" /><stop offset="1" stopColor="#E89A1A" /></radialGradient>
        <radialGradient id="c_cascara" cx="0.4" cy="0.35"><stop offset="0.8" stopColor="#FFB52E" /><stop offset="1" stopColor="#D9861A" /></radialGradient>
        <filter id="c_blur"><feGaussianBlur stdDeviation={10} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="url(#c_fondo)" />
      {ms < 5600 && <g transform={`translate(640 1100) scale(${zIn}) translate(-640 -1100)`}>
        <Bol ms={ms} t0={0} />
        <Grano x={640} y={1100} s={interpolate(ms, [3800, 4400], [0, 1.4], {...cl, easing: EASE.out})} />
      </g>}
      {dentro && <g transform={`translate(540 1080) scale(${interpolate(ms, [5600, 6400], [0.3, 1], {...cl, easing: EASE.out}) * (1 + (ms - 5600) / 60000) * (1 + Math.sin(ms / 40) * 0.006 * tw(ms, 13200, 4000))}) translate(-540 -1080)`}>
        <Interior ms={ms} />
      </g>}
      {ms >= 17400 && <g>
        {ms < 20800 && <g transform={`translate(540 1080) scale(${pop * 9 * interpolate(ms, [19800, 20800], [1, 0.14], {...cl, easing: EASE.inOut})})`}><Palomita x={0} y={0} s={1} seed={3} /></g>}
        {ms >= 19800 && <g opacity={tw(ms, 19800, 600)}><Bol ms={ms} t0={19800} /></g>}
        <circle cx={540} cy={1080} r={pop * 1400} fill="none" stroke="#FFFFFF" strokeWidth={40 * (1 - Math.min(1, pop))} opacity={1 - Math.min(1, pop)} />
      </g>}
    </svg>
    <AbsoluteFill style={{background: '#FFFFFF', opacity: interpolate(ms, [5300, 5600, 5900], [0, 0.7, 0], cl) + interpolate(ms, [17400, 17500, 17900], [0, 0.9, 0], cl)}} />
    <Subs ms={ms} ws={WS} top={250} clave={ROJO} color="#3A1A08" sombra="0 4px 18px rgba(255,255,255,.7)" />
    <Grain amount={0.03} />
  </AbsoluteFill>;
};
