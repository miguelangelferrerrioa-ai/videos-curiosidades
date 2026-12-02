// DEMO estilo 9 — Récords y escalas (infografía comparativa). Tema: el ser vivo más grande es un hongo de 9 km². Sin voz ni música.
// Fondo neutro + UN acento naranja neón para el récord; siluetas de referencia, regla dinámica y zoom out "infinito".
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const miles = (n: number) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
const NEON = '#FF7A1A', GRIS = '#3A4150', CLARO = '#C9CED8';
const WS = palabras([[0, 'El ser vivo más *grande* del mundo…'], [4600, '…no es una *ballena*.'], [7000, 'Es un *hongo* bajo tierra.'],
  [10600, 'Ocupa *9* *km²* en Oregón:'], [13800, 'más de *1.200* campos de fútbol.'], [18400, 'Y tiene unos *2.400* años.'], [21800, 'El ser vivo más *grande*.']], 240);

// red de micelio en metros (desde la seta en x=0.5): ramas cada vez más largas
const RED = (() => {
  const segs: {x1: number; y1: number; x2: number; y2: number; n: number}[] = [];
  let frente = [{x: 0.5, y: 0.02, a: Math.PI / 2}];
  for (let n = 0; n < 13; n++) {
    const sig: typeof frente = [], L = 0.12 * Math.pow(1.85, n);
    frente.forEach((p, i) => [-1, 1].forEach(k => {
      const a = p.a + k * (0.35 + rnd(n * 97 + i * 7 + k) * 0.5), ay = Math.max(0.03, Math.sin(a)) * (n < 3 ? 1 : 0.12);
      const x2 = p.x + Math.cos(a) * L, y2 = p.y + ay * L;
      segs.push({x1: p.x, y1: p.y, x2, y2, n}); sig.push({x: x2, y: y2, a: Math.abs(Math.cos(a)) > 0.2 ? a : a + k * 0.8});
    }));
    frente = sig.filter((_, i) => rnd(i * 13 + n) < 40 / sig.length + 0.05).slice(0, 40);
  }
  return segs;
})();

const regla = (s: number) => {const m = 260 / s, p = Math.pow(10, Math.floor(Math.log10(m))), v = [1, 2, 5, 10].map(k => k * p).filter(k => k <= m).pop()!;
  return {px: v * s, txt: v >= 1000 ? `${v / 1000} km` : v >= 1 ? `${v} m` : `${Math.round(v * 100)} cm`};};

// vista lateral (0–10.4 s y 19.6–24 s)
const Lateral: React.FC<{ms: number; s: number; crece: number}> = ({ms, s, crece}) => {
  const P = (x: number, y: number) => [540 + x * s, 1180 + y * s];
  const [hx, hy] = P(-0.2, 0), [bx] = P(-16, 0), [wx, wy] = P(-55, -12);
  return <g>
    {/* suelo y subsuelo */}
    <rect x={0} y={1180} width={1080} height={740} fill="#2B2F3A" />
    <rect x={0} y={1176} width={1080} height={8} fill="#4B5263" />
    <g transform={`translate(540 1180) scale(${s}) translate(0 0)`}>
      {/* referencias */}
      <g fill={CLARO}><circle cx={-0.2} cy={-1.62} r={0.12} />
        <rect x={-0.4} y={-1.47} width={0.4} height={0.66} rx={0.12} />
        <rect x={-0.37} y={-0.9} width={0.15} height={0.9} rx={0.06} /><rect x={-0.18} y={-0.9} width={0.15} height={0.9} rx={0.06} />
        <rect x={-0.5} y={-1.42} width={0.11} height={0.62} rx={0.05} /><rect x={0.01} y={-1.42} width={0.11} height={0.62} rx={0.05} /></g>
      <rect x={-21.5} y={-3.2} width={12} height={3} rx={0.4} fill={CLARO} /><circle cx={-19} cy={-0.1} r={0.5} fill={GRIS} /><circle cx={-12} cy={-0.1} r={0.5} fill={GRIS} />
      {[0, 1, 2, 3, 4].map(i => <rect key={i} x={-20.8 + i * 2.2} y={-2.8} width={1.6} height={1} fill="#9AA2B2" />)}
      <path d="M-75 -12 Q-60 -18 -45 -13 L-40 -15 L-41 -11 L-45 -11.5 Q-60 -7 -75 -12Z" fill={CLARO} opacity={0.9} />
      {/* micelio bajo tierra */}
      {RED.map((g, i) => {const k = Math.min(1, Math.max(0, crece * 13 - g.n));
        return k > 0 && <line key={i} x1={g.x1} y1={g.y1} x2={g.x1 + (g.x2 - g.x1) * k} y2={g.y1 + (g.y2 - g.y1) * k} stroke={NEON} strokeWidth={g.n < 4 ? 3 : 2.4} vectorEffect="non-scaling-stroke" opacity={0.9} />;})}
      {/* seta */}
      <rect x={0.47} y={-0.09} width={0.03} height={0.09} fill="#FFE2C4" />
      <path d="M0.42 -0.08 Q0.485 -0.16 0.55 -0.08Z" fill={NEON} />
    </g>
    {/* resplandor del micelio */}
    <rect x={0} y={1184} width={1080} height={500} fill="url(#r_glow)" opacity={crece} />
    {/* etiquetas (en píxeles) */}
    <g fontFamily={SANS} fontWeight={800} fill="#fff" fontSize={34}>
      {s > 60 && <text x={hx} y={hy - 1.9 * s - 16} textAnchor="middle" opacity={interpolate(s, [60, 120], [0, 1], cl)}>Tú · 1,75 m</text>}
      {s > 6 && s < 140 && <text x={bx} y={1180 - 3.6 * s - 14} textAnchor="middle" opacity={interpolate(s, [6, 12, 90, 140], [0, 1, 1, 0], cl)}>Autobús · 12 m</text>}
      {s > 3 && s < 40 && <text x={wx} y={wy - 6 * s - 14} textAnchor="middle" opacity={interpolate(s, [3, 6, 28, 40], [0, 1, 1, 0], cl)}>Ballena azul · 30 m</text>}
      {s > 120 && <text x={540 + 0.49 * s} y={1180 - 0.2 * s - 18} textAnchor="middle" fill={NEON}>la seta</text>}
    </g>
  </g>;
};

// vista desde arriba (10.4–19.6 s): campos de fútbol y la mancha del hongo
const Mapa: React.FC<{ms: number}> = ({ms}) => {
  const k = interpolate(ms, [10400, 18000], [0, 1], {...cl, easing: EASE.inOut}), s = 6 * Math.pow(0.033, k); // px por metro
  const R = 1700, mancha = Array.from({length: 40}, (_, i) => {const a = (i / 40) * Math.PI * 2, r = R * (0.82 + rnd(i) * 0.3); return `${Math.cos(a) * r},${Math.sin(a) * r * 1.1}`;}).join(' ');
  const cub = tw(ms, 13800, 3600, EASE.inOut);
  return <g>
    <rect width={1080} height={1920} fill="#1E222B" />
    <g transform={`translate(540 1060) scale(${s})`}>
      <polygon points={mancha} fill={NEON} opacity={0.22} />
      <polygon points={mancha} fill="none" stroke={NEON} strokeWidth={4} vectorEffect="non-scaling-stroke" />
      {/* cuadrícula de campos (105×68 m) */}
      {Array.from({length: 42 * 66}, (_, i) => {const c = i % 42, r = Math.floor(i / 42), x = (c - 21) * 105, y = (r - 33) * 68, d = Math.hypot(x / 1.0, y / 1.1);
        const dentro = d < R * 0.85, on = dentro && d < R * cub;
        return <rect key={i} x={x + 4} y={y + 4} width={97} height={60} fill={on ? '#FF9A4A' : '#2F6B45'} opacity={on ? 0.55 : 0.5} />;})}
      {/* un campo de referencia detallado */}
      <g opacity={interpolate(s, [0.6, 1.5], [0, 1], cl)}><rect x={4} y={4} width={97} height={60} fill="#3C8A57" />
        <line x1={52.5} x2={52.5} y1={4} y2={64} stroke="#fff" strokeWidth={1.5} vectorEffect="non-scaling-stroke" /><circle cx={52.5} cy={34} r={9} fill="none" stroke="#fff" strokeWidth={1.5} vectorEffect="non-scaling-stroke" /></g>
    </g>
    <g fontFamily={SANS} fontWeight={900} textAnchor="middle">
      <text x={540} y={1640} fontSize={150} fill={NEON} opacity={tw(ms, 13800, 300)}>{miles(1200 * cub)}</text>
      <text x={540} y={1700} fontSize={40} fill="#fff" letterSpacing={6} opacity={tw(ms, 13800, 300)}>CAMPOS DE FÚTBOL</text>
      <text x={540} y={560} fontSize={110} fill="#fff" opacity={tw(ms, 10800, 400) * interpolate(ms, [13600, 13900], [1, 0], cl)}>9 km²</text>
    </g>
    {(() => {const r = regla(s); return <g transform="translate(90 1800)" fontFamily={SANS} fontWeight={800}><rect width={r.px} height={10} rx={5} fill="#fff" /><text y={-16} fontSize={32} fill="#fff">{r.txt}</text></g>;})()}
  </g>;
};

export const Demo8Records: React.FC = () => {
  const ms = useMs();
  const lateral = ms < 10400 || ms >= 19600;
  // zoom out continuo: 420 px/m → 1,4 px/m; al final vuelve de golpe al principio (bucle)
  const k = ms < 19600 ? interpolate(ms, [400, 10400], [0, 1], cl) : interpolate(ms, [19600, 23400], [0.62, 0], {...cl, easing: EASE.inOut});
  const s = 420 * Math.pow(1.4 / 420, k), crece = ms < 19600 ? interpolate(ms, [3500, 10000], [0.15, 1], cl) : interpolate(ms, [19600, 23400], [1, 0.12], cl);
  const r = regla(s), estela = lateral && ms > 2000 && ms < 10400 ? Math.min(1, (ms - 2000) / 3000) : 0;
  return <AbsoluteFill style={{background: '#20242E'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <linearGradient id="r_bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5A6275" /><stop offset="1" stopColor="#2A2F3B" /></linearGradient>
        <linearGradient id="r_glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={NEON} stopOpacity={0.18} /><stop offset="1" stopColor={NEON} stopOpacity={0} /></linearGradient>
      </defs>
      {lateral ? <>
        <rect width={1080} height={1920} fill="url(#r_bg)" />
        <Lateral ms={ms} s={s} crece={crece} />
        {/* regla métrica dinámica */}
        <g transform="translate(90 1800)" fontFamily={SANS} fontWeight={800}><rect width={r.px} height={10} rx={5} fill="#fff" />
          {[0, 1].map(i => <rect key={i} x={i * r.px - 2} y={-10} width={4} height={30} fill="#fff" />)}<text y={-20} fontSize={32} fill="#fff">{r.txt}</text></g>
        {/* líneas de velocidad del zoom */}
        {estela > 0 && Array.from({length: 16}, (_, i) => {const a = rnd(i) * Math.PI * 2, d0 = 300 + ((ms / 3 + rnd(i + 1) * 800) % 800);
          return <line key={i} x1={540 + Math.cos(a) * d0} y1={1180 + Math.sin(a) * d0} x2={540 + Math.cos(a) * (d0 - 120)} y2={1180 + Math.sin(a) * (d0 - 120)} stroke="#fff" strokeWidth={3} opacity={0.15 * estela} />;})}
        {ms >= 19600 && <g fontFamily={SANS} fontWeight={900} textAnchor="middle" opacity={tw(ms, 19600, 400) * interpolate(ms, [22600, 23200], [1, 0], cl)}>
          <text x={540} y={760} fontSize={170} fill={NEON}>{miles(2400 * tw(ms, 19600, 1400))}</text><text x={540} y={830} fontSize={44} fill="#fff" letterSpacing={6}>AÑOS</text></g>}
      </> : <Mapa ms={ms} />}
    </svg>
    <AbsoluteFill style={{background: '#fff', opacity: interpolate(ms, [10400, 10600], [0.5, 0], cl) * (ms >= 10400 ? 1 : 0) + interpolate(ms, [19600, 19800], [0.5, 0], cl) * (ms >= 19600 ? 1 : 0)}} />
    <Subs ms={ms} ws={WS} top={240} clave={NEON} />
    <Grain amount={0.03} />
  </AbsoluteFill>;
};
