// Ilustraciones SVG del vídeo 09 (epidemia de baile, Estrasburgo 1518): plaza medieval con casas de entramado y catedral,
// bailarín (Persona que se balancea y alza los brazos), escenario con músicos, santuario en la montaña, zapatos rojos, iconos.
import React from 'react';
import {PAL, Persona, Sombra} from './arte';

const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

export const FondoPlaza: React.FC<{t: number; noche?: number}> = ({t, noche = 0}) => <g>
  <rect width={1080} height={1920} fill={noche ? '#14163A' : '#3A2766'} />
  <circle cx={820} cy={330} r={80} fill={noche ? '#FFE6F2' : '#FFB534'} opacity={0.85} filter="url(#glow)" />
  {/* catedral de Estrasburgo: torre única con aguja */}
  <g fill="#5B3A9E"><rect x={430} y={420} width={220} height={700} /><path d="M440 420 L540 80 L640 420Z" /><rect x={330} y={700} width={420} height={420} /></g>
  <g fill="#3B2470">{[0, 1, 2].map(i => <rect key={i} x={460 + i * 60} y={520} width={30} height={90} rx={15} />)}<circle cx={540} cy={800} r={70} /></g>
  {/* casas de entramado a los lados */}
  {[[-40, 760, '#FF8FB8'], [170, 840, '#FFD9A8'], [790, 820, '#9FE0FF'], [960, 760, '#FFB3CF']].map(([x, y, c], i) =>
    <g key={i}><path d={`M${x} ${y} L${(x as number) + 110} ${(y as number) - 140} L${(x as number) + 220} ${y}Z`} fill="#3B2470" />
      <rect x={x as number} y={y as number} width={220} height={1180 - (y as number) + 300} fill={c as string} opacity={0.85} />
      {[0, 1, 2].map(k => <rect key={k} x={x as number} y={(y as number) + 90 + k * 120} width={220} height={14} fill="#5A1E3C" opacity={0.7} />)}
      <path d={`M${x} ${(y as number) + 104} L${(x as number) + 220} ${(y as number) + 224} M${(x as number) + 220} ${(y as number) + 104} L${x} ${(y as number) + 224}`} stroke="#5A1E3C" strokeWidth={12} opacity={0.6} />
      {[0, 1].map(k => <rect key={k} x={(x as number) + 40 + k * 100} y={(y as number) + 130} width={40} height={60} rx={8} fill={PAL.amar} opacity={0.5 + 0.3 * Math.sin(t / 700 + i + k)} />)}</g>)}
  <rect x={0} y={1420} width={1080} height={500} fill="#5B3A9E" />
  {Array.from({length: 40}, (_, i) => <rect key={i} x={(i % 8) * 140 - 20 + (Math.floor(i / 8) % 2) * 70} y={1440 + Math.floor(i / 8) * 95} width={120} height={80} rx={14} fill="#4A3384" />)}
</g>;

// persona que baila: rebote, giro y brazos arriba/abajo; ritmo en ms por paso
export const Bailarin: React.FC<{t: number; x: number; y: number; s?: number; ritmo?: number; ropa?: string; piel?: number; pelo?: string; peinado?: number; fase?: number; cansado?: number}> =
  ({t, x, y, s = 1, ritmo = 420, ropa = PAL.rosa, piel = 0, pelo = '#2A1B4F', peinado = 1, fase = 0, cansado = 0}) => {
  const ph = t / ritmo + fase, bote = Math.abs(Math.sin(ph * Math.PI)) * 40 * (1 - cansado * 0.7), giro = Math.sin(ph * Math.PI) * 12 * (1 - cansado);
  return <g transform={`translate(${x} ${y - bote * s}) rotate(${giro + cansado * 70} 0 ${300 * s}) translate(${-x} ${-y})`}>
    <Persona x={x} y={y} s={s} sentado={false} ropa={ropa} piel={piel} pelo={pelo} peinado={peinado} yawn={0.5 + 0.5 * Math.sin(ph * Math.PI * 2) * (1 - cansado)} />
  </g>;
};

// pies con gotas de sangre
export const Sangre: React.FC<{t: number; x: number; y: number; k: number}> = ({t, x, y, k}) =>
  <g>{Array.from({length: 8}, (_, i) => {const ph = ((t / 800) + rnd(i)) % 1; return <ellipse key={i} cx={x - 80 + rnd(i + 2) * 160} cy={y + ph * 20} rx={12 * k} ry={6 * k} fill="#E53950" opacity={k * (1 - ph * 0.5)} />;})}</g>;

export const Escenario: React.FC<{t: number}> = ({t}) => <g>
  <Sombra cx={540} cy={1500} rx={480} />
  <rect x={80} y={1320} width={920} height={160} rx={20} fill="#8C5A3C" /><rect x={80} y={1320} width={920} height={40} rx={20} fill="#B07A52" />
  {[140, 940].map(x => <rect key={x} x={x} y={900} width={30} height={430} fill="#5A3A2A" />)}
  <path d="M120 900 Q540 820 970 900 L970 960 Q540 880 120 960Z" fill={PAL.rosa} />
  {[0, 1, 2, 3, 4, 5, 6].map(i => <path key={i} d={`M${170 + i * 120} 930 l40 60 l40 -60`} fill={i % 2 ? PAL.amar : PAL.rosa} opacity={0.9} />)}
</g>;

// músico con tambor (o laúd)
export const Musico: React.FC<{t: number; x: number; y: number; s?: number; tambor?: boolean; ropa?: string}> = ({t, x, y, s = 1, tambor, ropa = PAL.azul0}) => {
  const golpe = Math.abs(Math.sin(t / 240 * Math.PI));
  return <g>
    <Persona x={x} y={y} s={s} sentado ropa={ropa} piel={1} peinado={2} yawn={tambor ? golpe * 0.6 : 0.3} />
    {tambor ? <g transform={`translate(${x + 40 * s} ${y + 120 * s}) scale(${s})`}><ellipse cx={0} cy={0} rx={80} ry={30} fill="#F4F1FF" /><rect x={-80} y={0} width={160} height={80} fill="#B07A52" /><ellipse cx={0} cy={80} rx={80} ry={30} fill="#8C5A3C" /></g>
      : <g transform={`translate(${x + 30 * s} ${y + 60 * s}) rotate(-30) scale(${s})`}><ellipse cx={0} cy={40} rx={70} ry={90} fill="#B07A52" /><rect x={-10} y={-160} width={20} height={150} fill="#8C5A3C" /><circle cx={0} cy={40} r={20} fill="#5A3A2A" /></g>}
    {[0, 1].map(i => {const ph = ((t / 900) + i / 2) % 1; return <text key={i} x={x + 60 * s + ph * 80} y={y - 200 * s - ph * 160} fontSize={60 * s} fill={PAL.amar} opacity={1 - ph}>♪</text>;})}
  </g>;
};

export const Santuario: React.FC<{t: number}> = ({t}) => <g>
  <rect width={1080} height={1920} fill="url(#gNoche)" />
  {Array.from({length: 50}, (_, i) => <circle key={i} cx={(i * 397) % 1080} cy={(i * 211) % 900} r={2} fill="#fff" opacity={0.3 + 0.4 * Math.abs(Math.sin(t / 900 + i))} />)}
  <path d="M-100 1500 L300 800 L540 1100 L800 650 L1180 1500Z" fill="#3B2470" />
  <path d="M-100 1920 L-100 1400 Q300 1250 540 1380 Q800 1500 1180 1300 L1180 1920Z" fill="#24184A" />
  <g transform="translate(800 650)"><rect x={-70} y={-90} width={140} height={100} fill="#E3DEFF" /><path d="M-90 -90 L0 -170 L90 -90Z" fill={PAL.rosa} />
    <rect x={-8} y={-230} width={16} height={70} fill="#E3DEFF" /><rect x={-28} y={-210} width={56} height={14} fill="#E3DEFF" />
    <rect x={-20} y={-50} width={40} height={60} rx={20} fill={PAL.amar} opacity={0.6 + 0.3 * Math.sin(t / 400)} /></g>
  {[0, 1, 2, 3, 4].map(i => <circle key={i} cx={200 + i * 120 + (t / 30) % 120} cy={1380 - i * 60} r={8} fill={PAL.amar} opacity={0.7} />)}
</g>;

export const Zapatos: React.FC<{t: number; x: number; y: number; s?: number}> = ({t, x, y, s = 1}) =>
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Sombra cx={0} cy={90} rx={260} />
    {[-1, 1].map(k => <g key={k} transform={`translate(${k * 120} ${Math.sin(t / 500 + k) * 8})`}>
      <path d="M-110 40 Q-110 -40 -30 -50 Q20 -50 40 -10 Q110 0 120 40 Q120 70 80 70 L-90 70 Q-110 70 -110 40Z" fill="#E53950" />
      <path d="M-100 40 Q-90 -20 -30 -30 Q0 -30 20 0Z" fill="#FF6A7A" opacity={0.6} /><rect x={-110} y={60} width={230} height={16} rx={8} fill="#8C1A2A" /></g>)}
  </g>;

// iconos de la causa: espiga vacía (hambre), copo (frío), calavera (epidemias)
export const Causas: React.FC<{t: number; k: number[]}> = ({t, k}) => <g>
  {[['🌾', 220], ['❄️', 540], ['💀', 860]].map(([e, x], i) => <g key={i} transform={`translate(${x} ${1150 + Math.sin(t / 600 + i) * 12}) scale(${k[i]})`}>
    <circle cx={0} cy={0} r={130} fill="#fff" opacity={0.1} /><text x={0} y={45} textAnchor="middle" fontSize={130}>{e}</text></g>)}
</g>;
