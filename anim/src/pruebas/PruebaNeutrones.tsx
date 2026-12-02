// PRUEBA B — Espacio: «Una cucharadita de estrella de neutrones pesa más que toda la humanidad». Un plano nuevo cada 1,8 s.
import React from 'react';
import D from './neutrones.json';
import {Video, Lienzo, Glow, Num, tw, rnd, FONT, IO} from './motor';

const CIAN = '#3EE6FF', VIO = '#8A5CFF', SOL = '#FFC23D';
const defs = <>
  <radialGradient id="n_bg" cx="0.5" cy="0.4" r="0.8"><stop offset="0" stopColor="#1A1446" /><stop offset="1" stopColor="#04040E" /></radialGradient>
  <radialGradient id="n_est" cx="0.4" cy="0.35"><stop offset="0" stopColor="#FFFFFF" /><stop offset="0.35" stopColor="#B8F6FF" /><stop offset="1" stopColor="#2F8CFF" /></radialGradient>
  <radialGradient id="n_sol" cx="0.4" cy="0.35"><stop offset="0" stopColor="#FFF4C2" /><stop offset="0.6" stopColor="#FFB13D" /><stop offset="1" stopColor="#E8641E" /></radialGradient>
  <radialGradient id="n_roja" cx="0.4" cy="0.35"><stop offset="0" stopColor="#FFB38A" /><stop offset="1" stopColor="#C2301E" /></radialGradient>
  <linearGradient id="n_cuch" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#F4F6FF" /><stop offset="1" stopColor="#8C93B0" /></linearGradient>
  <radialGradient id="n_tierra" cx="0.35" cy="0.35"><stop offset="0" stopColor="#6FB6FF" /><stop offset="1" stopColor="#1B3F8C" /></radialGradient>
</>;
const Fondo = ({ms}: {ms: number}) => <g><rect width={1080} height={1920} fill="url(#n_bg)" />
  {Array.from({length: 80}, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 9) * 1920} r={1 + rnd(i + 3) * 2.5} fill="#E8ECFF" opacity={0.25 + 0.6 * Math.abs(Math.sin(ms / 900 + i))} />)}</g>;

const Estrella = ({x, y, r, ms, rayos = 0, giro = 1}: {x: number; y: number; r: number; ms: number; rayos?: number; giro?: number}) => <g transform={`translate(${x} ${y})`}>
  <Glow x={0} y={0} r={r * 2.4} c={CIAN} o={0.45} />
  {rayos > 0 && <g transform={`rotate(${(ms / 1000) * 360 * giro * 0.25 + 20})`} opacity={rayos}>
    {[-1, 1].map(k => <polygon key={k} points={`0,0 ${-r * 0.6},${k * r * 9} ${r * 0.6},${k * r * 9}`} fill={CIAN} opacity={0.35} />)}</g>}
  <circle r={r} fill="url(#n_est)" />
  <ellipse cx={-r * 0.3} cy={-r * 0.35} rx={r * 0.3} ry={r * 0.18} fill="#FFFFFF" opacity={0.6} />
</g>;

const Cuchara = ({x, y, s = 1, ms}: {x: number; y: number; s?: number; ms: number}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${-20 + Math.sin(ms / 900) * 3})`}>
  <Glow x={-40} y={0} r={200} c={CIAN} o={0.45} />
  <rect x={60} y={-22} width={460} height={44} rx={22} fill="url(#n_cuch)" />
  <ellipse cx={-40} cy={0} rx={150} ry={100} fill="url(#n_cuch)" />
  <ellipse cx={-40} cy={-6} rx={120} ry={72} fill={CIAN} />
  {Array.from({length: 10}, (_, i) => <circle key={i} cx={-40 + Math.cos(i + ms / 300) * 70 * rnd(i)} cy={-6 + Math.sin(i * 2 + ms / 260) * 40 * rnd(i + 1)} r={8} fill="#FFFFFF" opacity={0.8} />)}
</g>;

const Gente = ({ms, n = 120, y0 = 820, esc = 1}: {ms: number; n?: number; y0?: number; esc?: number}) => <g>
  {Array.from({length: n}, (_, i) => {const c = i % 12, r = Math.floor(i / 12), x = 90 + c * 82 + (r % 2) * 41, y = y0 + r * 60;
    return <g key={i} transform={`translate(${x} ${y + Math.sin(ms / 400 + i) * 3}) scale(${esc})`}><circle cy={-48} r={14} fill={['#FFB8A0', '#C98A62', '#8A5A3C'][i % 3]} />
      <rect x={-16} y={-34} width={32} height={46} rx={14} fill={['#5BD6FF', '#FF5FA2', '#FFC23D', '#8A5CFF', '#35C48A'][i % 5]} /></g>;})}
</g>;

const L = (f: (t: number, ms: number) => React.ReactNode) => (t: number, ms: number) => <Lienzo defs={defs}><Fondo ms={ms} />{f(t, ms)}</Lienzo>;
const T = ({y, txt, size = 56, c = '#fff', t, at = 200}: {y: number; txt: string; size?: number; c?: string; t: number; at?: number}) =>
  <text x={540} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={size} fill={c} opacity={tw(t, at, 250)}>{txt}</text>;

const PLANOS = [
  L((t, ms) => <Cuchara x={560} y={700} s={1.5} ms={ms} />),
  L((t, ms) => <Gente ms={ms} />),
  L((t, ms) => <Estrella x={540} y={720} r={170} ms={ms} rayos={1} />),
  L((t, ms) => <g transform="translate(540 720)"><Glow x={0} y={0} r={520} c="#FF5A3D" o={0.4} /><circle r={360 + Math.sin(ms / 200) * 8} fill="url(#n_roja)" /></g>),
  L((t, ms) => {const k = tw(t, 0, 1500); return <g transform="translate(540 720)"><Glow x={0} y={0} r={300 + k * 500} c="#FFE3A0" o={0.6 * (1 - k * 0.5)} />
    {[0, 0.15, 0.3].map(d => <circle key={d} r={Math.max(0, k - d) * 900} fill="none" stroke="#FFE3A0" strokeWidth={50 * (1 - k)} opacity={1 - k} />)}
    {Array.from({length: 40}, (_, i) => {const a = rnd(i) * 6.28, v = 200 + rnd(i + 1) * 600; return <circle key={i} cx={Math.cos(a) * v * k} cy={Math.sin(a) * v * k} r={6 + rnd(i) * 8} fill={i % 2 ? '#FFB13D' : CIAN} opacity={1 - k} />;})}
    <circle r={30} fill="url(#n_est)" opacity={k} /></g>;}),
  L((t, ms) => <><g transform="translate(540 720)"><Glow x={0} y={0} r={500} c={SOL} o={0.4} /><circle r={340} fill="url(#n_sol)" /></g><T y={1180} txt="EL SOL" size={70} c={SOL} t={t} /></>),
  L((t, ms) => {const k = tw(t, 0, 1400, IO); return <g transform="translate(540 720)"><Glow x={0} y={0} r={500 - k * 380} c={k > 0.6 ? CIAN : SOL} o={0.45} />
    <circle r={340 - k * 300} fill={k > 0.6 ? 'url(#n_est)' : 'url(#n_sol)'} /></g>;}),
  L((t, ms) => {const k = tw(t, 100, 900); return <><Estrella x={540} y={720} r={300} ms={ms} />
    <rect x={240} y={1080} width={600 * k} height={14} rx={7} fill={CIAN} /><rect x={234} y={1060} width={12} height={54} fill={CIAN} /><rect x={240 + 600 * k - 6} y={1060} width={12} height={54} fill={CIAN} opacity={k} />
    <Num x={540} y={1030} t={t} hasta={20} c="#fff" size={110} suf=" km" /></>;}),
  L((t, ms) => <><Estrella x={540} y={560} r={300} ms={ms} />
    {Array.from({length: 14}, (_, i) => {const h = 140 + rnd(i) * 360; const k = tw(t, i * 50, 400); return <rect key={i} x={70 + i * 68} y={1160 - h * k} width={60} height={Math.max(0.1, h * k)} rx={6} fill={['#2A2F5A', '#353B70', '#232850'][i % 3]} />;})}
    {Array.from({length: 40}, (_, i) => <rect key={'v' + i} x={84 + (i % 14) * 68} y={1120 - Math.floor(i / 14) * 60} width={14} height={18} fill={SOL} opacity={0.7 * tw(t, 600, 300)} />)}</>),
  L((t, ms) => <><Cuchara x={560} y={640} s={1.1} ms={ms} /><T y={1040} txt="1 CUCHARADITA" size={64} c={CIAN} t={t} /></>),
  L((t, ms) => <><Cuchara x={560} y={560} s={0.9} ms={ms} /><Num x={540} y={1000} t={t} hasta={1000000000} dur={1100} c="#fff" size={120} /><T y={1080} txt="TONELADAS" size={60} c={CIAN} t={t} at={300} /></>),
  L((t, ms) => {const a = tw(t, 200, 900) * -14 + Math.sin(ms / 400) * 1.5; return <g transform="translate(540 820)"><rect x={-10} y={0} width={20} height={300} fill="#8C93B0" /><rect x={-160} y={290} width={320} height={26} rx={13} fill="#8C93B0" />
    <g transform={`rotate(${a})`}><rect x={-420} y={-14} width={840} height={20} rx={10} fill="#C9CEE8" />
      <g transform={`translate(-340 -10) rotate(${-a})`}><Cuchara x={20} y={-90} s={0.4} ms={ms} /></g>
      <g transform={`translate(340 -10) rotate(${-a})`}><g transform="translate(-300 -260)"><Gente ms={ms} n={24} y0={120} esc={0.55} /></g></g></g></g>;}),
  L((t, ms) => <><Gente ms={ms} n={168} y0={560} /><Num x={540} y={480} t={t} hasta={8000} dur={900} c="#FF5FA2" size={150} suf=" M" /></>),
  L((t, ms) => <Estrella x={540} y={720} r={160} ms={ms} rayos={1} giro={3} />),
  L((t, ms) => <><Estrella x={540} y={620} r={130} ms={ms} rayos={1} giro={10} /><Num x={540} y={1080} t={t} hasta={700} c={CIAN} size={200} /><T y={1160} txt="VUELTAS / SEGUNDO" size={52} t={t} at={400} /></>),
  L((t, ms) => {const k = tw(t, 0, 1700, IO); return <><Estrella x={540} y={1100} r={220} ms={ms} />
    {Array.from({length: 12}, (_, i) => <rect key={i} x={480 + rnd(i) * 120} y={200 + k * 500 - rnd(i + 3) * 300} width={6} height={160} rx={3} fill="#fff" opacity={0.4} />)}
    <g transform={`translate(540 ${260 + k * 520}) rotate(${k * 200})`}><circle cy={-50} r={34} fill="#F4F6FF" /><rect x={-20} y={-58} width={40} height={22} rx={10} fill="#3A3F70" /><rect x={-34} y={-16} width={68} height={90} rx={26} fill="#F4F6FF" /></g></>;}),
  L((t, ms) => <><Num x={540} y={820} t={t} hasta={100000} dur={1000} c="#fff" size={190} /><T y={920} txt="KM POR SEGUNDO" size={60} c={CIAN} t={t} at={300} />
    {Array.from({length: 18}, (_, i) => <rect key={i} x={((rnd(i) * 1300 - ms * 3) % 1300 + 1300) % 1300 - 100} y={200 + rnd(i + 2) * 1100} width={220} height={6} rx={3} fill={CIAN} opacity={0.35} />)}</>),
  L((t, ms) => <><Estrella x={540} y={720} r={120} ms={ms} />{Array.from({length: 8}, (_, i) => {const s = 1 + i * 0.5, k = tw(t, i * 80, 400);
    return <g key={i} opacity={k * 0.7}><path d={`M540 ${720 - 120} C ${540 + 160 * s} ${720 - 300 * s} ${540 + 160 * s} ${720 + 300 * s} 540 ${720 + 120}`} fill="none" stroke={VIO} strokeWidth={6} />
      <path d={`M540 ${720 - 120} C ${540 - 160 * s} ${720 - 300 * s} ${540 - 160 * s} ${720 + 300 * s} 540 ${720 + 120}`} fill="none" stroke={VIO} strokeWidth={6} /></g>;})}</>),
  L((t, ms) => <><g transform="translate(300 700)"><circle r={110} fill="url(#n_tierra)" />{[1, 1.4].map(s => <ellipse key={s} rx={60 * s} ry={150 * s} fill="none" stroke="#6FB6FF" strokeWidth={3} opacity={0.4} />)}</g>
    <g transform="translate(800 700)"><Estrella x={0} y={0} r={70} ms={ms} />{[2, 3, 4, 5].map(s => <ellipse key={s} rx={60 * s} ry={150 * s} fill="none" stroke={VIO} strokeWidth={6} opacity={0.6} />)}</g>
    <T y={1120} txt="×1.000.000.000.000" size={84} c={VIO} t={t} /></>),
  L((t, ms) => <Cuchara x={560} y={700} s={1.5} ms={ms} />),
  L((t, ms) => <Gente ms={ms} n={168} y0={420} />),
  L((t, ms) => <Estrella x={540} y={720} r={170} ms={ms} rayos={1} />),
];

export const PruebaNeutrones: React.FC = () => <Video datos={D as any} planos={PLANOS} acento={CIAN} fondo="#04040E" />;
