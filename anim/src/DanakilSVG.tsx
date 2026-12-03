// Vídeo 19 "Danakil: el lugar más infernal de la Tierra" — estilo «lugares del mundo» en ilustración cinematográfica 2.5D:
// paisaje por capas (paralaje + desenfoque por profundidad), calima, paleta de azufre y sal, luz distinta en cada escena,
// subtítulos grandes centrados con cambio de color instantáneo (tiempos reales de Whisper sobre la voz de Dan).
import React from 'react';
import {AbsoluteFill, interpolate, Easing, useCurrentFrame} from 'remotion';
import {FPS, W, H, cl, IO, SNAP, rnd, tiempos, grupos, Subs, Capa, Cielo, Halo, Nube, Tag, Portada} from './lib/cine';
import D from './danakil.json';

const F = D.frases, {kw, ini, fin} = tiempos(F, D.total), G = grupos(F);
const AMAR = '#FFD23F';

// ---------- paisaje ----------
// llanura de sal con polígonos en perspectiva (punto de fuga en el centro del horizonte)
const Sal: React.FC<{hz: number; c: string; grieta: string; seed?: number; luz?: string}> = ({hz, c, grieta, seed = 1, luz = '#FFFFFF'}) => {
  const R = 13, C = 7, pt = (r: number, k: number): [number, number] => {
    const f = (r / R) ** 1.7, y = hz + (H + 120 - hz) * f, sp = 30 + 330 * f;
    return [540 + (k + (rnd(r * 31 + k * 7 + seed) - 0.5) * 0.6) * sp, y + (rnd(r * 13 + k * 5 + seed) - 0.5) * 18 * f];
  };
  const filas = Array.from({length: R}, (_, r) => 'M' + Array.from({length: 2 * C + 1}, (_, i) => pt(r + 1, i - C).join(' ')).join(' L'));
  const cols = Array.from({length: 2 * C + 1}, (_, i) => 'M' + Array.from({length: R}, (_, r) => pt(r + 1, i - C + (r % 2 ? 0.5 : 0)).join(' ')).join(' L'));
  const id = 's' + c.replace('#', '') + seed;
  return <g>
    <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={luz} stopOpacity={0.9} /><stop offset=".25" stopColor={c} /><stop offset="1" stopColor={c} /></linearGradient></defs>
    <rect x={-100} y={hz} width={W + 200} height={H - hz + 200} fill={`url(#${id})`} />
    {[...filas, ...cols].map((d, i) => <g key={i}><path d={d} fill="none" stroke={grieta} strokeWidth={5} opacity={0.55} strokeLinejoin="round" />
      <path d={d} fill="none" stroke="#FFFFFF" strokeWidth={2} opacity={0.35} transform="translate(0 -4)" /></g>)}
  </g>;
};
const Montes: React.FC<{y: number; c: string; seed: number; amp: number; n?: number}> = ({y, c, seed, amp, n = 14}) => {
  const p = Array.from({length: n + 1}, (_, i) => `${-100 + (i / n) * (W + 200)} ${y - amp * (0.3 + 0.7 * rnd(i + seed))}`);
  return <path d={`M-100 ${y + 40} L${p.join(' L')} L${W + 100} ${y + 40} Z`} fill={c} />;
};
const Calima: React.FC<{t: number; y: number; h: number; o?: number}> = ({t, y, h, o = 0.12}) => <g>
  {Array.from({length: 9}, (_, i) => <ellipse key={i} cx={540 + Math.sin(t * 0.8 + i * 1.7) * 220} cy={y + (i / 9) * h} rx={700} ry={5 + 4 * rnd(i)}
    fill="#FFFFFF" opacity={o * (0.5 + 0.5 * Math.sin(t * 3 + i))} />)}
</g>;
const Cantimplora: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(-14)`}>
  <ellipse cx={10} cy={70} rx={190} ry={26} fill="#5A4630" opacity={0.35} />
  <path d="M-150 -10 C-150 -70 -110 -90 -40 -90 L90 -90 C140 -90 160 -60 160 -10 C160 40 140 60 90 60 L-40 60 C-110 60 -150 40 -150 -10 Z" fill="#6E7A5A" />
  <path d="M-150 -10 C-150 -70 -110 -90 -40 -90 L90 -90 C130 -90 150 -70 156 -40 L-148 -30 Z" fill="#8C9874" />
  <rect x={-60} y={-92} width={14} height={154} fill="#4E583E" /><rect x={50} y={-92} width={14} height={154} fill="#4E583E" />
  <rect x={160} y={-34} width={40} height={44} rx={6} fill="#B9B3A4" /><rect x={196} y={-28} width={10} height={32} fill="#8E8778" />
  <circle cx={250} cy={40} r={22} fill="#B9B3A4" /><circle cx={250} cy={40} r={11} fill="#8E8778" />
  <path d="M-130 -60 C-200 -160 -40 -220 40 -150" fill="none" stroke="#5A4630" strokeWidth={10} />
</g>;
const Termometro: React.FC<{x: number; y: number; s: number; lvl: number}> = ({x, y, s, lvl}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x={-34} y={-420} width={68} height={440} rx={34} fill="#F6F2EA" /><circle cx={0} cy={40} r={62} fill="#F6F2EA" />
  <rect x={-16} y={-400 + 400 * (1 - lvl)} width={32} height={420 - 400 * (1 - lvl)} rx={16} fill={lvl > 0.85 ? '#FF3B2F' : '#FF7A2F'} />
  <circle cx={0} cy={40} r={44} fill={lvl > 0.85 ? '#FF3B2F' : '#FF7A2F'} />
  {Array.from({length: 9}, (_, i) => <rect key={i} x={40} y={-380 + i * 45} width={i % 2 ? 18 : 30} height={5} fill="#F6F2EA" opacity={0.8} />)}
  {lvl > 0.85 && <Halo x={0} y={40} r={160} c="#FF3B2F" o={0.6} />}
</g>;
// terrazas de azufre de Dallol: gris (sat 0) → colores (sat 1)
const TERR = Array.from({length: 26}, (_, i) => ({x: rnd(i + 40) * 1200 - 60, y: 980 + (rnd(i + 70) ** 0.8) * 900, r: 70 + rnd(i + 90) * 150, c: ['#F2D64B', '#E7B93A', '#9BD65A', '#D9822E', '#F5E98A'][i % 5], p: i % 3 === 0}));
const Terrazas: React.FC<{t: number; sat: number}> = ({t, sat}) => <g>
  {TERR.sort((a, b) => a.y - b.y).map((e, i) => {const f = 0.5 + (e.y - 980) / 900, rx = e.r * f, ry = rx * 0.42;
    return <g key={i}>
      <ellipse cx={e.x} cy={e.y + ry * 0.35} rx={rx * 1.05} ry={ry} fill={sat > 0.5 ? '#8A4A1E' : '#6E665C'} />
      <ellipse cx={e.x} cy={e.y} rx={rx} ry={ry} fill="#B8B0A4" />
      <ellipse cx={e.x} cy={e.y} rx={rx} ry={ry} fill={e.c} opacity={sat} />
      <ellipse cx={e.x - rx * 0.15} cy={e.y - ry * 0.25} rx={rx * 0.55} ry={ry * 0.35} fill="#FFFFFF" opacity={0.25} />
      {e.p && <><ellipse cx={e.x} cy={e.y} rx={rx * 0.5} ry={ry * 0.45} fill="#9A948A" /><ellipse cx={e.x} cy={e.y} rx={rx * 0.5} ry={ry * 0.45} fill="#38D6A0" opacity={sat} />
        <circle cx={e.x + Math.sin(t * 2 + i) * rx * 0.2} cy={e.y} r={4 + 3 * Math.abs(Math.sin(t * 3 + i))} fill="#FFFFFF" opacity={0.6 * sat} /></>}
    </g>;})}
</g>;
const Charca: React.FC<{x: number; y: number; rx: number; ry: number; t: number; seed: number}> = ({x, y, rx, ry, t, seed}) => {
  const id = 'ch' + seed;
  return <g>
    <defs><radialGradient id={id}><stop offset="0" stopColor="#7DFFD0" /><stop offset=".6" stopColor="#1FC58E" /><stop offset="1" stopColor="#0E7A5A" /></radialGradient></defs>
    <ellipse cx={x} cy={y + 8} rx={rx * 1.1} ry={ry * 1.15} fill="#C9A23A" /><ellipse cx={x} cy={y} rx={rx * 1.04} ry={ry * 1.05} fill="#FFF6C8" />
    <ellipse cx={x} cy={y} rx={rx} ry={ry} fill={`url(#${id})`} />
    {Array.from({length: 14}, (_, i) => {const ph = (t * 0.9 + rnd(i + seed)) % 1, bx = x + (rnd(i + seed * 3) - 0.5) * rx * 1.5, by = y + (rnd(i + seed * 5) - 0.5) * ry;
      return <circle key={i} cx={bx} cy={by - ph * 10} r={3 + ph * 12} fill="none" stroke="#E8FFF4" strokeWidth={3} opacity={1 - ph} />;})}
    <Nube x={x} y={y - ry * 1.8} rx={rx * 1.1} ry={ry * 1.6} c="#F2E46A" o={0.35 + 0.1 * Math.sin(t * 1.5 + seed)} />
  </g>;
};
const Bateria: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x={-70} y={-120} width={140} height={240} rx={18} fill="#22252B" /><rect x={-30} y={-145} width={60} height={30} rx={6} fill="#22252B" />
  <rect x={-50} y={-30} width={100} height={130} rx={8} fill="#7DFF6A" /><path d="M-12 -95 L18 -95 M3 -110 L3 -80" stroke="#FFF" strokeWidth={9} />
</g>;
const Lupa: React.FC<{x: number; y: number; r: number; t: number; rojo: number}> = ({x, y, r, t, rojo}) => <g>
  <line x1={x + r * 0.72} y1={y + r * 0.72} x2={x + r * 1.5} y2={y + r * 1.5} stroke="#2A2E36" strokeWidth={r * 0.2} strokeLinecap="round" />
  <circle cx={x} cy={y} r={r} fill="#8FF0D6" opacity={0.5} />
  <line x1={x - r} x2={x + r} y1={y + Math.sin(t * 2.2) * r * 0.8} y2={y + Math.sin(t * 2.2) * r * 0.8} stroke="#FFFFFF" strokeWidth={4} opacity={0.5} />
  <circle cx={x} cy={y} r={r} fill="none" stroke={rojo > 0 ? '#FF3B2F' : '#D9DEE6'} strokeWidth={r * 0.12} />
  <path d={`M${x - r * 0.55} ${y - r * 0.4} A${r * 0.7} ${r * 0.7} 0 0 1 ${x - r * 0.1} ${y - r * 0.7}`} fill="none" stroke="#FFFFFF" strokeWidth={8} opacity={0.6} />
  {rojo > 0 && <g opacity={rojo} stroke="#FF3B2F" strokeWidth={22} strokeLinecap="round"><line x1={x - r * 0.4} y1={y - r * 0.4} x2={x + r * 0.4} y2={y + r * 0.4} /><line x1={x + r * 0.4} y1={y - r * 0.4} x2={x - r * 0.4} y2={y + r * 0.4} /></g>}
</g>;
const Pajaro: React.FC<{x: number; y: number; s: number; t: number; rot?: number; flap?: boolean}> = ({x, y, s, t, rot = 0, flap = true}) => {
  const a = flap ? Math.sin(t * 14) : -0.2;
  return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} fill="#1A1410">
    <ellipse cx={0} cy={0} rx={34} ry={12} /><circle cx={34} cy={-6} r={10} /><path d="M42 -6 L60 -2 L42 0 Z" fill="#C98A2E" />
    <path d={`M-10 -4 Q-30 ${-50 * a} -70 ${-30 * a - 10} Q-40 ${-10 * a} -10 6 Z`} /><path d={`M8 -4 Q20 ${-48 * a} 50 ${-36 * a - 10} Q30 ${-8 * a} 12 6 Z`} />
    <path d="M-34 0 L-56 -10 L-56 10 Z" />
  </g>;
};
const PajaroSal: React.FC<{x: number; y: number; s: number; o: number}> = ({x, y, s, o}) => <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
  <ellipse cx={4} cy={18} rx={60} ry={10} fill="#000" opacity={0.3} />
  <ellipse cx={0} cy={0} rx={46} ry={18} fill="#F4F1EA" /><circle cx={46} cy={6} r={13} fill="#F4F1EA" /><path d="M56 8 L78 14 L56 16 Z" fill="#DCD6C8" />
  <path d="M-20 -6 Q0 -22 26 -8" fill="none" stroke="#CFC8B8" strokeWidth={5} /><path d="M-44 0 L-70 -8 L-66 10 Z" fill="#E6E0D2" />
  {Array.from({length: 8}, (_, i) => <circle key={i} cx={-30 + i * 9} cy={-4 + (i % 3) * 5} r={3} fill="#FFFFFF" />)}
</g>;
const Minero: React.FC<{x: number; y: number; s: number; t: number; ph: number}> = ({x, y, s, t, ph}) => {
  const sw = -60 + 70 * (0.5 + 0.5 * Math.sin(t * 4.5 + ph));
  return <g transform={`translate(${x} ${y}) scale(${s})`} fill="#1E140E">
    <circle cx={0} cy={-200} r={26} /><path d="M-30 -210 Q0 -250 30 -210 Z" fill="#E9E2D2" />
    <path d="M-34 -170 C-50 -100 -40 -40 -50 0 L-22 0 L-4 -70 L12 0 L40 0 C30 -60 40 -110 30 -170 Z" />
    <g transform={`translate(20 -160) rotate(${sw})`}><rect x={-6} y={-6} width={110} height={14} rx={6} /><rect x={92} y={-50} width={12} height={110} rx={4} fill="#3A2A1E" />
      <path d="M98 -50 L70 -70 L104 -56 Z M98 60 L70 80 L104 66 Z" fill="#8E8778" /></g>
  </g>;
};
const Camello: React.FC<{x: number; y: number; s: number; t: number; ph: number}> = ({x, y, s, t, ph}) => {
  const st = Math.sin(t * 5 + ph) * 10;
  return <g transform={`translate(${x} ${y}) scale(${s})`} fill="#24160E" stroke="#24160E" strokeLinecap="round">
    <path stroke="none" d="M-80 -60 C-70 -110 -30 -120 -10 -95 C5 -125 40 -120 50 -80 C60 -75 70 -80 78 -100 C82 -125 95 -140 110 -135 L118 -128 C112 -124 104 -120 100 -112 C96 -95 90 -70 70 -55 C60 -45 40 -45 30 -45 L-60 -45 C-75 -45 -85 -50 -80 -60 Z" />
    {[[-60, st], [-40, -st], [30, -st], [50, st]].map(([lx, o], i) => <line key={i} x1={lx} y1={-50} x2={lx + o} y2={0} strokeWidth={9} />)}
    <path d="M-80 -58 Q-95 -40 -90 -20" fill="none" strokeWidth={4} />
  </g>;
};
const Bloques: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  {[[0, 0], [70, 0], [140, 0], [35, -40], [105, -40], [70, -80]].map(([bx, by], i) => <g key={i}>
    <rect x={bx} y={by} width={66} height={38} rx={4} fill="#EFE6D2" /><rect x={bx} y={by + 26} width={66} height={12} rx={3} fill="#C9B99A" /></g>)}
</g>;
const Grieta: React.FC<{hz: number; o: number; t: number}> = ({hz, o, t}) => {
  const n = 14, L: string[] = [], R: string[] = [];
  for (let i = 0; i <= n; i++) {const f = i / n, y = hz + (H + 100 - hz) * f ** 1.4, cx = 540 + (rnd(i + 5) - 0.5) * 120 * f, w = (6 + 160 * f) * o;
    L.push(`${cx - w} ${y}`); R.unshift(`${cx + w} ${y}`);}
  return <g><defs><linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFE08A" /><stop offset="1" stopColor="#FF5A1F" /></linearGradient></defs>
    <Halo x={540} y={1500} r={700 * o} c="#FF6A2A" o={0.55 + 0.1 * Math.sin(t * 4)} />
    <path d={`M${L.join(' L')} L${R.join(' L')} Z`} fill="url(#gr)" /></g>;
};
const Flecha: React.FC<{x: number; y: number; dir: number; c: string}> = ({x, y, dir, c}) =>
  <path d={`M${x} ${y} l${dir * 110} 0 m0 0 l${-dir * 40} -30 m${dir * 40} 30 l${-dir * 40} 30`} stroke={c} strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" />;

type Esc = {a: number; b: number; luz: string; draw: (t: number, k: number) => React.ReactNode; over?: (t: number) => React.ReactNode};
const ESC: Esc[] = [
  // 1 sal hasta el horizonte, sol que quema, cantimplora vacía (fotograma 0 lleno)
  {a: ini(0), b: fin(0), luz: AMAR, draw: (t, k) => <>
    <Capa k={k} d={0.1} blur={5}><Cielo c={['#9CC6E6', '#F6E7C4', '#F2B36A']} /><Halo x={780} y={330} r={520} c="#FFF6D6" o={0.95} /><circle cx={780} cy={330} r={70} fill="#FFFFFF" />
      <Montes y={1080} c="#B98A6A" seed={3} amp={110} /></Capa>
    <Capa k={k} d={0.35} blur={1}><Sal hz={1070} c="#E9DCC2" grieta="#B49C78" seed={2} /><Calima t={t} y={1060} h={200} /></Capa>
    <Capa k={k} d={0.8}><Cantimplora x={500} y={1620} s={1.25} /><path d="M790 1640 q8 14 0 22 q-8 -8 0 -22" fill="#9FE3FF" opacity={0.8} /></Capa></>},
  // 2 la depresión vista desde arriba: −100 m
  {a: ini(1), b: fin(1), luz: '#FF9A4A', draw: (t, k) => {const l = interpolate(t, [kw(1, 'metros') - 0.3, kw(1, 'nivel') + 0.3], [0, 1], {...cl, easing: IO});
    return <>
      <Capa k={k} d={0.1} blur={5} dir={-1}><Cielo c={['#2A1630', '#8A3A3A', '#F08A3A']} /><Halo x={540} y={700} r={600} c="#FFB060" o={0.7} /></Capa>
      <Capa k={k} d={0.4} blur={1} dir={-1}><path d="M-100 700 L420 1180 L-100 1900 Z" fill="#6A3A22" /><path d="M1180 700 L660 1180 L1180 1900 Z" fill="#7E4626" />
        <path d="M-100 820 L330 1180 L-100 1700 Z" fill="#8A4E2A" /><path d="M1180 820 L750 1180 L1180 1700 Z" fill="#9A5A30" />
        <ellipse cx={540} cy={1300} rx={330} ry={230} fill="#F2E8D6" /><ellipse cx={540} cy={1320} rx={250} ry={150} fill="#FFFFFF" opacity={0.6} /></Capa>
      <Capa k={k} d={0.7} dir={-1}><line x1={-50} x2={1130} y1={560} y2={560} stroke="#7FD8FF" strokeWidth={6} strokeDasharray="22 16" />
        <line x1={150} x2={150} y1={570} y2={570 + 700 * l} stroke={AMAR} strokeWidth={10} /><path d={`M120 ${540 + 700 * l} L150 ${590 + 700 * l} L180 ${540 + 700 * l} Z`} fill={AMAR} opacity={l > 0.05 ? 1 : 0} /></Capa></>;},
    over: t => <><Tag t={t} at={ini(1) + 0.2} x={540} y={490} text="NIVEL DEL MAR · 0 m" c="#7FD8FF" /><Tag t={t} at={kw(1, 'danakil')} x={540} y={270} text="DANAKIL · ETIOPÍA" />
      <Tag t={t} at={kw(1, '100')} x={300} y={1330} text="−100 m" c={AMAR} size={60} /></>},
  // 3 mediodía: el termómetro pasa de 45
  {a: ini(2), b: fin(2), luz: '#FF4A3A', draw: (t, k) => <>
    <Capa k={k} d={0.1} blur={6}><Cielo c={['#FFFFFF', '#FFF2D0', '#F4C784']} /><Halo x={540} y={160} r={760} c="#FFFFFF" o={1} /><Montes y={1260} c="#C9A27E" seed={9} amp={70} /></Capa>
    <Capa k={k} d={0.35} blur={1}><Sal hz={1250} c="#EADBBE" grieta="#BCA27A" seed={5} /><Calima t={t} y={1180} h={300} o={0.22} /></Capa>
    <Capa k={k} d={0.8}><Termometro x={850} y={1420} s={1.15} lvl={interpolate(t, [ini(2), kw(2, '45') + 0.1], [0.25, 1], {...cl, easing: Easing.in(Easing.quad)})} /></Capa></>,
    over: t => <Tag t={t} at={kw(2, '45')} x={420} y={1380} text="+45 °C" c="#FF4A3A" size={84} />},
  // 4 Dallol: los colores aparecen de golpe
  {a: ini(3), b: fin(3), luz: '#F2D64B', draw: (t, k) => {const s = interpolate(t, [kw(3, 'colores') - 0.05, kw(3, 'colores') + 0.08], [0, 1], cl);
    return <>
      <Capa k={k} d={0.1} blur={5} dir={-1}><Cielo c={['#3A2A4A', '#C26A3A', '#F2C46A']} /><Halo x={150} y={900} r={500} c="#FFC46A" o={0.6} /><Montes y={960} c="#7A5A4A" seed={21} amp={90} /></Capa>
      <Capa k={k} d={0.6} dir={-1}><rect x={-100} y={950} width={W + 200} height={1100} fill={s > 0.5 ? '#C98A3A' : '#8E8678'} /><Terrazas t={t} sat={s} /></Capa></>;}},
  // 5 charcas de ácido como el de una batería
  {a: ini(4), b: fin(4), luz: '#7DFF6A', draw: (t, k) => <>
    <Capa k={k} d={0.1} blur={4}><Cielo c={['#C98A3A', '#E7B93A', '#D9822E']} /><Charca x={200} y={600} rx={260} ry={80} t={t} seed={3} /><Charca x={900} y={520} rx={200} ry={60} t={t} seed={7} /></Capa>
    <Capa k={k} d={0.7}><Charca x={520} y={1420} rx={480} ry={170} t={t} seed={11} />
      <g opacity={interpolate(t, [kw(4, 'bateria') - 0.1, kw(4, 'bateria') + 0.15], [0, 1], cl)}><Bateria x={880} y={1180} s={0.9} /></g></Capa></>,
    over: t => <Tag t={t} at={kw(4, 'acido')} x={540} y={1700} text="pH ≈ 0" c="#7DFF6A" size={64} />},
  // 6 buscaron vida: ni un microbio
  {a: ini(5), b: fin(5), luz: '#FF4A3A', draw: (t, k) => {const x = interpolate(t, [ini(5), kw(5, 'microbio')], [380, 560], {...cl, easing: IO});
    return <>
      <Capa k={k} d={0.1} blur={5} dir={-1}><Cielo c={['#3A4A7A', '#9A8AA8', '#E6C9A8']} /><Montes y={1000} c="#6A5A6A" seed={33} amp={80} /></Capa>
      <Capa k={k} d={0.4} blur={1} dir={-1}><Sal hz={990} c="#D8CFC4" grieta="#9A8E84" seed={8} luz="#F4E6D8" /><Charca x={560} y={1430} rx={420} ry={140} t={t} seed={13} /></Capa>
      <Capa k={k} d={0.8} dir={-1}><Lupa x={x} y={1400} r={190} t={t} rojo={interpolate(t, [kw(5, 'microbio'), kw(5, 'microbio') + 0.15], [0, 1], cl)} /></Capa></>;},
    over: t => <Tag t={t} at={kw(5, 'microbio')} x={540} y={1720} text="0 MICROBIOS" c="#FF4A3A" size={60} />},
  // 7 el lago de los pájaros muertos (Gaet'ale) al anochecer
  {a: ini(6), b: fin(6), luz: '#B8FF6A', draw: (t, k) => {const m = kw(6, 'muertos'), q = interpolate(t, [m - 0.2, m + 0.9], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    const px = interpolate(t, [ini(6), m - 0.2], [-80, 640], cl) + q * 80, py = 640 + q * 860, mo = interpolate(t, [kw(6, 'momias') - 0.1, kw(6, 'momias') + 0.3], [0, 1], cl);
    return <>
      <Capa k={k} d={0.1} blur={5}><Cielo c={['#0E1020', '#2A2A44', '#6A4A50']} /><Montes y={1020} c="#2A2228" seed={41} amp={120} /><Halo x={900} y={980} r={360} c="#E07A4A" o={0.4} /></Capa>
      <Capa k={k} d={0.4} blur={1}><Sal hz={1010} c="#8E8478" grieta="#5E564E" seed={11} luz="#B0A090" />
        <ellipse cx={540} cy={1380} rx={460} ry={140} fill="#E6DCC4" /><ellipse cx={540} cy={1380} rx={420} ry={118} fill="#B8C23A" /><ellipse cx={540} cy={1370} rx={300} ry={70} fill="#D8E05A" opacity={0.6} />
        {Array.from({length: 10}, (_, i) => {const ph = (t * 0.7 + rnd(i)) % 1; return <circle key={i} cx={260 + rnd(i + 2) * 560} cy={1360 + (rnd(i + 4) - 0.5) * 120} r={6 + ph * 18} fill="none" stroke="#F4FFB0" strokeWidth={3} opacity={1 - ph} />;})}
        <Nube x={540} y={1330} rx={620} ry={110} c="#9AE05A" o={0.35 + 0.15 * Math.sin(t * 1.3)} /></Capa>
      <Capa k={k} d={0.8}>{q < 1 && <Pajaro x={px} y={py} s={1.9} t={t} rot={q * 110} flap={q === 0} />}
        <PajaroSal x={230} y={1620} s={2} o={mo} /><PajaroSal x={800} y={1680} s={1.7} o={mo} /><PajaroSal x={600} y={1560} s={1.5} o={q >= 1 ? 1 : 0} /></Capa></>;},
    over: t => <><Tag t={t} at={kw(6, 'gases')} x={540} y={1200} text="GAS · CO₂" c="#B8FF6A" /><Tag t={t} at={kw(6, 'momias')} x={540} y={1760} text="conservados en sal" /></>},
  // 8 mineros de sal y caravana de camellos al amanecer
  {a: ini(7), b: fin(7), luz: '#FFC23F', draw: (t, k) => <>
    <Capa k={k} d={0.1} blur={4} dir={-1}><Cielo c={['#3A2A5A', '#E88A4A', '#FFD58A']} /><Halo x={240} y={1060} r={520} c="#FFD27A" o={0.9} /><circle cx={240} cy={1060} r={60} fill="#FFF4D0" /></Capa>
    <Capa k={k} d={0.3} blur={1.5} dir={-1}><Sal hz={1060} c="#EAD9BC" grieta="#B89A72" seed={14} luz="#FFE6B8" />
      {Array.from({length: 6}, (_, i) => <Camello key={i} x={((t - ini(7)) * 40 + 520 + i * 120) % 1400 - 100} y={1075} s={0.42} t={t} ph={i} />)}</Capa>
    <Capa k={k} d={0.8} dir={-1}><Bloques x={600} y={1700} s={1.4} /><Minero x={300} y={1820} s={1.5} t={t} ph={0} /><Minero x={860} y={1780} s={1.3} t={t} ph={2.4} /></Capa></>,
    over: t => <Tag t={t} at={kw(7, 'dinero')} x={540} y={1380} text="LA SAL ERA DINERO" c="#FFC23F" size={54} />},
  // 9 África se parte: la grieta se abre
  {a: ini(8), b: fin(8), luz: '#FF7A2F', draw: (t, k) => {const o = interpolate(t, [ini(8), kw(8, 'dos') + 0.4], [0.15, 1], {...cl, easing: IO}), sep = interpolate(t, [kw(8, 'dos') - 0.2, fin(8)], [0, 60], cl);
    return <>
      <Capa k={k} d={0.1} blur={5}><Cielo c={['#140A24', '#3A1A4A', '#7A2A4A']} /><Montes y={1000} c="#1E1420" seed={51} amp={100} /></Capa>
      <Capa k={k} d={0.6}><rect x={-100} y={990} width={W + 200} height={1000} fill="#2A2026" />
        {Array.from({length: 12}, (_, i) => <path key={i} d={`M${rnd(i) * 1080} ${1000 + rnd(i + 3) * 900} l${60 + rnd(i + 5) * 120} ${rnd(i + 7) * 30}`} stroke="#3E3036" strokeWidth={8} />)}
        <Grieta hz={1000} o={o} t={t} /><Flecha x={360 - sep} y={1560} dir={-1} c="#FFE08A" /><Flecha x={720 + sep} y={1560} dir={1} c="#FFE08A" /></Capa></>;},
    over: t => <Tag t={t} at={kw(8, 'africa')} x={540} y={270} text="3 PLACAS SE SEPARAN" c="#FF9A5A" />},
  // 10 cierre propio: el mar entra y la luz se enfría
  {a: ini(9), b: D.total, luz: '#5FD8FF', draw: (t, k) => {const m = interpolate(t, [kw(9, 'mar') - 0.2, kw(9, 'oceano') + 0.6], [0, 1], {...cl, easing: IO}), hz = 1040;
    return <>
      <Capa k={k} d={0.1} blur={5}><Cielo c={['#2A1630', '#C25A3A', '#F2A85A']} /><g opacity={m}><Cielo c={['#020818', '#0A2A5A', '#2A7AB0']} /></g>
        <g opacity={interpolate(t, [kw(9, 'oceano'), D.total], [0, 1], cl)}>{Array.from({length: 90}, (_, i) => <circle key={i} cx={rnd(i + 9) * 1080} cy={rnd(i + 19) * 900} r={1 + rnd(i) * 2} fill="#FFFFFF" opacity={0.6 + 0.4 * Math.sin(t * 2 + i)} />)}</g></Capa>
      <Capa k={k} d={0.4}><Sal hz={hz} c="#E2D2B4" grieta="#B09070" seed={17} luz="#FFD9A0" />
        <path d={`M-100 ${hz} L1180 ${hz} L1180 ${hz + (H + 100 - hz) * m} ${Array.from({length: 12}, (_, i) => `L${1180 - (i + 1) * 107} ${hz + (H + 100 - hz) * m + Math.sin(t * 3 + i) * 14}`).join(' ')} Z`} fill="#0E4A8A" opacity={0.95} />
        {Array.from({length: 8}, (_, i) => {const y = hz + 20 + i * 70 * m; return y < hz + (H - hz) * m ? <path key={i} d={`M${-50 + Math.sin(t + i) * 60} ${y} q140 -14 280 0 t280 0 t280 0 t280 0`} fill="none" stroke="#7FD8FF" strokeWidth={3} opacity={0.4} /> : null;})}
        <Halo x={540} y={hz} r={700} c={m > 0.5 ? '#5FD8FF' : '#FFB060'} o={0.35} /></Capa></>;}},
];

export const DanakilSVG: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const i = Math.max(0, ESC.findIndex(e => t >= e.a && t < e.b)), e = ESC[i] ?? ESC[ESC.length - 1];
  const k = interpolate(t, [e.a, e.b], [0, 1], {...cl, easing: IO});
  const p = i === 0 ? 1 : interpolate(t, [e.a, e.a + 0.35], [0, 1], {...cl, easing: SNAP});
  const flash = i === 3 ? interpolate(t, [kw(3, 'colores'), kw(3, 'colores') + 0.25], [0.6, 0], cl) : 0;
  return <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `scale(${1.12 - 0.12 * p})`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined}}>{e.draw(t, k)}</AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 33%, rgba(0,0,0,.32) 48%, rgba(0,0,0,0) 62%)'}} />
    {e.over?.(t)}
    <AbsoluteFill style={{background: '#FFF6E0', opacity: Math.max(flash, i === 0 ? 0 : interpolate(t, [e.a, e.a + 0.06, e.a + 0.3], [0.3, 0.3, 0], cl)), mixBlendMode: 'screen'}} />
    <Subs t={t} color={e.luz} G={G} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)'}} />
    <AbsoluteFill style={{opacity: interpolate(t, [D.total - 0.9, D.total], [0, 1], cl), background: '#000'}} />
  </AbsoluteFill>;
};

// portada: Dallol a todo color + titular
export const DanakilPortada: React.FC = () => <Portada l1="NO DURARÍAS" l2="NI UN DÍA" color={AMAR}>{ESC[3].draw(kw(3, 'colores') + 0.5, 0.5)}</Portada>;
