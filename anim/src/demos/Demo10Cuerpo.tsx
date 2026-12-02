// DEMO estilo 3 — Cuerpo humano (Kurzgesagt, vectorial complejo). Tema: tu estómago renueva su pared cada pocos días. Sin voz ni música.
// Cero contornos, degradados radiales profundos, púrpuras, rosas neón, azules eléctricos y verdes biológicos; todo late, flota o parpadea.
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const ROSA = '#FF4F9A', VERDE = '#7CFF6B', AZUL = '#3FA9FF', PURP = '#2A1550';
const WS = palabras([[0, 'Tu *estómago* podría *digerirse* a sí mismo.'], [5200, 'Su *ácido* llega a pH *1,5*.'], [8200, 'Lo protege una capa de *moco*…'],
  [11600, '…pero aun así, sus células *mueren*.'], [14600, 'Así que renueva su pared cada *3* *a* *5* *días*.'], [19600, 'Un estómago *nuevo* cada *semana*.']], 240);

const ESTOMAGO = 'M330 700 C 300 620 380 560 440 600 C 520 650 560 700 640 700 C 780 700 860 820 840 980 C 820 1160 680 1300 520 1280 C 400 1265 330 1200 300 1120 C 280 1060 300 1000 340 980 C 400 950 420 900 400 860 C 380 820 350 760 330 700Z';

const Celula: React.FC<{x: number; y: number; ms: number; i: number; vida: number; nueva?: number}> = ({x, y, ms, i, vida, nueva = 1}) => {
  const parp = ((ms + i * 700) % 4200) < 130 ? 0.15 : 1, resp = 1 + Math.sin(ms / 600 + i) * 0.03;
  const col = vida > 0.5 ? 'url(#k_cel)' : 'url(#k_celgris)';
  return <g transform={`translate(${x} ${y + Math.sin(ms / 800 + i) * 4}) scale(${resp * nueva})`} opacity={Math.max(0, vida)}>
    <ellipse cx={0} cy={92} rx={70} ry={12} fill="#120830" opacity={0.4} />
    <rect x={-62} y={-80} width={124} height={170} rx={50} fill={col} />
    <circle cx={0} cy={-10} r={26} fill="#9B2E8C" opacity={0.6} />
    <ellipse cx={-14} cy={-30} rx={16} ry={10} fill="#FFFFFF" opacity={0.25} />
    {vida > 0.5 ? [-1, 1].map(k => <ellipse key={k} cx={k * 20} cy={30} rx={7} ry={9 * parp} fill="#2A0F3A" />)
      : [-1, 1].map(k => <path key={k} d={`M${k * 20 - 7} 24 l14 12 M${k * 20 + 7} 24 l-14 12`} stroke="#2A0F3A" strokeWidth={4} />)}
  </g>;
};

export const Demo10Cuerpo: React.FC = () => {
  const ms = useMs(), f = useCurrentFrame();
  const esc = ms < 8000 ? 0 : ms < 19400 ? 1 : 2;
  const zIn = interpolate(ms, [7000, 8000], [1, 9], {...cl, easing: EASE.in});
  const latido = 1 + Math.sin(ms / 500) * 0.025;
  return <AbsoluteFill style={{background: PURP}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="k_bg" cx="0.5" cy="0.45"><stop offset="0" stopColor="#4A1F7A" /><stop offset="1" stopColor="#140A2E" /></radialGradient>
        <radialGradient id="k_est" cx="0.4" cy="0.35"><stop offset="0" stopColor="#FF7FB5" /><stop offset="0.7" stopColor="#E23D86" /><stop offset="1" stopColor="#9C1F64" /></radialGradient>
        <radialGradient id="k_acido" cx="0.5" cy="0.6"><stop offset="0" stopColor="#B6FF5A" /><stop offset="1" stopColor="#3FCB4A" /></radialGradient>
        <radialGradient id="k_cel" cx="0.35" cy="0.3"><stop offset="0" stopColor="#FF9CC8" /><stop offset="1" stopColor="#E0447F" /></radialGradient>
        <radialGradient id="k_celgris" cx="0.35" cy="0.3"><stop offset="0" stopColor="#B59AB0" /><stop offset="1" stopColor="#6E5670" /></radialGradient>
        <linearGradient id="k_moco" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={AZUL} stopOpacity={0.25} /><stop offset="1" stopColor={AZUL} stopOpacity={0.6} /></linearGradient>
        <filter id="k_glow"><feGaussianBlur stdDeviation={14} /></filter>
        <clipPath id="k_clip"><path d={ESTOMAGO} /></clipPath>
      </defs>
      <rect width={1080} height={1920} fill="url(#k_bg)" />
      {/* partículas flotantes de fondo */}
      {Array.from({length: 26}, (_, i) => <circle key={i} cx={rnd(i) * 1080 + Math.sin(ms / 2000 + i) * 30} cy={(rnd(i + 5) * 1920 - ms / (20 + rnd(i) * 30)) % 1920 + (rnd(i + 5) * 1920 - ms / (20 + rnd(i) * 30) < 0 ? 1920 : 0)}
        r={3 + rnd(i + 2) * 7} fill={[ROSA, AZUL, VERDE][i % 3]} opacity={0.25} />)}

      {(esc === 0 || esc === 2) && (() => {
        const z = esc === 0 ? zIn * (1 + ms / 40000) : interpolate(ms, [19400, 20400], [5, 1], {...cl, easing: EASE.out});
        const silueta = esc === 2 ? tw(ms, 19800, 800) : 0;
        return <g transform={`translate(560 1000) scale(${z}) translate(-560 -1000)`}>
          {/* silueta del cuerpo (aparece al alejarse) */}
          <g opacity={silueta}><circle cx={560} cy={-120} r={240} fill="#3A1C66" /><rect x={160} y={120} width={800} height={1700} rx={300} fill="#3A1C66" /></g>
          <g transform={`translate(560 990) scale(${latido}) translate(-560 -990)`}>
            <path d={ESTOMAGO} fill="#E23D86" opacity={0.4} filter="url(#k_glow)" transform="translate(0 30)" />
            <path d={ESTOMAGO} fill="url(#k_est)" />
            <g clipPath="url(#k_clip)">
              {/* ácido verde con oleaje y burbujas */}
              <path d={`M200 ${1060 + Math.sin(ms / 400) * 12} ${Array.from({length: 8}, (_, i) => `Q${250 + i * 100} ${1040 + Math.sin(ms / 300 + i) * 16} ${300 + i * 100} ${1060}`).join(' ')} L900 1400 L200 1400Z`} fill="url(#k_acido)" />
              {Array.from({length: 14}, (_, i) => {const p = ((ms / (1500 + rnd(i) * 1500)) + rnd(i + 2)) % 1;
                return <circle key={i} cx={360 + rnd(i + 7) * 420} cy={1260 - p * 220} r={6 + rnd(i) * 12} fill="#E7FFB0" opacity={0.7 * (1 - p)} />;})}
              <ellipse cx={470} cy={780} rx={110} ry={50} fill="#FFFFFF" opacity={0.18} transform="rotate(-20 470 780)" />
            </g>
          </g>
          <g fontFamily={SANS} fontWeight={900} opacity={esc === 0 ? tw(ms, 5200, 300) * interpolate(ms, [6800, 7200], [1, 0], cl) : 0}>
            <rect x={640} y={1300} width={300} height={130} rx={65} fill={VERDE} />
            <text x={790} y={1388} textAnchor="middle" fontSize={64} fill="#143A12">pH 1,5</text>
          </g>
        </g>;
      })()}

      {esc === 1 && (() => {
        const t = ms - 8000, z = interpolate(t, [0, 900], [0.6, 1], {...cl, easing: EASE.out}) * (1 + t / 50000), muere = tw(ms, 11800, 1400);
        return <g transform={`translate(540 1100) scale(${z}) translate(-540 -1100)`}>
          {/* ácido arriba */}
          <rect x={-500} y={-700} width={2080} height={1420} fill="url(#k_acido)" opacity={0.9} />
          {Array.from({length: 22}, (_, i) => {const p = ((ms / (1200 + rnd(i) * 1300)) + rnd(i + 1)) % 1;
            return <circle key={i} cx={rnd(i + 3) * 1080} cy={720 - p * 400} r={8 + rnd(i) * 16} fill="#E7FFB0" opacity={0.8 * (1 - p)} />;})}
          {/* gotas de ácido que atacan */}
          {Array.from({length: 6}, (_, i) => {const p = ((ms / 1800) + i / 6) % 1; return <circle key={'g' + i} cx={120 + i * 170} cy={700 + p * 180} r={14} fill={VERDE} opacity={1 - p} />;})}
          {/* capa de moco (azul eléctrico, ondula) */}
          <path d={`M-500 ${760 + Math.sin(ms / 500) * 10} ${Array.from({length: 13}, (_, i) => `Q${-420 + i * 160} ${740 + Math.sin(ms / 400 + i) * 18} ${-340 + i * 160} 760`).join(' ')} L1580 920 L-500 920Z`} fill="url(#k_moco)" opacity={tw(ms, 8200, 600)} />
          <text x={540} y={860} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill="#FFFFFF" opacity={tw(ms, 8400, 400) * interpolate(ms, [11400, 11800], [1, 0], cl)}>MOCO</text>
          {/* fila de células del epitelio */}
          {Array.from({length: 9}, (_, i) => {const x = -100 + i * 160, vieja = i % 2 === 0 ? 1 - muere * 0.8 : 1;
            const salida = i % 2 === 0 ? interpolate(ms, [13200, 14200], [0, -260], {...cl, easing: EASE.in}) : 0;
            return <g key={i}>
              <g transform={`translate(0 ${salida})`} opacity={i % 2 === 0 ? interpolate(ms, [13400, 14200], [1, 0], cl) : 1}><Celula x={x} y={1010} ms={ms} i={i} vida={vieja} /></g>
              {i % 2 === 0 && (() => {const sp = spring({frame: f - ((14000 + i * 120) / 1000) * 30, fps: 30, config: {damping: 10, stiffness: 140}});
                return sp > 0.01 && <Celula x={x} y={1010 + (1 - sp) * 260} ms={ms} i={i + 20} vida={1} nueva={Math.max(0.01, sp)} />;})()}
            </g>;})}
          {/* tejido de abajo */}
          <rect x={-500} y={1110} width={2080} height={1700} fill="#7A1F5C" />
          {Array.from({length: 10}, (_, i) => <circle key={i} cx={40 + i * 110} cy={1260 + Math.sin(ms / 700 + i) * 10} r={40} fill="#9C2E74" />)}
          <g fontFamily={SANS} fontWeight={900} textAnchor="middle" opacity={tw(ms, 14800, 400)}>
            <text x={540} y={1520} fontSize={170} fill={ROSA}>3–5 días</text>
          </g>
        </g>;
      })()}
    </svg>
    <AbsoluteFill style={{background: '#FFFFFF', opacity: interpolate(ms, [7700, 8000, 8300], [0, 0.6, 0], cl) + interpolate(ms, [19300, 19500, 19800], [0, 0.5, 0], cl)}} />
    <Subs ms={ms} ws={WS} top={240} clave="#FFE14D" sombra="0 4px 20px rgba(20,5,40,.9)" />
    <Grain amount={0.04} />
  </AbsoluteFill>;
};
