// Estilo «documental moderno y dinámico» para vídeos largos (2560x1440, 24 fps). Guía: canal/estilo_largos.md
// Piezas reutilizables con datos por props; ejemplos en src/EstiloDoc.tsx.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {geoNaturalEarth1, geoPath, geoGraticule10} from 'd3-geo';
import {feature} from 'topojson-client';
import TOPO from 'world-atlas/countries-110m.json';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';

export const C = {bg: '#0B1220', txt: '#F8FAFC', sec: '#94A3B8', amb: '#F59E0B', cel: '#38BDF8', card: '#111B2E', line: '#1E2A44'};
export const F = 'Montserrat, sans-serif';
export const W = 2560, H = 1440, FPS = 24;

/** Resalta la palabra clave en ámbar. */
export const Amb: React.FC<{children: React.ReactNode}> = ({children}) => <span style={{color: C.amb}}>{children}</span>;

/** Marco base: fondo, rótulo (kicker) arriba, subtítulo abajo y barra de progreso (progreso 0–1). */
export const Marco: React.FC<{kicker: string; sub?: React.ReactNode; progreso?: number; children?: React.ReactNode}> = ({kicker, sub, progreso = 0.38, children}) => (
  <AbsoluteFill style={{background: `radial-gradient(1800px 1000px at 70% 30%, #14213D 0%, ${C.bg} 70%)`, fontFamily: F, color: C.txt}}>
    <div style={{position: 'absolute', left: 120, top: 90, display: 'flex', alignItems: 'center', gap: 24}}>
      <div style={{width: 14, height: 54, background: C.amb, borderRadius: 4}}/>
      <div style={{fontSize: 40, fontWeight: 800, letterSpacing: 8, color: C.sec}}>{kicker}</div>
    </div>
    {children}
    {sub && <div style={{position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center', fontSize: 64, fontWeight: 800}}>{sub}</div>}
    <div style={{position: 'absolute', left: 0, bottom: 0, height: 10, width: `${progreso * 100}%`, background: C.amb}}/>
  </AbsoluteFill>
);

/** Gancho: cifra enorme en ámbar + frase. */
export const Gancho: React.FC<{kicker: string; cifra: string; frase: React.ReactNode; sub?: React.ReactNode; progreso?: number}> = ({kicker, cifra, frase, sub, progreso}) => (
  <Marco kicker={kicker} sub={sub} progreso={progreso}>
    <div style={{position: 'absolute', left: 120, top: 250, width: 2300}}>
      <div style={{fontSize: 330, fontWeight: 800, lineHeight: 0.95, color: C.amb}}>{cifra}</div>
      <div style={{fontSize: 150, fontWeight: 800, lineHeight: 1.05}}>{frase}</div>
    </div>
  </Marco>
);

/** Escala: un círculo grande (A) frente a una fila de n copias del pequeño (B). */
export const Escala: React.FC<{kicker: string; n: number; grande: string; pequeno: string; sub?: React.ReactNode; progreso?: number}> = ({kicker, n, grande, pequeno, sub, progreso}) => (
  <Marco kicker={kicker} sub={sub} progreso={progreso}>
    <div style={{position: 'absolute', left: 120, right: 120, top: 250, display: 'flex', justifyContent: 'center'}}>
      <div style={{width: 640, height: 640, borderRadius: '50%', background: `radial-gradient(circle at 35% 35%, #FDE68A, ${C.amb} 55%, #B45309)`, boxShadow: `0 0 200px ${C.amb}77`}}/>
    </div>
    <div style={{position: 'absolute', left: 120, right: 120, top: 1010, display: 'flex', justifyContent: 'space-between'}}>
      {Array.from({length: n}).map((_, i) => <div key={i} style={{width: 14, height: 14, borderRadius: '50%', background: i === 0 ? C.cel : '#3B82A8', boxShadow: i === 0 ? `0 0 24px ${C.cel}` : 'none'}}/>)}
    </div>
    <div style={{position: 'absolute', left: 120, right: 120, top: 1050, height: 3, background: C.sec, opacity: 0.6}}/>
    <div style={{position: 'absolute', left: 120, top: 1075, fontSize: 36, fontWeight: 600, color: C.cel}}>● {pequeno}</div>
    <div style={{position: 'absolute', right: 120, top: 1075, fontSize: 36, fontWeight: 600, color: C.sec}}>{grande}</div>
  </Marco>
);

/** Mapa: puntos [lon, lat] con nombre y año; lado = left|right y dy para evitar solapes. */
export type Punto = {n: string; c: [number, number]; y?: string | number; lado?: 'left' | 'right'; dy?: number};
const TIERRA = feature(TOPO as any, (TOPO as any).objects.land);
export const Mapa: React.FC<{kicker: string; puntos: Punto[]; sub?: React.ReactNode; progreso?: number}> = ({kicker, puntos, sub, progreso}) => {
  const pr = geoNaturalEarth1().translate([W / 2, 700]).scale(430);
  const p = geoPath(pr);
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <path d={p(geoGraticule10()) as string} fill="none" stroke={C.line} strokeWidth={1.5}/>
        <path d={p(TIERRA as any) as string} fill="#1B2A47" stroke="#2B3F66" strokeWidth={1.5}/>
        {puntos.map(t => {
          const [x, y] = pr(t.c)!; const left = (t.lado ?? 'right') === 'left'; const dy = t.dy ?? 0;
          return <g key={t.n}>
            <circle cx={x} cy={y} r={34} fill={C.amb} opacity={0.18}/><circle cx={x} cy={y} r={13} fill={C.amb}/>
            <line x1={x} y1={y} x2={left ? x - 130 : x + 130} y2={y - 90 + dy} stroke={C.amb} strokeWidth={3}/>
            <text x={left ? x - 145 : x + 145} y={y - 96 + dy} textAnchor={left ? 'end' : 'start'} fontSize={54} fontWeight={800} fill={C.txt} fontFamily={F}>{t.n}</text>
            {t.y !== undefined && <text x={left ? x - 145 : x + 145} y={y - 50 + dy} textAnchor={left ? 'end' : 'start'} fontSize={36} fontWeight={600} fill={C.sec} fontFamily={F}>{t.y}</text>}
          </g>;
        })}
      </svg>
    </Marco>
  );
};

/** Línea de tiempo con tarjetas alternas (2–5 eventos). `avance` 0–1 pinta la línea ámbar. */
export const Tiempo: React.FC<{kicker: string; eventos: {y: string | number; t: string; d: string}[]; avance?: number; sub?: React.ReactNode; progreso?: number}> = ({kicker, eventos, avance = 0.62, sub, progreso}) => {
  const x0 = 430, x1 = 2130;
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso}>
      <div style={{position: 'absolute', left: x0, width: x1 - x0, top: 718, height: 8, background: C.line, borderRadius: 4}}/>
      <div style={{position: 'absolute', left: x0, width: (x1 - x0) * avance, top: 718, height: 8, background: C.amb, borderRadius: 4}}/>
      {eventos.map((e, i) => {
        const x = x0 + ((x1 - x0) * i) / Math.max(1, eventos.length - 1), arriba = i % 2 === 0;
        return <React.Fragment key={String(e.y) + e.t}>
          <div style={{position: 'absolute', left: x - 22, top: 700, width: 44, height: 44, borderRadius: '50%', background: C.amb, border: `8px solid ${C.bg}`, boxShadow: `0 0 0 4px ${C.amb}`}}/>
          <div style={{position: 'absolute', left: x - 2, top: arriba ? 520 : 750, width: 4, height: 180, background: C.sec, opacity: 0.5}}/>
          <div style={{position: 'absolute', left: x - 290, top: arriba ? 250 : 930, width: 580, padding: '28px 32px', background: C.card, border: `3px solid ${C.line}`, borderRadius: 24, textAlign: 'center'}}>
            <div style={{fontSize: 92, fontWeight: 800, color: C.cel, lineHeight: 1}}>{e.y}</div>
            <div style={{fontSize: 54, fontWeight: 800, marginTop: 10}}>{e.t}</div>
            <div style={{fontSize: 34, fontWeight: 600, color: C.sec, marginTop: 8}}>{e.d}</div>
          </div>
        </React.Fragment>;
      })}
    </Marco>
  );
};
