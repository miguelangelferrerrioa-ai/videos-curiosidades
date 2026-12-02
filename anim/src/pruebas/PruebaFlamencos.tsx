// PRUEBA C — Animales: «Los flamencos no nacen rosas». Un plano nuevo cada 1,8 s.
import React from 'react';
import {interpolateColors} from 'remotion';
import D from './flamencos.json';
import {Video, Lienzo, Glow, tw, rnd, FONT, IO} from './motor';

const ROSA = '#FF5FA2', NAR = '#FF8A3D';
const defs = <>
  <radialGradient id="f_bg" cx="0.5" cy="0.4" r="0.85"><stop offset="0" stopColor="#123E4A" /><stop offset="1" stopColor="#04141A" /></radialGradient>
  <linearGradient id="f_agua" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1C6E7A" /><stop offset="1" stopColor="#06262E" /></linearGradient>
  <linearGradient id="f_zan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#FFA24A" /><stop offset="1" stopColor="#E8641E" /></linearGradient>
  <radialGradient id="f_hig" cx="0.4" cy="0.35"><stop offset="0" stopColor="#E0566A" /><stop offset="1" stopColor="#8A1F3A" /></radialGradient>
</>;
const Fondo = ({ms}: {ms: number}) => <g><rect width={1080} height={1920} fill="url(#f_bg)" />
  {Array.from({length: 20}, (_, i) => <circle key={i} cx={rnd(i) * 1080 + Math.sin(ms / 1500 + i) * 20} cy={(rnd(i + 4) * 1920 - ms / 30) % 1920 + 1920 * (rnd(i + 4) * 1920 - ms / 30 < 0 ? 1 : 0)} r={3 + rnd(i) * 6} fill="#8FE3E0" opacity={0.15} />)}</g>;
const Agua = ({y = 1080, ms}: {y?: number; ms: number}) => <path d={`M-50 ${y} ${Array.from({length: 12}, (_, i) => `Q${i * 100 + 50} ${y - 14 + Math.sin(ms / 400 + i) * 8} ${i * 100 + 100} ${y}`).join(' ')} L1130 1920 L-50 1920Z`} fill="url(#f_agua)" />;

// flamenco vectorial (color = rosa→blanco); pata doblada, cuello en S que respira
const Flamenco = ({x, y, s = 1, ms, c = ROSA, cabeza = 0, flip = 1}: {x: number; y: number; s?: number; ms: number; c?: string; cabeza?: number; flip?: number}) => {
  const b = Math.sin(ms / 700) * 6, osc = interpolateColors(0.35, [0, 1], [c, '#3A1020']);
  const hx = 70 + cabeza * 170, hy = -330 + cabeza * 560;
  return <g transform={`translate(${x} ${y}) scale(${s * flip} ${s})`}>
    <ellipse cx={0} cy={430} rx={120} ry={16} fill="#000" opacity={0.35} />
    <rect x={-6} y={60} width={12} height={370} rx={6} fill={c} />
    <path d="M10 60 L40 220 L-40 230" stroke={c} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <path d={cabeza > 0.5 ? `M60 -20 C 200 -160 260 -40 ${hx} ${hy + b}` : `M60 -20 C 40 -140 -40 -180 0 -260 C 30 -320 ${hx - 40} ${hy - 30} ${hx} ${hy + b}`} stroke={c} strokeWidth={34} fill="none" strokeLinecap="round" />
    <ellipse cx={-10} cy={10} rx={150} ry={90} fill={c} transform="rotate(-12)" />
    <path d="M-150 20 C -120 -40 -40 -60 40 -30 C -20 -10 -80 30 -150 20Z" fill={osc} opacity={0.5} />
    <g transform={`translate(${hx} ${hy + b}) rotate(${cabeza * 150})`}>
      <circle r={30} fill={c} /><circle cx={8} cy={-6} r={6} fill="#1A0A14" />
      <path d="M20 -10 L70 0 Q78 20 60 40 L50 30 Q60 15 22 10Z" fill="#F4E9E4" /><path d="M55 5 L72 2 Q78 22 60 40 L52 30Z" fill="#2A1A24" />
    </g>
  </g>;
};
const Pollito = ({x, y, s = 1, ms}: {x: number; y: number; s?: number; ms: number}) => <g transform={`translate(${x} ${y + Math.sin(ms / 300) * 6}) scale(${s})`}>
  <ellipse cx={0} cy={200} rx={110} ry={14} fill="#000" opacity={0.35} />
  {[-30, 30].map(d => <rect key={d} x={d - 5} y={110} width={10} height={90} rx={5} fill="#8A8A8A" />)}
  <ellipse cx={0} cy={40} rx={120} ry={100} fill="#B9B9C2" /><circle cx={70} cy={-70} r={60} fill="#C9C9D2" />
  {Array.from({length: 14}, (_, i) => <circle key={i} cx={-100 + rnd(i) * 200} cy={-20 + rnd(i + 1) * 120} r={18} fill="#D4D4DC" opacity={0.7} />)}
  <circle cx={90} cy={-80} r={9} fill="#1A0A14" /><path d="M120 -70 L160 -60 L125 -48Z" fill="#3A3A42" />
</g>;
const Gamba = ({x, y, s = 1, ms, r = 0}: {x: number; y: number; s?: number; ms: number; r?: number}) => <g transform={`translate(${x} ${y}) rotate(${r + Math.sin(ms / 300 + x) * 8}) scale(${s})`}>
  {Array.from({length: 6}, (_, i) => <ellipse key={i} cx={-i * 26} cy={Math.sin(i * 0.6) * 18} rx={26 - i * 2} ry={30 - i * 3} fill={i % 2 ? '#FF7A8A' : '#FF9AA2'} />)}
  <path d="M-150 0 L-190 -26 L-190 26Z" fill="#FF7A8A" /><circle cx={14} cy={-10} r={5} fill="#1A0A14" />
  <path d="M20 -10 Q 90 -60 140 -20" stroke="#FFB0B8" strokeWidth={4} fill="none" />
</g>;
const Molecula = ({t, ms}: {t: number; ms: number}) => {const k = tw(t, 0, 1200, IO), n = 18, pts = Array.from({length: n}, (_, i) => [140 + i * 44, 700 + (i % 2 ? -26 : 26)]);
  return <g><Glow x={540} y={700} r={360} c={NAR} o={0.35} />
    {pts.slice(0, Math.ceil(n * k)).map(([x, y], i) => i > 0 && <line key={i} x1={pts[i - 1][0]} y1={pts[i - 1][1]} x2={x} y2={y} stroke={NAR} strokeWidth={10} strokeLinecap="round" />)}
    {pts.slice(0, Math.ceil(n * k)).map(([x, y], i) => <circle key={'c' + i} cx={x} cy={y + Math.sin(ms / 300 + i) * 4} r={14} fill={i % 3 ? '#FFC27A' : NAR} />)}
    {[[100, 700], [980, 700]].map(([x, y], i) => <polygon key={i} points={Array.from({length: 6}, (_, j) => `${x + Math.cos(j * 1.047) * 60},${y + Math.sin(j * 1.047) * 60}`).join(' ')} fill={NAR} opacity={k} />)}</g>;};
const Zanahoria = ({x, y, s = 1, ms}: {x: number; y: number; s?: number; ms: number}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${20 + Math.sin(ms / 700) * 4})`}>
  <Glow x={0} y={0} r={240} c={NAR} o={0.35} /><path d="M-70 -200 Q 0 -230 70 -200 L 10 280 Q 0 300 -10 280Z" fill="url(#f_zan)" />
  {[-140, -60, 20, 100].map(yy => <rect key={yy} x={-50 + (yy + 140) * 0.1} y={yy} width={40 - (yy + 140) * 0.08} height={8} rx={4} fill="#C2501A" />)}
  {[-30, 0, 30].map(d => <path key={d} d={`M${d} -210 Q ${d * 2} -320 ${d * 3} -360`} stroke="#35C48A" strokeWidth={22} strokeLinecap="round" fill="none" />)}</g>;
const Pluma = ({x, y, s = 1, c}: {x: number; y: number; s?: number; c: string}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(-25)`}>
  <path d="M0 -320 C 120 -200 120 100 0 320 C -120 100 -120 -200 0 -320Z" fill={c} /><rect x={-4} y={-300} width={8} height={680} rx={4} fill="#FFE6EF" opacity={0.8} />
  {Array.from({length: 8}, (_, i) => <path key={i} d={`M0 ${-220 + i * 60} L ${i % 2 ? 70 : -70} ${-190 + i * 60}`} stroke="#00000022" strokeWidth={6} />)}</g>;

const L = (f: (t: number, ms: number) => React.ReactNode) => (t: number, ms: number) => <Lienzo defs={defs}><Fondo ms={ms} />{f(t, ms)}</Lienzo>;
const T = ({y, txt, size = 60, c = '#fff', t, at = 200}: {y: number; txt: string; size?: number; c?: string; t: number; at?: number}) =>
  <text x={540} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={size} fill={c} opacity={tw(t, at, 250)}>{txt}</text>;
const blanco = (t: number) => interpolateColors(tw(t, 100, 1400, IO), [0, 1], [ROSA, '#F4EEF2']);

const PLANOS = [
  L((t, ms) => <><Glow x={540} y={640} r={360} c={ROSA} o={0.35} /><Agua ms={ms} /><Flamenco x={520} y={640} s={1.1} ms={ms} /></>),
  L((t, ms) => <><Agua ms={ms} /><Pollito x={540} y={880} s={1.4} ms={ms} /></>),
  L((t, ms) => <><Glow x={540} y={700} r={360} c="#B9B9C2" o={0.25} /><Pollito x={500} y={760} s={2.4} ms={ms} /><T y={300} txt="GRIS" size={150} c="#D4D4DC" t={t} /></>),
  L((t, ms) => <><Agua y={900} ms={ms} /><Flamenco x={480} y={560} s={1.1} ms={ms} cabeza={1} /></>),
  L((t, ms) => <><rect width={1080} height={1920} fill="url(#f_agua)" />{Array.from({length: 40}, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={(rnd(i + 2) * 1600 + ms / 6) % 1600 + 100} r={6 + rnd(i) * 10} fill={i % 3 ? '#35C48A' : '#9AE07A'} opacity={0.7} />)}
    <Gamba x={360} y={600} ms={ms} /><Gamba x={720} y={900} s={0.8} ms={ms} r={160} /></>),
  L((t, ms) => <><Glow x={540} y={700} r={380} c={ROSA} o={0.4} /><Gamba x={600} y={700} s={2.6} ms={ms} /></>),
  L((t, ms) => <><Molecula t={t} ms={ms} /><T y={1000} txt="CAROTENOIDES" size={84} c={NAR} t={t} at={600} /></>),
  L((t, ms) => <Zanahoria x={540} y={760} s={1.4} ms={ms} />),
  L((t, ms) => {const k = tw(t, 100, 1300, IO); return <><Zanahoria x={220} y={760} s={0.6} ms={ms} /><Pluma x={850} y={760} s={0.8} c={interpolateColors(k, [0, 1], ['#E8E0E4', ROSA])} />
    {Array.from({length: 10}, (_, i) => {const p = Math.min(1, Math.max(0, k * 1.4 - i * 0.04)); return <circle key={i} cx={260 + p * 560} cy={760 - Math.sin(p * Math.PI) * 220 + i * 8} r={14} fill={NAR} opacity={p > 0 && p < 1 ? 1 : 0} />;})}</>;}),
  L((t, ms) => <><Flamenco x={540} y={620} s={1.1} ms={ms} c="#5A3A4A" /><g transform={`translate(520 640) scale(${1 + Math.sin(ms / 250) * 0.04})`}><Glow x={0} y={0} r={150} c="#FF5A6A" o={0.6} /><ellipse rx={80} ry={56} fill="url(#f_hig)" /></g>
    <T y={340} txt="HÍGADO" size={110} c={ROSA} t={t} /></>),
  L((t, ms) => {const k = tw(t, 0, 1500, IO); return <><Flamenco x={540} y={620} s={1.1} ms={ms} c={interpolateColors(k, [0, 1], ['#5A3A4A', ROSA])} />
    {Array.from({length: 14}, (_, i) => {const a = rnd(i) * 6.28, p = ((ms / 900) + rnd(i)) % 1; return <circle key={i} cx={520 + Math.cos(a) * p * 260} cy={640 + Math.sin(a) * p * 200} r={10} fill={NAR} opacity={1 - p} />;})}</>;}),
  L((t, ms) => <><Glow x={540} y={760} r={380} c={ROSA} o={0.35} /><Pluma x={540} y={760} s={1.6} c={interpolateColors(tw(t, 0, 1200, IO), [0, 1], ['#F4EEF2', ROSA])} /></>),
  L((t, ms) => <><Agua ms={ms} /><Flamenco x={520} y={640} s={1.1} ms={ms} c={blanco(t)} /></>),
  L((t, ms) => <><Agua ms={ms} /><Flamenco x={520} y={680} s={1.05} ms={ms} c="#F4EEF2" cabeza={0.3} /><T y={300} txt="BLANCO" size={150} c="#F4EEF2" t={t} /></>),
  L((t, ms) => <><g transform="translate(540 900)"><Glow x={0} y={-80} r={300} c={ROSA} o={0.35} /><path d="M-300 -60 L300 -60 Q 280 180 0 200 Q -280 180 -300 -60Z" fill="#3C8C9A" />
    <ellipse cx={0} cy={-60} rx={300} ry={60} fill="#2C6A76" />{Array.from({length: 24}, (_, i) => <circle key={i} cx={-240 + rnd(i) * 480} cy={-70 + rnd(i + 3) * 30 - tw(t, i * 40, 300) * 10} r={16} fill={i % 2 ? ROSA : NAR} opacity={tw(t, i * 40, 200)} />)}</g></>),
  L((t, ms) => <><Agua ms={ms} /><Flamenco x={520} y={640} s={1.1} ms={ms} c={interpolateColors(tw(t, 100, 1400, IO), [0, 1], ['#F4EEF2', ROSA])} /></>),
  L((t, ms) => {const k = tw(t, 100, 1200, IO); return <><rect x={110} y={760} width={860} height={90} rx={45} fill="url(#f_grad)" />
    <defs><linearGradient id="f_grad" x1="0" x2="1"><stop offset="0" stopColor="#F4EEF2" /><stop offset="1" stopColor="#FF2F86" /></linearGradient></defs>
    <circle cx={110 + 860 * k} cy={805} r={70} fill="#fff" /><circle cx={110 + 860 * k} cy={805} r={54} fill={interpolateColors(k, [0, 1], ['#F4EEF2', '#FF2F86'])} />
    <T y={680} txt="MÁS SANO" size={90} c={ROSA} t={t} at={600} /></>;}),
  L((t, ms) => <><Agua ms={ms} /><Flamenco x={330} y={640} s={0.9} ms={ms} c="#FF2F86" /><Flamenco x={750} y={640} s={0.9} ms={ms} c={ROSA} flip={-1} />
    <g transform={`translate(540 ${360 - tw(t, 200, 900) * 60}) scale(${tw(t, 200, 500)})`}><path d="M0 40 C -80 -20 -60 -90 0 -50 C 60 -90 80 -20 0 40Z" fill={ROSA} /></g></>),
  L((t, ms) => <><Agua ms={ms} />{Array.from({length: 7}, (_, i) => <Flamenco key={i} x={120 + i * 140} y={640 + (i % 2) * 60} s={0.45 + (i % 2) * 0.1} ms={ms + i * 300} c={['#FF2F86', ROSA, '#FF7AB5'][i % 3]} flip={i % 2 ? -1 : 1} />)}</>),
  L((t, ms) => <><Glow x={540} y={640} r={380} c={ROSA} o={0.4} /><Flamenco x={420} y={620} s={1} ms={ms} /><Gamba x={850} y={540} s={1.1} ms={ms} r={180} /></>),
  L((t, ms) => <><Agua y={900} ms={ms} /><Flamenco x={480} y={560} s={1.1} ms={ms} cabeza={1} /><Gamba x={720} y={1060} s={0.7} ms={ms} /></>),
  L((t, ms) => <><Glow x={540} y={640} r={360} c={ROSA} o={0.35} /><Agua ms={ms} /><Flamenco x={520} y={640} s={1.1} ms={ms} /></>),
];

export const PruebaFlamencos: React.FC = () => <Video datos={D as any} planos={PLANOS} acento={ROSA} fondo="#04141A" />;
