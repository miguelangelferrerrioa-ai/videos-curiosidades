// PRUEBA A — Historia: «Cleopatra vivió más cerca del iPhone que de las pirámides». Un plano nuevo cada 1,8 s.
import React from 'react';
import D from './cleopatra.json';
import {Video, Lienzo, Glow, Num, tw, rnd, FONT, IO} from './motor';

const ORO = '#FFC23D', ARENA = '#D9944A', NOCHE1 = '#12324A', NOCHE2 = '#060E18', PIEL = '#B9774B';
const fondoDefs = <>
  <radialGradient id="c_bg" cx="0.5" cy="0.35" r="0.8"><stop offset="0" stopColor={NOCHE1} /><stop offset="1" stopColor={NOCHE2} /></radialGradient>
  <linearGradient id="c_pir" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#F0B062" /><stop offset="0.5" stopColor="#C98443" /><stop offset="0.5" stopColor="#8A5228" /><stop offset="1" stopColor="#5E3518" /></linearGradient>
  <linearGradient id="c_oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFE08A" /><stop offset="1" stopColor="#D9961E" /></linearGradient>
  <linearGradient id="c_pant" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#5BD6FF" /><stop offset="0.5" stopColor="#7A5CFF" /><stop offset="1" stopColor="#FF5FA2" /></linearGradient>
  <linearGradient id="c_duna" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#B87638" /><stop offset="1" stopColor="#5A3216" /></linearGradient>
</>;
const Fondo = ({ms}: {ms: number}) => <g><rect width={1080} height={1920} fill="url(#c_bg)" />
  {Array.from({length: 40}, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 9) * 1100} r={1.5 + rnd(i + 3) * 2.5} fill="#FFF3D6" opacity={0.3 + 0.5 * Math.abs(Math.sin(ms / 800 + i))} />)}</g>;

const Piramide = ({x, y, s = 1, t = 0, gastada = 0}: {x: number; y: number; s?: number; t?: number; gastada?: number}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <ellipse cx={0} cy={6} rx={380} ry={28} fill="#000" opacity={0.45} />
  <polygon points="-360,0 0,-380 360,0" fill="url(#c_pir)" />
  {Array.from({length: 9}, (_, i) => <rect key={i} x={-360 + i * 40} y={-(9 - i) * 0} width={0} height={0} />)}
  {Array.from({length: 8}, (_, i) => <line key={i} x1={-360 + i * 45} y1={-i * 47.5} x2={360 - i * 45} y2={-i * 47.5} stroke="#00000022" strokeWidth={4} />)}
  <polygon points="-30,-350 0,-380 30,-350" fill={gastada > 0.5 ? '#8A5228' : ORO} />
  {gastada > 0 && Array.from({length: 10}, (_, i) => <polygon key={'g' + i} points={`${-300 + rnd(i) * 600},${-rnd(i + 2) * 300} l18 22 l-30 4z`} fill="#3E2210" opacity={gastada} />)}
</g>;

const Cleo = ({x, y, s = 1, ms}: {x: number; y: number; s?: number; ms: number}) => {
  const parp = (ms % 3600) < 130 ? 0.15 : 1;
  return <g transform={`translate(${x} ${y + Math.sin(ms / 900) * 6}) scale(${s})`}>
    <Glow x={0} y={-40} r={260} c={ORO} o={0.35} />
    {/* tocado (pelo y franjas doradas) */}
    <path d="M-170 -200 C -190 -340 -60 -420 40 -400 C 150 -380 190 -280 170 -180 L 180 120 L -200 140Z" fill="#1A1430" />
    {Array.from({length: 6}, (_, i) => <rect key={i} x={-200} y={-120 + i * 46} width={170} height={16} rx={8} fill="url(#c_oro)" opacity={0.9} />)}
    {/* cara de perfil */}
    <path d="M40 -300 C 120 -300 150 -230 150 -170 C 150 -140 170 -120 185 -95 C 190 -85 180 -80 168 -78 C 172 -60 168 -50 160 -45 C 168 -30 160 -15 145 -10 C 140 30 110 40 70 35 L 60 90 L -40 90 L -40 -200 C -30 -270 0 -300 40 -300Z" fill={PIEL} />
    <path d="M60 -150 q 25 -14 50 0 q -25 10 -50 0Z" fill="#0E0A1C" transform={`scale(1 ${parp})`} style={{transformOrigin: '85px -150px'}} />
    <path d="M110 -150 l 40 -8" stroke="#0E0A1C" strokeWidth={6} strokeLinecap="round" />
    {/* diadema con cobra */}
    <path d="M-60 -290 Q 60 -320 160 -250 L 150 -232 Q 60 -295 -60 -268Z" fill="url(#c_oro)" />
    <path d="M150 -262 q 18 -40 -4 -60 q -16 10 -10 32 q 4 16 14 28Z" fill="url(#c_oro)" />
    {/* collar */}
    <path d="M-60 90 Q 60 150 170 100 L 175 140 Q 60 200 -70 135Z" fill="url(#c_oro)" />
    <path d="M-62 112 Q 60 172 172 120" stroke="#2FB8A8" strokeWidth={10} fill="none" />
  </g>;
};

const Movil = ({x, y, s = 1, ms, txt}: {x: number; y: number; s?: number; ms: number; txt?: string}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(ms / 1000) * 3})`}>
  <Glow x={0} y={0} r={260} c="#7A5CFF" o={0.5} />
  <rect x={-150} y={-300} width={300} height={600} rx={48} fill="#0D0F18" />
  <rect x={-132} y={-282} width={264} height={564} rx={36} fill="url(#c_pant)" />
  <rect x={-40} y={-270} width={80} height={22} rx={11} fill="#0D0F18" />
  {Array.from({length: 12}, (_, i) => <rect key={i} x={-110 + (i % 4) * 58} y={-200 + Math.floor(i / 4) * 70} width={44} height={44} rx={12} fill="#FFFFFF" opacity={0.35} />)}
  {txt && <text x={0} y={140} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={84} fill="#FFFFFF">{txt}</text>}
</g>;

const Barra = ({t, y, de, a, ancho, c, txt, at = 150}: {t: number; y: number; de: number; a: number; ancho: number; c: string; txt: string; at?: number}) => {
  const k = tw(t, at, 900);
  return <g><rect x={de} y={y} width={ancho} height={70} rx={35} fill="#FFFFFF" opacity={0.08} />
    <rect x={de} y={y} width={Math.max(70, ancho * k * a)} height={70} rx={35} fill={c} />
    <text x={de} y={y - 24} fontFamily={FONT} fontWeight={800} fontSize={52} fill="#FFFFFF">{txt}</text></g>;
};

const L = (f: (t: number, ms: number) => React.ReactNode) => (t: number, ms: number) => <Lienzo defs={fondoDefs}><Fondo ms={ms} />{f(t, ms)}</Lienzo>;
const Suelo = () => <path d="M-50 1040 Q 300 980 540 1010 Q 800 1040 1130 990 L1130 1920 L-50 1920Z" fill="url(#c_duna)" />;

const PLANOS = [
  L((t, ms) => <Cleo x={500} y={760} s={1.5} ms={ms} />),
  L((t, ms) => <Movil x={540} y={720} s={1.1} ms={ms} />),
  L((t, ms) => <><Glow x={540} y={640} r={380} c={ORO} o={0.3} /><Suelo /><Piramide x={540} y={1010} s={1.2} /></>),
  L((t, ms) => <>{['2560', '−30', '+', '2007', '='].map((n, i) => <text key={i} x={180 + rnd(i) * 700} y={420 + i * 150 + Math.sin(ms / 400 + i) * 20} fontFamily={FONT} fontWeight={900} fontSize={90 + rnd(i) * 60}
    fill={i % 2 ? ORO : '#FFFFFF'} opacity={tw(t, i * 120, 300)} textAnchor="middle">{n}</text>)}<text x={540} y={1060} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={300} fill={ORO} opacity={0.9}>?</text></>),
  L((t, ms) => <><Suelo /><g>{Array.from({length: 4}, (_, r) => Array.from({length: 4 - r}, (_, c) => {const k = tw(t, (r * 4 + c) * 90, 300);
    return <rect key={r + '-' + c} x={540 - (4 - r) * 90 + c * 180 + 10} y={1000 - (r + 1) * 150 - (1 - k) * 300} width={160} height={140} rx={10} fill={r % 2 ? '#C98443' : '#E0A35A'} opacity={k} />;}))}</g></>),
  L((t, ms) => <><Suelo /><Piramide x={540} y={1010} s={1} /><Num x={540} y={480} t={t} hasta={2560} c={ORO} size={210} /><text x={540} y={560} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={54} fill="#fff" opacity={tw(t, 400, 300)}>ANTES DE CRISTO</text></>),
  L((t, ms) => <><Cleo x={440} y={820} s={1.15} ms={ms} /><text x={860} y={420} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={180} fill={ORO} opacity={tw(t, 150, 300)}>30</text><text x={860} y={490} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={48} fill="#fff">a.C.</text></>),
  L((t, ms) => {const k = tw(t, 100, 1000, IO); return <><rect x={90} y={780} width={900 * k} height={16} rx={8} fill="#FFFFFF" opacity={0.6} />
    {[[200, '2560 a.C.', 'P'], [700, '30 a.C.', 'C']].map(([x, l], i) => <g key={i} opacity={tw(t, 300 + i * 400, 300)}><circle cx={x as number} cy={788} r={34} fill={ORO} /><text x={x as number} y={720} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={46} fill="#fff">{l}</text></g>)}
    <Piramide x={200} y={1000} s={0.35} /><Cleo x={700} y={1060} s={0.4} ms={ms} /></>;}),
  L((t, ms) => <><rect x={110} y={700} width={860} height={120} rx={60} fill="#FFFFFF" opacity={0.08} /><rect x={110} y={700} width={860 * tw(t, 100, 1200, IO)} height={120} rx={60} fill={ORO} />
    <Num x={540} y={1000} t={t} hasta={2530} c="#FFFFFF" size={220} /><text x={540} y={1080} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={54} fill={ORO}>AÑOS</text></>),
  L((t, ms) => {const k = (ms % 1800) / 1800; return <g transform={`translate(540 760) rotate(${tw(t, 1200, 400) * 180})`}><Glow x={0} y={0} r={240} c={ORO} o={0.25} />
    <path d="M-160 -300 L160 -300 L20 0 L160 300 L-160 300 L-20 0Z" fill="#FFFFFF" opacity={0.12} />
    <path d={`M${-140 + k * 120} ${-280 + k * 260} L${140 - k * 120} ${-280 + k * 260} L0 -10Z`} fill={ARENA} />
    <path d={`M${-140 * k} ${280 - k * 200} L${140 * k} ${280 - k * 200} L160 290 L-160 290Z`} fill={ARENA} />
    <rect x={-190} y={-330} width={380} height={34} rx={17} fill="url(#c_oro)" /><rect x={-190} y={296} width={380} height={34} rx={17} fill="url(#c_oro)" /></g>;}),
  L((t, ms) => {const k = tw(t, 100, 1100, IO); return <><rect x={90} y={780} width={900} height={16} rx={8} fill="#FFFFFF" opacity={0.25} /><rect x={480} y={780} width={510 * k} height={16} rx={8} fill="#7A5CFF" />
    <circle cx={480} cy={788} r={34} fill={ORO} /><circle cx={480 + 480 * k} cy={788} r={34} fill="#5BD6FF" /><Cleo x={480} y={1060} s={0.4} ms={ms} /><Movil x={480 + 480 * k} y={1080} s={0.35} ms={ms} /></>;}),
  L((t, ms) => <Movil x={540} y={760} s={1.15} ms={ms} txt="2007" />),
  L((t, ms) => <><Barra t={t} y={620} de={110} a={1} ancho={860} c={ORO} txt="Pirámide → Cleopatra" /><Barra t={t} y={860} de={110} a={0.8} ancho={860} c="#7A5CFF" txt="Cleopatra → iPhone" at={500} /></>),
  L((t, ms) => <><Num x={540} y={840} t={t} hasta={2037} c="#5BD6FF" size={260} /><text x={540} y={930} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={60} fill="#fff">AÑOS</text></>),
  L((t, ms) => <><Suelo /><Piramide x={540} y={1010} s={1.1} gastada={1} />{Array.from({length: 30}, (_, i) => <circle key={i} cx={((rnd(i) * 1300 + ms / 3) % 1300) - 100} cy={700 + rnd(i + 4) * 350} r={3 + rnd(i) * 5} fill={ARENA} opacity={0.6} />)}</>),
  L((t, ms) => <><Suelo /><Piramide x={620} y={1010} s={1.3} gastada={1} /><Cleo x={200} y={1000} s={0.42} ms={ms} /></>),
  L((t, ms) => <><Glow x={540} y={700} r={320} c="#E0453A" o={0.3} />{[-260, 0, 260].map((x, i) => <g key={i} transform={`translate(${540 + x} ${1000})`}><rect x={-60} y={-560} width={120} height={560} fill="#E8DCC4" />
    {[-36, -12, 12, 36].map(d => <rect key={d} x={d - 6} y={-540} width={12} height={520} fill="#C9B994" />)}<rect x={-90} y={-600} width={180} height={50} rx={10} fill="#F4EBD6" /><rect x={-90} y={-10} width={180} height={30} fill="#F4EBD6" /></g>)}
    <path d="M200 400 Q 540 300 880 400 L880 430 L200 430Z" fill="#F4EBD6" /></>),
  L((t, ms) => <>{[-260, 0, 260].map((x, i) => <g key={i} transform={`translate(${540 + x} ${1000}) rotate(${i === 1 ? 0 : (i - 1) * 8})`}><rect x={-60} y={-(320 + i * 90)} width={120} height={320 + i * 90} fill="#B9AC8E" /></g>)}
    <text x={540} y={480} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={150} fill={ORO} opacity={tw(t, 150, 300)}>~2.000</text><text x={540} y={550} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={50} fill="#fff">AÑOS PARA NOSOTROS</text></>),
  L((t, ms) => {const a = Math.sin(ms / 500) * 3 + tw(t, 200, 900) * 10; return <g transform="translate(540 800)"><rect x={-10} y={-20} width={20} height={380} fill="url(#c_oro)" /><rect x={-160} y={350} width={320} height={30} rx={15} fill="url(#c_oro)" />
    <g transform={`rotate(${a})`}><rect x={-400} y={-30} width={800} height={20} rx={10} fill="url(#c_oro)" />
      <g transform={`rotate(${-a}, -360, -20)`}><g transform="translate(-360 -20)"><Piramide x={0} y={0} s={0.3} /></g></g>
      <g transform={`rotate(${-a}, 360, -20)`}><g transform="translate(360 -110)"><Movil x={0} y={0} s={0.28} ms={ms} /></g></g></g></g>;}),
  L((t, ms) => <><Cleo x={420} y={800} s={1.1} ms={ms} /><g transform="translate(790 700) rotate(-12)"><Movil x={0} y={0} s={0.42} ms={ms} /></g></>),
  L((t, ms) => <Movil x={540} y={760} s={1.6} ms={ms} />),
  L((t, ms) => <><Glow x={540} y={640} r={380} c={ORO} o={0.3} /><Suelo /><Piramide x={540} y={1010} s={1.2} /></>),
];

export const PruebaCleopatra: React.FC = () => <Video datos={D as any} planos={PLANOS} acento={ORO} fondo={NOCHE2} />;
