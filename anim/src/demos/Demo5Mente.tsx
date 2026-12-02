// DEMO estilo 6 — Psicología y mente (minimalismo surrealista). Tema: por qué no puedes hacerte cosquillas a ti mismo. Sin voz ni música.
// Índigo profundo + violeta neón, cian y coral; silueta con conexiones luminosas, ondas que se cancelan, espejo, morphing y desenfoque.
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const VIO = '#B26BFF', CIAN = '#3EE6FF', CORAL = '#FF8A7A';
const WS = palabras([[0, '¿Por qué no puedes hacerte *cosquillas* a ti mismo?'], [6000, 'Tu *cerebelo* *predice* cada movimiento tuyo…'],
  [12000, '…y *cancela* la sensación antes de que llegue.'], [17800, 'Solo funcionan si vienen de *otro*.'], [21600, 'Inténtalo: *imposible*.']], 240);

const CABEZA = 'M380 1360 C380 1200 330 1120 320 1010 C290 780 420 620 610 620 C780 620 880 740 880 900 C880 960 900 1000 925 1040 C935 1060 915 1072 892 1076 C898 1105 892 1125 880 1135 C892 1160 880 1185 858 1195 C850 1255 800 1268 740 1258 L722 1360Z';

// onda: y = A·sin
const onda = (y0: number, amp: number, fase: number, color: string, w = 6, op = 1) => {
  const pts = Array.from({length: 61}, (_, i) => {const x = 90 + i * 15; return `${x},${y0 + Math.sin(i / 4 + fase) * amp * Math.sin((i / 60) * Math.PI)}`;}).join(' ');
  return <g><polyline points={pts} fill="none" stroke={color} strokeWidth={w * 3} opacity={0.25 * op} filter="url(#m_blur)" /><polyline points={pts} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" opacity={op} /></g>;
};

const Red: React.FC<{ms: number; on: number}> = ({ms, on}) => {
  const nodos = Array.from({length: 16}, (_, i) => [440 + rnd(i) * 380, 700 + rnd(i + 20) * 460]);
  return <g opacity={on}>{nodos.map(([x, y], i) => {const [x2, y2] = nodos[(i * 5 + 3) % 16], p = (ms / 900 + i / 16) % 1;
    return <g key={i}><line x1={x} y1={y} x2={x2} y2={y2} stroke={VIO} strokeWidth={2} opacity={0.5} />
      <circle cx={x + (x2 - x) * p} cy={y + (y2 - y) * p} r={5} fill={CIAN} />
      <circle cx={x} cy={y} r={7 + Math.sin(ms / 300 + i) * 2} fill={VIO} /></g>;})}</g>;
};

export const Demo5Mente: React.FC = () => {
  const ms = useMs();
  // fase de escena con fundidos/desenfoque hipnóticos
  const esc = ms < 6000 ? 0 : ms < 12000 ? 1 : ms < 17800 ? 2 : 3;
  const ini = [0, 6000, 12000, 17800][esc], blur = interpolate(ms - ini, [0, 500], [esc ? 18 : 0, 0], {...cl, easing: EASE.out});
  const zoom = 1 + (ms - ini) / 30000 + (esc === 1 ? 0.35 : 0);
  const mano = interpolate(ms, [800, 4800], [0, 1], {...cl, easing: EASE.inOut});
  // cerebelo: círculo que se transforma en ojo (morph por radios)
  const morph = tw(ms, 7600, 1400, EASE.inOut);
  const cancela = tw(ms, 13200, 2600, EASE.inOut), espejo = tw(ms, 18000, 900);
  const anillos = Array.from({length: 6}, (_, i) => ((ms / 4000) + i / 6) % 1);
  return <AbsoluteFill style={{background: '#0E0B2E'}}>
    <svg width={1080} height={1920} style={{position: 'absolute', filter: `blur(${blur}px)`}}>
      <defs>
        <radialGradient id="m_fondo" cx="0.5" cy="0.55"><stop offset="0" stopColor="#2A1F6B" /><stop offset="1" stopColor="#0B0926" /></radialGradient>
        <linearGradient id="m_cab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#3A2C8A" /><stop offset="1" stopColor="#1A1450" /></linearGradient>
        <filter id="m_blur"><feGaussianBlur stdDeviation={8} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="url(#m_fondo)" />
      {/* anillos hipnóticos infinitos */}
      {anillos.map((p, i) => <circle key={i} cx={540} cy={1000} r={60 + p * 900} fill="none" stroke={VIO} strokeWidth={3} opacity={0.18 * (1 - p)} />)}
      {/* formas flotantes de fondo (desenfocadas = profundidad) */}
      {Array.from({length: 7}, (_, i) => <rect key={i} x={rnd(i) * 1000} y={300 + rnd(i + 3) * 1400 + Math.sin(ms / 2000 + i) * 40} width={30 + rnd(i) * 60} height={30 + rnd(i) * 60}
        rx={8} fill={[VIO, CIAN, CORAL][i % 3]} opacity={0.18} filter="url(#m_blur)" transform={`rotate(${ms / 60 + i * 40} ${rnd(i) * 1000} ${300 + rnd(i + 3) * 1400})`} />)}

      <g transform={`translate(540 1000) scale(${zoom}) translate(-540 -1000)`}>
        {esc < 3 && <g opacity={esc === 2 ? 0.35 : 1}>
          <path d={CABEZA} fill="url(#m_cab)" />
          <Red ms={ms} on={esc === 0 ? 1 : 0.5} />
          {/* cerebelo → ojo que predice */}
          <g transform="translate(500 1080)">
            <ellipse rx={90 + morph * 40} ry={90 - morph * 45} fill={CIAN} opacity={0.2} filter="url(#m_blur)" />
            <ellipse rx={70 + morph * 40} ry={70 - morph * 35} fill="#1A1450" stroke={CIAN} strokeWidth={5} />
            <circle r={18 + morph * 10} fill={CIAN} opacity={morph} />
            {[0, 1, 2].map(k => <ellipse key={k} rx={(70 + morph * 40) * (0.3 + k * 0.25)} ry={(70 - morph * 35) * (0.3 + k * 0.25)} fill="none" stroke={VIO} strokeWidth={2} opacity={1 - morph} transform={`rotate(${ms / 20 + k * 30})`} />)}
          </g>
        </g>}
        {/* mano propia que se acerca a la cabeza */}
        {esc === 0 && <g transform={`translate(${1000 - mano * 160} ${1240 - mano * 60}) rotate(-20)`}>
          <rect x={0} y={-40} width={260} height={80} rx={40} fill={CORAL} opacity={0.9} />
          {[0, 1, 2].map(k => <rect key={k} x={-80} y={-40 + k * 28} width={110} height={22} rx={11} fill={CORAL} transform={`rotate(${Math.sin(ms / 120 + k) * 6 * mano} 30 ${-30 + k * 28})`} />)}
        </g>}
      </g>

      {/* escena 2-3: onda predicha (cian) y onda real (coral) que se cancelan */}
      {esc >= 1 && esc <= 2 && <g opacity={tw(ms, 9600, 600)}>
        {onda(1560, 90, ms / 200, CIAN, 6)}
        {onda(1560, 90 * (1 - cancela) * (esc === 2 ? 1 : 0), ms / 200 + Math.PI, CORAL, 6, esc === 2 ? 1 : 0)}
        {esc === 2 && onda(1560, 90 * (1 - cancela), ms / 200, '#FFFFFF', 4, 1)}
        <text x={540} y={1440} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={40} letterSpacing={6} fill={esc === 2 && cancela > 0.9 ? CORAL : CIAN}>{esc === 1 ? 'PREDICCIÓN' : cancela > 0.9 ? 'SEÑAL: 0' : 'PREDICCIÓN − REAL'}</text>
      </g>}

      {/* escena 4: espejo — dos siluetas, la mano de OTRO dispara la onda coral */}
      {esc === 3 && <g opacity={espejo}>
        <line x1={540} x2={540} y1={600} y2={1500} stroke={CIAN} strokeWidth={4} opacity={0.6} />
        <g transform="translate(540 0) scale(0.75) translate(-900 280)"><path d={CABEZA} fill="url(#m_cab)" /></g>
        <g transform="translate(540 0) scale(-0.75 0.75) translate(-900 280)"><path d={CABEZA} fill="#2A1F6B" opacity={0.85} /></g>
        <g transform={`translate(${760 - tw(ms, 19000, 1200) * 120} 1060) rotate(160)`}><rect x={0} y={-30} width={200} height={60} rx={30} fill={CORAL} /></g>
        {onda(1620, 130 * tw(ms, 20000, 400) * (1 + 0.3 * Math.sin(ms / 90)), ms / 80, CORAL, 7)}
        <text x={540} y={1460} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={64} fill={CORAL} opacity={tw(ms, 20200, 300)}>¡COSQUILLAS!</text>
      </g>}
    </svg>
    <Subs ms={ms} ws={WS} top={250} clave={VIO} color="#EDE8FF" />
    <Grain amount={0.05} />
  </AbsoluteFill>;
};
