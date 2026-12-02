// DEMO estilo 1 — Historia / misterios (documental Vox). Sin voz ni música: solo para ver el estilo.
// Tema de muestra: Tsutomu Yamaguchi, el hombre que sobrevivió a Hiroshima y Nagasaki.
// Recortes de periódico con textura, mapa oscuro con ruta luminosa, línea de tiempo, luz cálida de lámpara, cámara siempre moviéndose.
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame} from 'remotion';
import {useMs, EASE, Grain, Vignette} from '../lib/motion';
import J from './japon.json';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const SEPIA = '#2A1E14', NOCHE = '#0B1226', PAPEL = '#E9DCC0', AMAR = '#FFC83D', LAMP = '#FFB85C';
const SERIF = 'Georgia, "DejaVu Serif", serif', SANS = '"Inter Display", Inter, sans-serif';
const tw = (ms: number, a: number, d: number) => interpolate(ms, [a, a + d], [0, 1], {...cl, easing: EASE.out});

// subtítulos: palabras sueltas con tiempo (ms); clave en amarillo
const SUBS: [number, string, boolean?][] = [
  [0, 'Este'], [250, 'hombre'], [550, 'sobrevivió'], [1100, 'a'], [1250, 'DOS', true], [1600, 'bombas', true], [2000, 'atómicas.', true],
  [5200, '6'], [5400, 'de'], [5550, 'agosto,'], [5900, '1945:'], [6500, 'HIROSHIMA.', true],
  [8600, 'Herido,'], [9100, 'vuelve'], [9400, 'a'], [9550, 'casa…'], [10400, 'a'], [10600, 'NAGASAKI.', true],
  [13400, 'Tres'], [13700, 'días'], [14000, 'después,'], [14600, 'la'], [14800, 'SEGUNDA', true], [15300, 'bomba.', true],
  [20200, 'Y'], [20400, 'vivió'], [20700, 'hasta'], [21000, 'los'], [21300, '93', true], [21700, 'años.', true],
];
const Subs: React.FC<{ms: number}> = ({ms}) => {
  const said = SUBS.filter(s => s[0] <= ms);
  if (!said.length) return null;
  // grupos de 3 palabras
  const n = said.length - 1, g0 = n - (n % 3), grupo = SUBS.slice(g0, g0 + 3).filter(s => s[0] <= ms);
  if (ms - said[n][0] > 1800) return null;
  return <div style={{position: 'absolute', top: 250, left: 60, right: 60, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 92, lineHeight: 1.05, letterSpacing: -2}}>
    {grupo.map(([t, w, k], i) => {const p = tw(ms, t, 180);
      return <span key={i} style={{display: 'inline-block', margin: '0 .16em', color: k ? AMAR : '#FFFFFF', transform: `translateY(${(1 - p) * 30}px) scale(${k ? 1 + 0.15 * (1 - p) : 1})`,
        opacity: p, textShadow: k ? `0 0 40px ${AMAR}88, 0 6px 18px #000` : '0 6px 18px #000'}}>{w}</span>;})}
  </div>;
};

// recorte de periódico (papel texturizado, bordes rasgados, columnas de texto falso)
const Recorte: React.FC<{x: number; y: number; w: number; h: number; rot: number; titular: string; fecha: string; ms: number; at: number; foto?: boolean}> =
  ({x, y, w, h, rot, titular, fecha, ms, at, foto}) => {
  const f = useCurrentFrame(), p = spring({frame: f - (at / 1000) * 30, fps: 30, config: {damping: 16, stiffness: 120}});
  if (p <= 0.001) return null;
  const rasgo = Array.from({length: 18}, (_, i) => `${(i / 17) * w},${h + (i % 2 ? 8 : -6)}`).join(' ');
  return <g transform={`translate(${x} ${y + (1 - p) * 160}) rotate(${rot + (1 - p) * 8})`} opacity={Math.min(1, p * 2)}>
    <polygon points={`0,0 ${w},0 ${rasgo.split(' ').reverse().join(' ')}`} fill="#000" opacity={0.45} transform="translate(14 20)" filter="url(#blur8)" />
    <polygon points={`0,0 ${w},0 ${rasgo.split(' ').reverse().join(' ')}`} fill={PAPEL} filter="url(#viejo)" />
    <text x={24} y={44} fontFamily={SERIF} fontSize={22} fill="#5A4630" letterSpacing={4}>{fecha}</text>
    <line x1={24} x2={w - 24} y1={60} y2={60} stroke="#5A4630" strokeWidth={2} />
    <text x={w / 2} y={132} textAnchor="middle" fontFamily={SERIF} fontWeight={700} fontSize={Math.min(64, (w - 40) / (titular.length * 0.72))} fill="#1C140C">{titular}</text>
    {foto && <g transform={`translate(24 165)`}>
      <rect width={w * 0.42} height={h - 210} fill="#3A2C1E" />
      {/* silueta del hombre (retrato de la época) */}
      <circle cx={w * 0.21} cy={(h - 210) * 0.38} r={w * 0.08} fill="#1A120B" />
      <path d={`M${w * 0.05} ${h - 210} Q${w * 0.21} ${(h - 210) * 0.45} ${w * 0.37} ${h - 210}Z`} fill="#1A120B" />
    </g>}
    {Array.from({length: 9}, (_, i) => <rect key={i} x={foto ? w * 0.48 + 10 : 24} y={180 + i * 30} width={(foto ? w * 0.48 - 34 : w - 48) * (0.7 + ((i * 37) % 30) / 100)} height={10} fill="#7A6548" opacity={0.55} />)}
  </g>;
};

// ESCENA 1 (0–5 s): mesa con recortes bajo luz de lámpara
const Mesa: React.FC<{ms: number}> = ({ms}) => {
  const z = 1.05 + ms / 60000, px = -ms / 120;
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect width={1080} height={1920} fill={SEPIA} />
    <g transform={`translate(${540 + px} 1000) scale(${z}) translate(-540 -1000)`}>
      <Recorte ms={ms} at={-500} x={70} y={560} w={620} h={520} rot={-5} fecha="7 DE AGOSTO DE 1945" titular="BOMBA SOBRE HIROSHIMA" />
      <Recorte ms={ms} at={-200} x={360} y={900} w={660} h={620} rot={4} fecha="TOKIO · 1957" titular="EL DOBLE SUPERVIVIENTE" foto />
      <Recorte ms={ms} at={2200} x={120} y={1300} w={560} h={420} rot={-9} fecha="10 DE AGOSTO DE 1945" titular="NAGASAKI ARRASADA" />
    </g>
    {/* cono de luz cálida que se balancea */}
    <ellipse cx={600 + Math.sin(ms / 1400) * 60} cy={1050} rx={560} ry={700} fill="url(#lampara)" style={{mixBlendMode: 'screen'}} />
  </svg>;
};

// ESCENA 2 (5–13 s): mapa oscuro de Japón, destello en Hiroshima, ruta luminosa hasta Nagasaki
const Mapa: React.FC<{ms: number}> = ({ms}) => {
  const t = ms - 5000, [hx, hy] = J.hiroshima, [nx, ny] = J.nagasaki;
  // la cámara empieza sobre Hiroshima y se desliza hacia Nagasaki
  const k = interpolate(t, [0, 8000], [0, 1], {...cl, easing: EASE.inOut}), cx = hx + (nx - hx) * k, cy = hy + (ny - hy) * k, z = 2.1 + Math.sin(t / 3000) * 0.08;
  const flash = interpolate(t, [1300, 1500, 3200], [0, 1, 0], cl), ruta = tw(ms, 8600, 2400);
  const mid = [(hx + nx) / 2 + 40, (hy + ny) / 2 - 120], d = `M${hx} ${hy} Q${mid[0]} ${mid[1]} ${nx} ${ny}`;
  const pulso = (at: number) => (Math.max(0, ms - at) % 1400) / 1400;
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect width={1080} height={1920} fill={NOCHE} />
    <g transform={`translate(540 1000) scale(${z}) translate(${-cx} ${-cy})`}>
      {/* rejilla de meridianos */}
      {Array.from({length: 30}, (_, i) => <line key={i} x1={i * 50 - 200} x2={i * 50 - 200} y1={0} y2={2000} stroke="#26365E" strokeWidth={0.6} />)}
      {Array.from({length: 40}, (_, i) => <line key={'h' + i} y1={i * 50} y2={i * 50} x1={-200} x2={1300} stroke="#26365E" strokeWidth={0.6} />)}
      {J.paises.map(p => <path key={p.id} d={p.d} fill={p.id === '392' ? '#1C2A4D' : '#141D38'} stroke={p.id === '392' ? '#4A6299' : '#2A3760'} strokeWidth={1.2} />)}
      {/* destello de la bomba en Hiroshima */}
      <circle cx={hx} cy={hy} r={20 + flash * 90} fill={LAMP} opacity={flash * 0.7} filter="url(#blur8)" />
      <circle cx={hx} cy={hy} r={7} fill={AMAR} />
      <circle cx={hx} cy={hy} r={7 + pulso(5000) * 40} fill="none" stroke={AMAR} strokeWidth={2} opacity={1 - pulso(5000)} />
      <text x={hx + 14} y={hy - 14} fontFamily={SANS} fontWeight={800} fontSize={22} fill="#FFFFFF">Hiroshima</text>
      {/* ruta luminosa */}
      <path d={d} fill="none" stroke={AMAR} strokeWidth={8} opacity={0.35} filter="url(#blur4)" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - ruta} />
      <path d={d} fill="none" stroke={AMAR} strokeWidth={3} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - ruta} strokeLinecap="round" />
      {ruta > 0.95 && <>
        <circle cx={nx} cy={ny} r={7} fill={AMAR} />
        <circle cx={nx} cy={ny} r={7 + pulso(10900) * 40} fill="none" stroke={AMAR} strokeWidth={2} opacity={1 - pulso(10900)} />
        <text x={nx + 14} y={ny + 30} fontFamily={SANS} fontWeight={800} fontSize={22} fill="#FFFFFF" opacity={tw(ms, 10900, 300)}>Nagasaki</text>
      </>}
      <text x={(hx + nx) / 2 + 30} y={(hy + ny) / 2 - 50} fontFamily={SANS} fontWeight={700} fontSize={18} fill={AMAR} opacity={tw(ms, 9600, 400)}>~300 km en tren</text>
    </g>
  </svg>;
};

// ESCENA 3 (13–20 s): línea de tiempo cronológica que se enciende
const HITOS = [
  {at: 13300, dia: '6 AGO', hora: '8:15', txt: 'Hiroshima', c: LAMP},
  {at: 14800, dia: '7 AGO', hora: '', txt: 'Tren a casa', c: '#8FA6D8'},
  {at: 16300, dia: '9 AGO', hora: '11:02', txt: 'Nagasaki', c: LAMP},
];
const Linea: React.FC<{ms: number}> = ({ms}) => {
  const y0 = 700, x = 300, crece = tw(ms, 13000, 3800), py = -(ms - 13000) / 40;
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect width={1080} height={1920} fill={NOCHE} />
    <rect width={1080} height={1920} fill="url(#papelfondo)" opacity={0.25} />
    <g transform={`translate(0 ${py})`}>
      <line x1={x} x2={x} y1={y0} y2={y0 + 900 * crece} stroke={AMAR} strokeWidth={6} filter="url(#blur4)" opacity={0.6} />
      <line x1={x} x2={x} y1={y0} y2={y0 + 900 * crece} stroke={AMAR} strokeWidth={3} />
      {HITOS.map((h, i) => {const p = tw(ms, h.at, 400), y = y0 + 80 + i * 380;
        return <g key={i} opacity={p} transform={`translate(${(1 - p) * 40} 0)`}>
          <circle cx={x} cy={y} r={22} fill={h.c} />
          <circle cx={x} cy={y} r={22 + 30 * p} fill="none" stroke={h.c} strokeWidth={2} opacity={1 - p} />
          <text x={x - 50} y={y + 14} textAnchor="end" fontFamily={SERIF} fontWeight={700} fontSize={44} fill={PAPEL}>{h.dia}</text>
          <text x={x + 60} y={y - 6} fontFamily={SANS} fontWeight={900} fontSize={72} fill="#FFFFFF">{h.txt}</text>
          {h.hora && <text x={x + 60} y={y + 50} fontFamily={SANS} fontWeight={700} fontSize={40} fill={h.c}>{h.hora} h</text>}
        </g>;})}
    </g>
  </svg>;
};

// ESCENA 4 (20–25 s): necrológica + vuelta al principio (bucle)
const Final: React.FC<{ms: number}> = ({ms}) => {
  const z = 1.25 - (ms - 20000) / 25000;
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect width={1080} height={1920} fill={SEPIA} />
    <g transform={`translate(540 1100) scale(${z}) translate(-540 -1100)`}>
      <Recorte ms={ms} at={19900} x={170} y={720} w={740} h={700} rot={-3} fecha="6 DE ENERO DE 2010" titular="MUERE YAMAGUCHI, 93 AÑOS" foto />
    </g>
    <ellipse cx={540 + Math.sin(ms / 1400) * 60} cy={1060} rx={560} ry={700} fill="url(#lampara)" style={{mixBlendMode: 'screen'}} />
  </svg>;
};

export const Demo1Historia: React.FC = () => {
  const ms = useMs();
  const esc = ms < 5000 ? 0 : ms < 13000 ? 1 : ms < 20000 ? 2 : 3;
  const ini = [0, 5000, 13000, 20000][esc], flashCorte = interpolate(ms - ini, [0, 120, 300], [esc ? 0.8 : 0, esc ? 0.8 : 0, 0], cl);
  return <AbsoluteFill style={{background: SEPIA}}>
    <svg width={0} height={0} style={{position: 'absolute'}}><defs>
      <filter id="blur8"><feGaussianBlur stdDeviation={8} /></filter>
      <filter id="blur4"><feGaussianBlur stdDeviation={4} /></filter>
      <filter id="viejo"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves={3} seed={4} result="n" />
        <feColorMatrix in="n" values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.12  0 0 0 0.35 0" result="m" /><feComposite in="m" in2="SourceGraphic" operator="in" result="t" />
        <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="t" /></feMerge></filter>
      <radialGradient id="lampara"><stop offset="0" stopColor={LAMP} stopOpacity={0.35} /><stop offset="1" stopColor={LAMP} stopOpacity={0} /></radialGradient>
      <pattern id="papelfondo" width={8} height={8} patternUnits="userSpaceOnUse"><rect width={8} height={8} fill="#1A2440" /><circle cx={2} cy={2} r={0.8} fill="#33416A" /></pattern>
    </defs></svg>
    {esc === 0 && <Mesa ms={ms} />}
    {esc === 1 && <Mapa ms={ms} />}
    {esc === 2 && <Linea ms={ms} />}
    {esc === 3 && <Final ms={ms} />}
    <AbsoluteFill style={{background: '#FFF4DC', opacity: flashCorte * 0.5}} />
    <Subs ms={ms} />
    <Vignette />
    <Grain amount={0.07} />
  </AbsoluteFill>;
};
