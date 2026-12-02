// PRUEBA D — Naturaleza / escalas en VISTA CENITAL: «Hay más árboles en la Tierra que estrellas en la galaxia».
// Técnica única: una sola cámara cenital (vista de pájaro) que nunca corta: zoom out logarítmico continuo (copa → bosque → Amazonia →
// Tierra → Vía Láctea vista desde arriba) y fundidos de CAPAS. Acento amarillo neón. Subtítulos en modo «caja».
import React from 'react';
import {AbsoluteFill, interpolate, interpolateColors} from 'remotion';
import {useMs} from '../lib/motion';
import D from './arboles.json';
import G from './globo.json';
import {Subs, tw, rnd, FONT, IO, cl} from './motor';

const NEON = '#E8FF3A', VERDE1 = '#2F9E5A', VERDE2 = '#145A3A';
const miles = (n: number) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');

// copa de árbol vista desde arriba (sin contornos: degradado + sombra desplazada)
const Copa = ({x, y, r, c = 0, gris = 0}: {x: number; y: number; r: number; c?: number; gris?: number}) => {
  const col = interpolateColors(gris, [0, 1], [['#3DBA6A', '#2FA05C', '#48C97A'][c % 3], '#6B5A48']);
  return <g><circle cx={x + r * 0.18} cy={y + r * 0.22} r={r} fill="#04140C" opacity={0.45} />
    <circle cx={x} cy={y} r={r} fill={col} /><circle cx={x - r * 0.25} cy={y - r * 0.25} r={r * 0.55} fill="#FFFFFF" opacity={0.12 * (1 - gris)} />
    {[0, 1, 2].map(k => <circle key={k} cx={x + Math.cos(k * 2.1 + c) * r * 0.45} cy={y + Math.sin(k * 2.1 + c) * r * 0.45} r={r * 0.42} fill={col} opacity={0.9} />)}</g>;
};

// mosaico de bosque (patrón de 40×40 m con 14 copas), escalado según el zoom
const Bosque = ({s, ox = 0, oy = 0, op = 1}: {s: number; ox?: number; oy?: number; op?: number}) => {
  const T = 40 * s;
  return <g opacity={op}>
    <defs><pattern id="d_bosque" width={T} height={T} patternUnits="userSpaceOnUse" x={540 + ox} y={960 + oy}>
      <rect width={T} height={T} fill={VERDE2} />
      {Array.from({length: 14}, (_, i) => <Copa key={i} x={rnd(i) * T} y={rnd(i + 30) * T} r={(4 + rnd(i + 7) * 2.5) * s} c={i} />)}
    </pattern></defs>
    <rect width={1080} height={1920} fill="url(#d_bosque)" />
  </g>;
};

const Galaxia = ({ms, sc, op}: {ms: number; sc: number; op: number}) => <g transform={`translate(540 760) scale(${sc}) rotate(${ms / 200})`} opacity={op}>
  <circle r={420} fill="url(#d_halo)" />
  {Array.from({length: 900}, (_, i) => {const brazo = i % 2, f = rnd(i), a = f * 9 + brazo * Math.PI + (rnd(i + 5) - 0.5) * 0.9, r = 30 + f * 400;
    return <circle key={i} cx={Math.cos(a) * r} cy={Math.sin(a) * r} r={0.8 + rnd(i + 3) * 2.2} fill={rnd(i + 9) > 0.85 ? NEON : '#FFF6E0'} opacity={0.5 + 0.5 * rnd(i + 11)} />;})}
  <circle r={60} fill="#FFF1C2" opacity={0.85} />
</g>;

export const PruebaArboles: React.FC = () => {
  const ms = useMs();
  // escala: metros visibles a lo ancho → px por metro (zoom out continuo, log)
  const Z = interpolate(ms, [0, 5400, 8400, 36000, 39600], [Math.log(24), Math.log(24), Math.log(1100), Math.log(1100), Math.log(24)], {...cl, easing: IO});
  const s = 1080 / Math.exp(Z);
  const capaBosque = interpolate(ms, [8600, 9600, 24800, 25400], [1, 0, 0, 1], cl);
  const capaGlobo = interpolate(ms, [8600, 9600, 16200, 18000], [0, 1, 1, 0], cl);
  const zGlobo = interpolate(ms, [8600, 12400, 16200, 18400], [6, 2.2, 1, 0.02], {...cl, easing: IO});
  const capaGal = interpolate(ms, [16800, 18400, 21400, 22000], [0, 1, 1, 0], cl) + interpolate(ms, [32400, 33400, 35600, 36200], [0, 0.45, 0.45, 0], cl);
  const zGal = interpolate(ms, [16800, 21400], [0.2, 1.15], {...cl, easing: IO});
  const deriva = ms / 60; // la cámara se desliza siempre (vista de pájaro en vuelo)
  return <AbsoluteFill style={{background: '#06120C'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="d_halo"><stop offset="0" stopColor="#FFE9A8" stopOpacity={0.5} /><stop offset="1" stopColor="#3A2A8A" stopOpacity={0} /></radialGradient>
        <radialGradient id="d_mar" cx="0.4" cy="0.35"><stop offset="0" stopColor="#2C6FC2" /><stop offset="1" stopColor="#0B2350" /></radialGradient>
        <radialGradient id="d_foco"><stop offset="0" stopColor={NEON} stopOpacity={0.7} /><stop offset="1" stopColor={NEON} stopOpacity={0} /></radialGradient>
        <radialGradient id="d_esp" cx="0.5" cy="0.4"><stop offset="0" stopColor="#141A3A" /><stop offset="1" stopColor="#03040C" /></radialGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#d_esp)" />

      {/* CAPA 1: bosque cenital (copa → bosque) */}
      {capaBosque > 0 && <g>
        <Bosque s={s} ox={-deriva} oy={-deriva * 0.4} op={capaBosque} />
        {/* árbol protagonista con foco amarillo (0–7 s y vuelta al final) */}
        {(ms < 7600 || ms > 35800) && <g opacity={capaBosque}>
          <circle cx={540} cy={760} r={14 * s} fill="url(#d_foco)" opacity={0.8 + 0.2 * Math.sin(ms / 200)} />
          <Copa x={540} y={760} r={5.5 * s} c={1} />
        </g>}
        {/* estrellas que brotan de las copas (1,8–3,6 s y al final) */}
        {(ms > 1800 && ms < 5400) && Array.from({length: 24}, (_, i) => {const k = tw(ms, 1800 + i * 50, 300);
          return <g key={i} transform={`translate(${rnd(i) * 1080} ${rnd(i + 3) * 1700 + 100}) scale(${k * (0.6 + rnd(i) * 0.8)}) rotate(${ms / 10})`} opacity={interpolate(ms, [4800, 5400], [1, 0], cl)}>
            <path d="M0 -26 L6 -6 L26 0 L6 6 L0 26 L-6 6 L-26 0 L-6 -6Z" fill={NEON} /></g>;})}
        {/* contador del bosque */}
        {ms > 7200 && ms < 9200 && <text x={540} y={760} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={180} fill={NEON} opacity={tw(ms, 7300, 300)}>{miles(10000 * tw(ms, 7400, 1100))}</text>}
        {/* deforestación: filas que se vuelven tocones (25–29 s) */}
        {ms > 25200 && ms < 29000 && Array.from({length: 8}, (_, r) => {const k = tw(ms, 25600 + r * 220, 300);
          return <rect key={r} x={0} y={200 + r * 120} width={1080 * k} height={110} fill="#5A4636" opacity={0.92} />;})}
        {ms > 25200 && ms < 29000 && <text x={540} y={1180} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={110} fill={NEON} opacity={tw(ms, 27200, 300)}>−15.000 M / año</text>}
      </g>}

      {/* CAPA 2: la Tierra desde arriba (Amazonia → planeta entero) */}
      {capaGlobo > 0 && <g opacity={capaGlobo} transform={`translate(540 ${700 - (zGlobo - 1) * (670 - 700)}) scale(${zGlobo}) translate(-540 -670)`}>
        <circle cx={540} cy={700} r={420} fill="url(#d_mar)" />
        <path d={G.tierra} fill={VERDE1} />
        <ellipse cx={G.amazonas[0]} cy={G.amazonas[1] + 10} rx={90} ry={60} fill={NEON} opacity={0.55 * tw(ms, 9600, 600) * interpolate(ms, [12400, 13000], [1, 0.25], cl)} />
        {ms > 12600 && Array.from({length: 220}, (_, i) => {const a = rnd(i) * 6.28, r = Math.sqrt(rnd(i + 4)) * 400;
          return <circle key={i} cx={540 + Math.cos(a) * r} cy={700 + Math.sin(a) * r} r={2.4} fill={NEON} opacity={tw(ms, 12800 + i * 6, 200) * 0.75} />;})}
        <circle cx={540} cy={700} r={420} fill="url(#d_halo)" opacity={0.25} />
      </g>}
      {ms > 9400 && ms < 12600 && <text x={540} y={300} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={120} fill={NEON} opacity={tw(ms, 9800, 300)}>{miles(390 * tw(ms, 9900, 1000))}.000 M</text>}
      {ms > 12600 && ms < 16200 && <text x={540} y={300} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={150} fill={NEON} opacity={tw(ms, 13000, 300)}>3 BILLONES</text>}

      {/* CAPA 3: la Vía Láctea, también cenital */}
      {capaGal > 0 && <Galaxia ms={ms} sc={ms > 30000 ? 1.2 : zGal} op={capaGal} />}
      {ms > 17200 && ms < 21600 && <text x={540} y={1180} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={96} fill="#FFF6E0" opacity={tw(ms, 18400, 300)}>100.000–400.000 M</text>}

      {/* 21,6–25,2: 1 estrella rodeada de 30 copas */}
      {ms > 21600 && ms < 25300 && <g>
        {Array.from({length: 30}, (_, i) => {const a = (i / 30) * 6.28, r = 230 + (i % 2) * 110;
          return <g key={i} opacity={tw(ms, 21900 + i * 45, 200)}><Copa x={540 + Math.cos(a + ms / 4000) * r} y={760 + Math.sin(a + ms / 4000) * r} r={46} c={i} /></g>;})}
        <circle cx={540} cy={760} r={150} fill="url(#d_foco)" />
        <path d="M540 680 L560 740 L620 760 L560 780 L540 840 L520 780 L460 760 L520 740Z" fill={NEON} transform={`rotate(${ms / 20} 540 760)`} />
        <text x={540} y={300} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={140} fill={NEON} opacity={tw(ms, 22200, 300)}>×30</text>
      </g>}

      {/* 28,8–32,4: la mitad perdida — círculo de copas que se apaga por la mitad */}
      {ms > 28800 && ms < 32500 && <g>
        <rect width={1080} height={1920} fill="#06120C" opacity={0.85} />
        {Array.from({length: 120}, (_, i) => {const c = i % 12, r = Math.floor(i / 12), x = 150 + c * 70, y = 420 + r * 70, mitad = c < 6;
          return <Copa key={i} x={x} y={y} r={30} c={i} gris={mitad ? tw(ms, 29200 + r * 90, 400) : 0} />;})}
        <rect x={538} y={380} width={4} height={720} fill={NEON} />
        <text x={330} y={330} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={90} fill="#B9A890" opacity={tw(ms, 30400, 300)}>−46 %</text>
      </g>}
    </svg>
    <Subs ms={ms} subs={D.subs as any} acento={NEON} modo="caja" top={1320} tintaCaja="#121A08" />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.6) 100%)'}} />
  </AbsoluteFill>;
};
