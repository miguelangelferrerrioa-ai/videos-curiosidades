// DEMO estilo 3/4 — ¿Qué pasaría si…? (What If). Tema: ¿y si la Luna desapareciera? Sin voz ni música.
// Paleta que escala de tonos cotidianos (noche azul tranquila) a colores de alerta (naranja volcánico / rojo), camera shake en impactos.
import React from 'react';
import {AbsoluteFill, interpolate, interpolateColors} from 'remotion';
import {useMs, EASE, Grain, Vignette} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd} from './kit';

const WS = palabras([[0, '¿Y si la *Luna* desapareciera *ahora*?'], [6000, 'Las *mareas* caerían a *un* *tercio*.'], [9600, 'Media vida marina, *sin* *hogar*.'],
  [12600, 'El eje de la Tierra empezaría a *tambalearse*…'], [16200, '…*glaciaciones* y *desiertos* extremos.'], [20200, 'Y las noches serían *totalmente* *negras*.']]);

// cielo: azul nocturno → naranja → rojo según la escalada
const cielo = (ms: number) => [interpolateColors(ms, [0, 5000, 12000, 18000], ['#1B2A5E', '#1B2A5E', '#5A2A4A', '#8A1F1F']),
  interpolateColors(ms, [0, 5000, 12000, 18000], ['#3C5AA8', '#3C5AA8', '#C2562F', '#FF6A2A'])];

const shake = (ms: number, at: number, dur = 900, amp = 34) => {const k = interpolate(ms, [at, at + dur], [1, 0], cl); return k <= 0 || ms < at ? [0, 0] : [Math.sin(ms / 23) * amp * k, Math.cos(ms / 29) * amp * k];};

// ESCENA 1-2: playa de noche con la Luna; la Luna estalla en luz y desaparece; el mar baja
const Playa: React.FC<{ms: number}> = ({ms}) => {
  const [c1, c2] = cielo(ms), boom = 4600;
  const luna = ms < boom ? 1 : 0, flash = interpolate(ms, [boom, boom + 150, boom + 1400], [0, 1, 0], cl);
  const onda = (ms - boom) / 1400, nivel = interpolate(ms, [6400, 9000], [0, 1], {...cl, easing: EASE.inOut});
  const marY = 1250 + nivel * 230, zoom = 1 + ms / 40000;
  const [sx, sy] = shake(ms, boom);
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <defs>
      <linearGradient id="q_cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={c1} /><stop offset="1" stopColor={c2} /></linearGradient>
      <radialGradient id="q_luna"><stop offset="0" stopColor="#FFF6DA" /><stop offset="1" stopColor="#E7D9B5" /></radialGradient>
      <radialGradient id="q_halo"><stop offset="0" stopColor="#FFF6DA" stopOpacity={0.5} /><stop offset="1" stopColor="#FFF6DA" stopOpacity={0} /></radialGradient>
      <linearGradient id="q_mar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1C7A9C" /><stop offset="1" stopColor="#0B2F4F" /></linearGradient>
    </defs>
    <g transform={`translate(${sx} ${sy}) translate(540 1000) scale(${zoom}) translate(-540 -1000)`}>
      <rect x={-100} y={-100} width={1280} height={2120} fill="url(#q_cielo)" />
      {Array.from({length: 60}, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 50) * 1000} r={1.5 + rnd(i + 7) * 2.5} fill="#fff" opacity={(0.4 + 0.6 * Math.abs(Math.sin(ms / 700 + i))) * interpolate(ms, [12000, 16000], [1, 0.3], cl)} />)}
      {luna > 0 && <g transform={`translate(${720} ${560 + Math.sin(ms / 1200) * 8})`}>
        <circle r={260} fill="url(#q_halo)" /><circle r={120} fill="url(#q_luna)" />
        {[[-40, -30, 22], [30, 20, 30], [-10, 55, 14], [50, -45, 12]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#CFC09A" opacity={0.7} />)}
      </g>}
      {/* onda expansiva + partículas */}
      {ms >= boom && onda < 1.5 && <g transform="translate(720 560)">
        {[0, 0.2, 0.4].map(d => <circle key={d} r={Math.max(0, onda - d) * 900} fill="none" stroke="#FFF2C4" strokeWidth={30 * (1 - Math.min(1, onda))} opacity={1 - Math.min(1, onda)} />)}
        {Array.from({length: 40}, (_, i) => {const a = rnd(i) * Math.PI * 2, v = 300 + rnd(i + 9) * 700, d = Math.min(1.5, onda) * v;
          return <circle key={i} cx={Math.cos(a) * d} cy={Math.sin(a) * d} r={4 + rnd(i + 3) * 8} fill={rnd(i) > 0.5 ? '#FFE7A0' : '#FF9A4A'} opacity={1 - Math.min(1, onda / 1.4)} />;})}
      </g>}
      {/* marca de nivel de marea */}
      <g opacity={tw(ms, 6200, 400)}>
        <line x1={80} x2={1000} y1={1250} y2={1250} stroke="#FFFFFF" strokeWidth={4} strokeDasharray="18 14" opacity={0.7} />
        <text x={140} y={1230} fontFamily='"Inter Display", Inter' fontWeight={800} fontSize={34} fill="#fff">MAREA DE HOY</text>
        <line x1={960} x2={960} y1={1250} y2={marY} stroke="#FFD23F" strokeWidth={6} />
        <text x={940} y={(1250 + marY) / 2 + 12} textAnchor="end" fontFamily='"Inter Display", Inter' fontWeight={900} fontSize={54} fill="#FFD23F">−⅔</text>
      </g>
      {/* mar con olas que respiran */}
      <path d={`M-100 ${marY} ${Array.from({length: 14}, (_, i) => `Q${i * 100 - 50} ${marY - 22 + Math.sin(ms / 400 + i) * 10} ${i * 100} ${marY}`).join(' ')} L1180 2100 L-100 2100Z`} fill="url(#q_mar)" />
      {luna > 0 && <rect x={660} y={marY + 20} width={120} height={500} fill="#FFF6DA" opacity={0.12} />}
      {/* arena */}
      <path d={`M-100 1700 Q540 ${1600 - nivel * 60} 1180 1680 L1180 2100 L-100 2100Z`} fill="#D8B27A" />
      {nivel > 0 && Array.from({length: 7}, (_, i) => <ellipse key={i} cx={120 + i * 140} cy={1560 - nivel * 40 + rnd(i) * 40} rx={22} ry={9} fill="#FF7A5A" opacity={nivel} transform={`rotate(${rnd(i) * 40 - 20} ${120 + i * 140} 1560)`} />)}
    </g>
    <rect width={1080} height={1920} fill="#FFF8E0" opacity={flash * 0.85} />
  </svg>;
};

// ESCENA 3: la Tierra desde el espacio con el eje tambaleándose; el clima se vuelve extremo
const Tierra: React.FC<{ms: number}> = ({ms}) => {
  const t = ms - 12000, k = tw(ms, 12400, 5000, EASE.inOut);
  const eje = 23 + Math.sin(t / 500) * (8 + 30 * k), [sx, sy] = shake(ms, 16000, 1200, 22), z = 1 + t / 30000;
  const hielo = interpolate(ms, [15800, 18000], [0.25, 0.55], cl), desierto = interpolate(ms, [15800, 18000], [0, 1], cl);
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <defs>
      <radialGradient id="q_esp" cx="0.5" cy="0.5"><stop offset="0" stopColor={interpolateColors(ms, [12000, 18000], ['#1A1F44', '#4A1010'])} /><stop offset="1" stopColor="#07060F" /></radialGradient>
      <radialGradient id="q_mar2" cx="0.35" cy="0.35"><stop offset="0" stopColor="#4C8BF5" /><stop offset="1" stopColor="#173C8C" /></radialGradient>
      <radialGradient id="q_sombra" cx="0.3" cy="0.3"><stop offset="0.55" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#000" stopOpacity={0.55} /></radialGradient>
      <clipPath id="q_globo"><circle r={330} /></clipPath>
    </defs>
    <rect width={1080} height={1920} fill="url(#q_esp)" />
    <g transform={`translate(${540 + sx} ${1050 + sy}) scale(${z}) rotate(${eje})`}>
      <line x1={0} x2={0} y1={-480} y2={480} stroke="#FFD23F" strokeWidth={6} strokeDasharray="20 14" />
      <circle r={350} fill="#6FB6FF" opacity={0.15} />
      <g clipPath="url(#q_globo)">
        <circle r={330} fill="url(#q_mar2)" />
        {/* continentes que pasan (giro) */}
        {[0, 1].map(rep => <g key={rep} transform={`translate(${((t / 12) % 900) - 450 - rep * 900} 0)`}>
          <path d="M-200 -160 q80 -60 160 -10 q40 60 -20 120 q-60 80 -40 160 q-90 -20 -110 -130 q-40 -80 10 -140Z" fill={interpolateColors(desierto, [0, 1], ['#3FA866', '#D9973E'])} />
          <path d="M120 -120 q120 -40 200 30 q30 90 -60 110 q-30 60 20 140 q-120 10 -150 -90 q-60 -100 -10 -190Z" fill={interpolateColors(desierto, [0, 1], ['#4CB873', '#E38A3A'])} />
          <path d="M520 -200 q100 20 120 120 q-80 120 -140 60 q-60 -90 20 -180Z" fill="#3FA866" />
        </g>)}
        <ellipse cx={0} cy={-330} rx={360} ry={330 * hielo * 1.3} fill="#F2F8FF" opacity={0.95} />
        <ellipse cx={0} cy={330} rx={360} ry={330 * hielo * 1.3} fill="#F2F8FF" opacity={0.95} />
        <circle r={330} fill="url(#q_sombra)" />
      </g>
    </g>
    <g opacity={tw(ms, 13000, 400)} fontFamily='"Inter Display", Inter' fontWeight={900} textAnchor="middle">
      <text x={540} y={1620} fontSize={120} fill="#FFD23F">{Math.round(Math.abs(eje))}°</text>
      <text x={540} y={1680} fontSize={36} fill="#fff" letterSpacing={6}>INCLINACIÓN DEL EJE</text>
    </g>
  </svg>;
};

// ESCENA 4: noche negra total, solo estrellas; al final la Luna vuelve a asomar (bucle)
const Negra: React.FC<{ms: number}> = ({ms}) => {
  const z = 1 + (ms - 19500) / 20000, vuelve = tw(ms, 23200, 800);
  return <svg width={1080} height={1920} style={{position: 'absolute'}}>
    <rect width={1080} height={1920} fill="#04040A" />
    <g transform={`translate(540 960) scale(${z}) translate(-540 -960)`}>
      {Array.from({length: 220}, (_, i) => <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 300) * 1920} r={0.8 + rnd(i + 7) * 2.4} fill="#fff" opacity={0.3 + 0.7 * Math.abs(Math.sin(ms / 900 + i))} />)}
      <path d="M0 1500 Q300 1440 540 1480 Q800 1520 1080 1460 L1080 1920 L0 1920Z" fill="#000" />
      <g transform="translate(320 1480)"><rect x={-6} y={-90} width={12} height={90} fill="#000" /><circle cx={0} cy={-110} r={22} fill="#000" /></g>
      {vuelve > 0 && <circle cx={720} cy={560} r={120} fill="#FFF6DA" opacity={vuelve} />}
    </g>
  </svg>;
};

export const Demo3QuePasaria: React.FC = () => {
  const ms = useMs();
  return <AbsoluteFill style={{background: '#000'}}>
    {ms < 12000 && <Playa ms={ms} />}
    {ms >= 12000 && ms < 19500 && <Tierra ms={ms} />}
    {ms >= 19500 && <Negra ms={ms} />}
    <AbsoluteFill style={{background: '#fff', opacity: interpolate(ms, [12000, 12250], [0.6, 0], cl) * (ms >= 12000 ? 1 : 0) + interpolate(ms, [19500, 19800], [0.4, 0], cl) * (ms >= 19500 ? 1 : 0)}} />
    <Subs ms={ms} ws={WS} top={250} clave={ms < 12000 ? '#FFD23F' : '#FF6A2A'} />
    <Vignette />
    <Grain amount={0.05} />
  </AbsoluteFill>;
};
