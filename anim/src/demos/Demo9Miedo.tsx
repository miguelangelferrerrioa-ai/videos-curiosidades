// DEMO estilo 10 — Miedo y casos reales (noir minimalista). Tema: el incidente del paso Dyatlov (1959). Sin voz ni música.
// Negros, gris humo, azul noche y UN rojo apagado; linterna, niebla, grano alto, cámara lenta y tensa, subtítulos secos sin rebote.
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {useMs, EASE, Grain} from '../lib/motion';
import {Subs, palabras, tw, cl, rnd, SANS} from './kit';

const ROJO = '#9E2B2B', FRIO = '#DDE6F0';
const WS = palabras([[0, '1959. *Nueve* excursionistas en los Urales.'], [5400, 'Su tienda apareció *rajada*… desde *dentro*.'],
  [11200, 'Huyeron *descalzos* a *−30* *grados*.'], [16200, 'Ninguno volvió.'], [18600, 'Aún nadie sabe *de* *qué* huían.']], 300);

const Niebla: React.FC<{ms: number; y: number; op?: number}> = ({ms, y, op = 0.5}) => <g filter="url(#n_niebla)" opacity={op}>
  {Array.from({length: 6}, (_, i) => <ellipse key={i} cx={((i * 260 + ms / (30 + i * 6)) % 1600) - 260} cy={y + Math.sin(i) * 60} rx={340} ry={70} fill="#8A97A8" opacity={0.35} />)}
</g>;

// tienda a contraluz
const Tienda: React.FC<{ms: number; corte: number}> = ({ms, corte}) => <g>
  <path d="M-260 0 L0 -190 L260 0Z" fill="#141A24" />
  <path d="M0 -190 L60 0 L-60 0Z" fill="#0C1018" />
  <path d="M-260 0 L0 -190 L-30 -186 L-280 0Z" fill="#2A3442" />
  {/* el corte, en el único color de tensión */}
  {corte > 0 && <path d={`M120 ${-100} L${120 + 70 * corte} ${-100 + 80 * corte}`} stroke={ROJO} strokeWidth={9} strokeLinecap="round" />}
  {corte > 0 && <path d={`M150 ${-120} L${150 + 60 * Math.max(0, corte - 0.3) / 0.7} ${-120 + 70 * Math.max(0, corte - 0.3) / 0.7}`} stroke={ROJO} strokeWidth={7} strokeLinecap="round" />}
  <ellipse cx={0} cy={6} rx={300} ry={18} fill="#000" opacity={0.6} />
</g>;

export const Demo9Miedo: React.FC = () => {
  const ms = useMs();
  const esc = ms < 5400 ? 0 : ms < 11200 ? 1 : ms < 18400 ? 2 : 3;
  const ini = [0, 5400, 11200, 18400][esc], fade = interpolate(ms - ini, [0, 600], [esc ? 1 : 0, 0], cl);
  // parpadeo sutil de la linterna
  const parp = 0.85 + 0.15 * Math.sin(ms / 90) * Math.sin(ms / 37) + (Math.floor(ms / 1700) % 5 === 0 && (ms % 1700) < 90 ? -0.5 : 0);
  const barrido = Math.sin(ms / 1600) * 0.35;
  return <AbsoluteFill style={{background: '#06080C'}}>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <linearGradient id="n_cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#05070B" /><stop offset="1" stopColor="#141C2A" /></linearGradient>
        <radialGradient id="n_haz" cx="0" cy="0.5" r="1"><stop offset="0" stopColor={FRIO} stopOpacity={0.45} /><stop offset="1" stopColor={FRIO} stopOpacity={0} /></radialGradient>
        <radialGradient id="n_foco"><stop offset="0" stopColor={FRIO} stopOpacity={0.35} /><stop offset="1" stopColor={FRIO} stopOpacity={0} /></radialGradient>
        <filter id="n_niebla"><feGaussianBlur stdDeviation={30} /></filter>
        <filter id="n_suave"><feGaussianBlur stdDeviation={3} /></filter>
      </defs>
      <rect width={1080} height={1920} fill="url(#n_cielo)" />
      {/* nieve cayendo */}
      {Array.from({length: 70}, (_, i) => {const p = ((ms / (6000 + rnd(i) * 5000)) + rnd(i + 4)) % 1;
        return <circle key={i} cx={(rnd(i + 9) * 1180 + Math.sin(ms / 900 + i) * 30 - p * 120) % 1080} cy={p * 1960 - 20} r={1.5 + rnd(i) * 2.5} fill={FRIO} opacity={0.5} />;})}

      {esc <= 1 && (() => {
        const z = esc === 0 ? 1 + ms / 30000 : 1.6 + (ms - 5400) / 9000; // acercamiento lento y tenso
        const corte = tw(ms, 7600, 2200, EASE.inOut);
        return <g transform={`translate(540 1300) scale(${z}) translate(-540 -1300)`}>
          <path d="M-100 900 L420 640 L700 760 L1180 560 L1180 1300 L-100 1300Z" fill="#0E131C" />
          <path d="M-100 1220 Q540 1120 1180 1260 L1180 2000 L-100 2000Z" fill="#2C3644" />
          <path d="M-100 1220 Q540 1120 1180 1260" stroke="#4A5668" strokeWidth={6} fill="none" />
          <g transform="translate(540 1232)"><Tienda ms={ms} corte={esc === 1 ? corte : 0} /></g>
          {/* haz de linterna que barre */}
          <g transform={`translate(-40 1500) rotate(${-25 + barrido * 30})`} opacity={parp}>
            <path d="M0 0 L1300 -260 L1300 260Z" fill="url(#n_haz)" />
          </g>
          <circle cx={540 + barrido * 400} cy={1200} r={260} fill="url(#n_foco)" opacity={parp * 0.7} />
          <Niebla ms={ms} y={1260} op={0.55} />
        </g>;
      })()}

      {esc === 2 && (() => {
        const z = 1 + (ms - 11200) / 14000, huellas = tw(ms, 11400, 4600, EASE.linear || ((x: number) => x));
        return <g transform={`translate(540 960) scale(${z}) translate(-540 -960)`}>
          <rect width={1080} height={1920} fill="#1F2733" />
          {Array.from({length: 22}, (_, i) => {const f = i / 22, on = f < huellas, x = 540 + Math.sin(f * 7) * 160 + (i % 2 ? 26 : -26), y = 1900 - f * 1500;
            return on && <g key={i} transform={`translate(${x} ${y}) rotate(${Math.cos(f * 7) * 25}) scale(${1 - f * 0.6})`} filter="url(#n_suave)">
              <ellipse rx={22} ry={44} fill="#0B0F16" opacity={0.85} />{[0, 1, 2, 3, 4].map(k => <circle key={k} cx={-16 + k * 8} cy={-52} r={5} fill="#0B0F16" opacity={0.85} />)}</g>;})}
          <circle cx={540} cy={960} r={700} fill="url(#n_foco)" opacity={parp * 0.5} />
          <Niebla ms={ms} y={500} op={0.7} />
          <g fontFamily={SANS} fontWeight={900} textAnchor="middle" opacity={tw(ms, 12400, 200)}>
            <text x={540} y={1560} fontSize={190} fill={FRIO}>−30 ºC</text>
          </g>
        </g>;
      })()}

      {esc === 3 && (() => {
        const z = 1.05 + (ms - 18400) / 20000, sello = tw(ms, 19600, 120);
        return <g transform={`translate(540 1000) scale(${z}) translate(-540 -1000)`}>
          <rect width={1080} height={1920} fill="#0A0D12" />
          {/* expediente oscuro */}
          <g transform="translate(150 640) rotate(-3)">
            <rect width={780} height={820} rx={10} fill="#2A2F36" />
            <rect x={0} y={-40} width={300} height={60} rx={10} fill="#2A2F36" />
            <text x={40} y={90} fontFamily='"DejaVu Sans Mono", monospace' fontSize={34} fill="#9AA3AE">EXPEDIENTE N.º 1959-02</text>
            {Array.from({length: 9}, (_, i) => <rect key={i} x={40} y={140 + i * 46} width={(0.5 + rnd(i) * 0.45) * 700} height={14} fill="#4A525C" />)}
            {[0, 1, 2].map(i => <rect key={'f' + i} x={40 + i * 240} y={570} width={210} height={200} fill="#1A1E24" />)}
            {[0, 1, 2].map(i => <g key={'s' + i} transform={`translate(${145 + i * 240} 700)`}><circle cy={-40} r={34} fill="#3A414A" /><path d="M-60 70 Q0 -20 60 70Z" fill="#3A414A" /></g>)}
            {sello > 0 && <g transform={`translate(400 360) rotate(-14) scale(${1.6 - 0.6 * sello})`} opacity={sello}>
              <rect x={-300} y={-70} width={600} height={140} rx={12} fill="none" stroke={ROJO} strokeWidth={10} />
              <text y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={66} fill={ROJO} letterSpacing={4}>SIN RESOLVER</text>
            </g>}
          </g>
          <rect width={1080} height={1920} fill="#000" opacity={interpolate(ms, [22600, 24000], [0, 0.85], cl)} />
          <Niebla ms={ms} y={1500} op={0.4} />
        </g>;
      })()}
    </svg>
    <AbsoluteFill style={{background: '#000', opacity: fade}} />
    <Subs ms={ms} ws={WS} top={250} rebote={false} color={FRIO} clave="#C0392B" size={84} sombra="0 4px 14px #000" />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,.8) 100%)'}} />
    <Grain amount={0.11} />
  </AbsoluteFill>;
};
