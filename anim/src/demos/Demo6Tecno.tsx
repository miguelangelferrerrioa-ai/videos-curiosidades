// DEMO estilo 7 — Tecnología e internet (UI motion graphics, dark mode). Tema: cada minuto se suben 500 horas de vídeo. Sin voz ni música.
// Fondo carbón/azul marino, verde ciber + azul eléctrico + blanco; cubic-bezier enérgicas, contadores rápidos, red de nodos en cadena.
import React from 'react';
import {AbsoluteFill, interpolate, Easing} from 'remotion';
import {useMs, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const VERDE = '#2BFF88', AZUL = '#2F7BFF', BL = '#FFFFFF', MONO = '"JetBrains Mono", "DejaVu Sans Mono", monospace';
const SNAP = Easing.bezier(0.16, 1, 0.3, 1);
const WS = palabras([[0, 'Cada *minuto* se suben *500* *horas* de vídeo.'], [6000, 'Desde todo el planeta, *sin* *parar*.'], [9200, 'Son *30.000* horas cada hora.'],
  [12400, 'Para ver lo de *un* *solo* *día*…'], [15200, '…necesitarías *82* *años*.'], [19000, 'Por eso decide un *algoritmo*.']], 230);
const fmt = (n: number) => Math.round(n).toLocaleString('es-ES');

const Ventana: React.FC<{x: number; y: number; w: number; h: number; at: number; ms: number; titulo: string; children?: React.ReactNode}> = ({x, y, w, h, at, ms, titulo, children}) => {
  const k = tw(ms, at, 500, SNAP);
  if (k <= 0) return null;
  return <g transform={`translate(${x} ${y + Math.sin(ms / 1500 + x) * 8}) scale(${0.85 + 0.15 * k})`} opacity={k}>
    <rect x={8} y={14} width={w} height={h} rx={22} fill="#000" opacity={0.5} filter="url(#t_blur)" />
    <rect width={w} height={h} rx={22} fill="#0F1626" />
    <rect width={w} height={56} rx={22} fill="#151F36" /><rect y={34} width={w} height={22} fill="#151F36" />
    {['#FF5F57', '#FEBC2E', '#28C840'].map((c, i) => <circle key={i} cx={30 + i * 26} cy={28} r={8} fill={c} />)}
    <text x={w / 2} y={36} textAnchor="middle" fontFamily={MONO} fontSize={22} fill="#7D8BB0">{titulo}</text>
    {children}
  </g>;
};

export const Demo6Tecno: React.FC = () => {
  const ms = useMs();
  const esc = ms < 6000 ? 0 : ms < 12200 ? 1 : ms < 18800 ? 2 : 3;
  const horas = 500 * interpolate(ms, [0, 3200], [0, 1], {...cl, easing: SNAP});
  const camY = interpolate(ms, [5800, 6300, 12000, 12500, 18600, 19100], [0, -40, -40, 0, 0, -30], {...cl, easing: SNAP});
  return <AbsoluteFill style={{background: '#070B14'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <filter id="t_blur"><feGaussianBlur stdDeviation={12} /></filter>
        <filter id="t_glow"><feGaussianBlur stdDeviation={6} result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <pattern id="t_grid" width={60} height={60} patternUnits="userSpaceOnUse"><path d="M60 0 L0 0 0 60" fill="none" stroke="#14213D" strokeWidth={1.5} /></pattern>
      </defs>
      <rect width={1080} height={1920} fill="url(#t_grid)" transform={`translate(0 ${(ms / 40) % 60})`} />
      <g transform={`translate(0 ${camY})`}>

      {esc === 0 && <>
        <Ventana x={110} y={620} w={860} h={560} at={-400} ms={ms} titulo="upload_queue.exe">
          {Array.from({length: 5}, (_, i) => {const p = ((ms / (900 + i * 170)) + rnd(i)) % 1;
            return <g key={i} transform={`translate(40 ${100 + i * 88})`}>
              <rect width={70} height={52} rx={10} fill="#1C2A4A" /><path d="M27 14 L50 26 L27 38Z" fill={BL} />
              <text x={90} y={22} fontFamily={MONO} fontSize={22} fill="#AFC0E8">video_{String(Math.floor(ms / 37 + i * 731) % 99999).padStart(5, '0')}.mp4</text>
              <rect x={90} y={34} width={680} height={12} rx={6} fill="#1C2A4A" /><rect x={90} y={34} width={680 * p} height={12} rx={6} fill={i % 2 ? AZUL : VERDE} filter="url(#t_glow)" />
            </g>;})}
        </Ventana>
        <g fontFamily={SANS} textAnchor="middle" opacity={tw(ms, -400, 400, SNAP)}>
          <text x={540} y={1430} fontSize={210} fontWeight={900} fill={VERDE} filter="url(#t_glow)">{fmt(horas)}</text>
          <text x={540} y={1500} fontSize={44} fontWeight={700} fill={BL} letterSpacing={8}>HORAS / MINUTO</text>
        </g>
      </>}

      {esc === 1 && (() => {
        // red de nodos que se ilumina en cadena (BFS por distancia al centro)
        const N = 34, nodos = Array.from({length: N}, (_, i) => [90 + rnd(i) * 900, 520 + rnd(i + 40) * 1000]);
        const c = [540, 1020], t = ms - 6000;
        return <g>
          {nodos.map(([x, y], i) => {const j = (i * 7 + 5) % N, [x2, y2] = nodos[j], d = Math.hypot(x - c[0], y - c[1]), on = t > d * 4;
            const p = ((ms / 700) + i / N) % 1;
            return <g key={i}><line x1={x} y1={y} x2={x2} y2={y2} stroke={on ? AZUL : '#1A2440'} strokeWidth={on ? 3 : 1.5} />
              {on && <circle cx={x + (x2 - x) * p} cy={y + (y2 - y) * p} r={6} fill={VERDE} filter="url(#t_glow)" />}</g>;})}
          {nodos.map(([x, y], i) => {const d = Math.hypot(x - c[0], y - c[1]), k = tw(ms, 6000 + d * 4, 300, SNAP);
            return <g key={'n' + i}><circle cx={x} cy={y} r={10 + k * 6} fill={k > 0.5 ? VERDE : '#24365E'} filter={k > 0.5 ? 'url(#t_glow)' : undefined} />
              <circle cx={x} cy={y} r={10 + k * 50} fill="none" stroke={VERDE} strokeWidth={2} opacity={(1 - k) * (k > 0 ? 1 : 0)} /></g>;})}
          <g transform={`translate(540 1020) scale(${1 + Math.sin(ms / 200) * 0.03})`}><circle r={70} fill={AZUL} filter="url(#t_glow)" /><path d="M-20 -32 L36 0 L-20 32Z" fill={BL} /></g>
          <g fontFamily={SANS} textAnchor="middle" opacity={tw(ms, 9200, 400, SNAP)}>
            <rect x={240} y={1560} width={600} height={150} rx={24} fill="#0F1626" stroke={AZUL} strokeWidth={2} />
            <text x={540} y={1655} fontSize={84} fontWeight={900} fill={BL}>{fmt(30000 * tw(ms, 9300, 1400, SNAP))} h</text>
          </g>
        </g>;
      })()}

      {esc === 2 && <>
        <Ventana x={140} y={600} w={800} h={420} at={12200} ms={ms} titulo="calc.sh">
          <text x={50} y={140} fontFamily={MONO} fontSize={38} fill="#AFC0E8">500 h × 1.440 min</text>
          <text x={50} y={210} fontFamily={MONO} fontSize={38} fill="#AFC0E8" opacity={tw(ms, 13000, 200)}>= 720.000 h/día</text>
          <text x={50} y={290} fontFamily={MONO} fontSize={38} fill={VERDE} opacity={tw(ms, 14200, 200)}>÷ 8.760 h/año</text>
          <rect x={50 + ((ms / 18) % 600)} y={320} width={22} height={40} fill={VERDE} opacity={Math.floor(ms / 400) % 2} />
        </Ventana>
        <g fontFamily={SANS} textAnchor="middle">
          <text x={540} y={1340} fontSize={260} fontWeight={900} fill={VERDE} filter="url(#t_glow)" opacity={tw(ms, 15200, 200)}>{Math.round(82 * tw(ms, 15200, 1500, SNAP))}</text>
          <text x={540} y={1420} fontSize={50} fontWeight={800} fill={BL} letterSpacing={10} opacity={tw(ms, 15300, 300)}>AÑOS SIN DORMIR</text>
          {/* barra de vida que se llena */}
          <rect x={140} y={1500} width={800} height={28} rx={14} fill="#1C2A4A" />
          <rect x={140} y={1500} width={800 * tw(ms, 15400, 2600, SNAP)} height={28} rx={14} fill={VERDE} filter="url(#t_glow)" />
        </g>
      </>}

      {esc === 3 && <>
        {/* lluvia de código + embudo del algoritmo */}
        {Array.from({length: 14}, (_, i) => <text key={i} x={30 + i * 76} y={((ms / (6 + rnd(i) * 8)) + rnd(i) * 1920) % 2100 - 100} fontFamily={MONO} fontSize={26} fill={i % 3 ? '#16324F' : '#1D5C3A'}>
          {Array.from({length: 1}, () => ['score()', 'rank=', '0x7f', 'ctr>', 'watch_t', 'if(', 'sort', 'feed'][i % 8])}</text>)}
        <path d="M200 700 L880 700 L620 1180 L620 1480 L460 1480 L460 1180Z" fill="#0F1626" stroke={AZUL} strokeWidth={4} opacity={tw(ms, 18900, 500, SNAP)} />
        {Array.from({length: 30}, (_, i) => {const p = ((ms / 2200) + i / 30) % 1, x0 = 230 + rnd(i) * 620, x = x0 + (540 - x0) * Math.min(1, p * 1.3), y = 640 + p * 900;
          return <rect key={i} x={x - 18} y={y} width={36} height={26} rx={6} fill={p > 0.75 && i % 6 === 0 ? VERDE : '#3A4F7A'} opacity={p > 0.75 && i % 6 ? 0 : 1} />;})}
        <g transform="translate(540 1640)" opacity={tw(ms, 20200, 400, SNAP)}><rect x={-160} y={-60} width={320} height={120} rx={24} fill={VERDE} filter="url(#t_glow)" />
          <text y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} fill="#05170C">TU FEED</text></g>
      </>}
      </g>
    </svg>
    <Subs ms={ms} ws={WS} top={240} clave={VERDE} sombra="0 0 24px rgba(0,0,0,.9)" />
    <Grain amount={0.03} />
  </AbsoluteFill>;
};
