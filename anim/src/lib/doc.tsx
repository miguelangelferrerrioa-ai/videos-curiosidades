// Estilo «documental moderno y dinámico» para vídeos largos (2560x1440, 24 fps). Guía: canal/estilo_largos.md
// Piezas ANIMADAS: cada una arranca en su frame 0 (envolver en <Sequence from=…>). En un <Still> se ven en su estado final.
// `sub` puede ser texto con la palabra clave entre asteriscos: "Para cruzar el Sol harían falta *109 Tierras* en fila".
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing, getInputProps} from 'remotion';
import {geoNaturalEarth1, geoPath, geoGraticule10} from 'd3-geo';
import {feature} from 'topojson-client';
import TOPO from 'world-atlas/countries-110m.json';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import '@fontsource/bebas-neue/400.css';
import '@fontsource/inter/600.css';
import '@fontsource/inter/800.css';

export const C = {bg: '#0B1220', txt: '#F8FAFC', sec: '#94A3B8', amb: '#F59E0B', cel: '#38BDF8', card: '#111B2E', line: '#1E2A44'};
/** Letra del canal. 'cine' = Bebas Neue (titulares y cifras, mayúsculas) + Inter; aprobada por él el 2026-12-20 pero
 *  PENDIENTE: no se activa para los demás chats hasta que él lo diga. Probar con --props='{"letra":"cine"}' (o LETRA=cine node hoja.mjs …) o poniendo 'cine' aquí. */
export const LETRA: 'montserrat' | 'cine' = ((getInputProps() as {letra?: string}).letra === 'cine') ? 'cine' : 'montserrat';
const CINE = LETRA === 'cine';
export const F = CINE ? 'Inter, sans-serif' : 'Montserrat, sans-serif';
export const FT = CINE ? "'Bebas Neue', sans-serif" : 'Montserrat, sans-serif';
const TIT: React.CSSProperties = CINE ? {fontFamily: FT, fontWeight: 400, letterSpacing: 4, textTransform: 'uppercase'} : {fontWeight: 800};
/** Escala de los titulares: Bebas es estrecha y necesita ~1,3× para pesar lo mismo. */
export const KT = CINE ? 1.3 : 1;
export const W = 2560, H = 1440, FPS = 24, DUR = 108;

const rnd = (i: number) => {const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x);};
const cl = (v: number) => Math.min(1, Math.max(0, v));
export const EO = Easing.bezier(0.22, 1, 0.36, 1);
/** Frame local; en un Still devuelve un valor alto para ver el estado final. */
export const useT = () => {const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig(); return durationInFrames <= 1 ? 9999 : f;};
/** Muelle sin rebote (damping alto) que empieza en el frame d. */
export const sp = (f: number, d: number, damping = 200) => spring({frame: f - d, fps: FPS, config: {damping}});
/** Entrada suave 0→1 entre d y d+dur. */
export const ap = (f: number, d: number, dur = 12) => EO(cl((f - d) / dur));
/** Cámara del Marco (empuje lento): útil para calcular posiciones en un match cut. */
export const camEscala = (f: number, dur = DUR) => interpolate(Math.min(f, dur), [0, dur], [1, 1.05]);

export const Amb: React.FC<{children: React.ReactNode}> = ({children}) => <span style={{color: C.amb}}>{children}</span>;

const Particulas: React.FC<{f: number}> = ({f}) => <>{Array.from({length: 46}).map((_, i) => {
  const x = (rnd(i) * W + f * (0.4 + rnd(i + 7) * 1.1)) % W;
  const y = ((rnd(i + 3) * H - f * (0.3 + rnd(i + 11) * 0.7)) % H + H) % H;
  const s = 3 + rnd(i + 5) * 5, o = 0.12 + 0.3 * (0.5 + 0.5 * Math.sin(f * 0.09 + i));
  return <div key={i} style={{position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: '50%', background: i % 6 === 0 ? C.amb : C.cel, opacity: o}}/>;
})}</>;

/** Subtítulo palabra a palabra (clave entre *asteriscos* en ámbar). */
export const Subtitulo: React.FC<{texto: React.ReactNode; f: number; d?: number}> = ({texto, f, d = 14}) => {
  const base: React.CSSProperties = {position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center', fontSize: 64, fontWeight: 800};
  if (typeof texto !== 'string') {const a = ap(f, d, 14); return <div style={{...base, opacity: a, transform: `translateY(${(1 - a) * 30}px)`}}>{texto}</div>;}
  const toks: {w: string; k: boolean}[] = []; let inK = false;
  for (const raw of texto.split(' ')) {let w = raw, k = inK; if (w.startsWith('*')) {w = w.slice(1); k = true; inK = true;} if (w.includes('*')) {w = w.replace('*', ''); inK = false;} toks.push({w, k});}
  return <div style={base}>{toks.map((t, i) => {const a = ap(f, d + i * 3, 8); return <span key={i} style={{display: 'inline-block', marginRight: 18, color: t.k ? C.amb : C.txt, opacity: a, transform: `translateY(${(1 - a) * 26}px) scale(${t.k ? 1 + 0.08 * Math.sin(Math.PI * a) : 1})`}}>{t.w}</span>;})}</div>;
};

/** Marco base: fondo que se mueve, partículas, cámara con empuje lento, rótulo y subtítulo animados, barra de progreso. */
export const Marco: React.FC<{kicker: string; sub?: React.ReactNode; progreso?: number; dur?: number; children?: React.ReactNode}> = ({kicker, sub, progreso = 0.38, dur = DUR, children}) => {
  const f = useT(), fv = Math.min(f, dur), cam = camEscala(f, dur);
  const kb = ap(f, 0, 10), kt = ap(f, 4, 12);
  return (
    <AbsoluteFill style={{background: `radial-gradient(1800px 1000px at ${70 - fv * 0.06}% ${30 + fv * 0.05}%, #14213D 0%, ${C.bg} 70%)`, fontFamily: F, color: C.txt, overflow: 'hidden'}}>
      <Particulas f={f}/>
      <AbsoluteFill style={{transform: `scale(${cam})`}}>{children}</AbsoluteFill>
      <div style={{position: 'absolute', left: 120, top: 90, height: 54, display: 'flex', alignItems: 'center', gap: 24}}>
        <div style={{width: 14, height: 54 * kb, background: C.amb, borderRadius: 4}}/>
        <div style={{fontSize: 40, fontWeight: 800, letterSpacing: 8, color: C.sec, opacity: kt, transform: `translateX(${(1 - kt) * -40}px)`}}>{kicker}</div>
      </div>
      {sub && <Subtitulo texto={sub} f={f}/>}
      <div style={{position: 'absolute', left: 0, bottom: 0, height: 10, width: `${(progreso - 0.03 + 0.03 * cl(fv / dur)) * 100}%`, background: C.amb}}/>
    </AbsoluteFill>
  );
};

/** Gancho: la cifra sube desde una máscara (y cuenta si empieza por número), barra que se dibuja y frase línea a línea ("\n"). */
export const Gancho: React.FC<{kicker: string; cifra: string; frase: string; sub?: React.ReactNode; progreso?: number; dur?: number}> = ({kicker, cifra, frase, sub, progreso, dur}) => {
  const f = useT(), m = cifra.match(/^([\d.]+)(.*)$/);
  const cif = m ? Math.round(parseFloat(m[1].replace(/\./g, '')) * ap(f, 4, 22)).toLocaleString('es-ES') + m[2] : cifra;
  const up = sp(f, 3);
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso} dur={dur}>
      <div style={{position: 'absolute', left: 120, top: 230, width: 2300}}>
        <div style={{overflow: 'hidden', paddingBottom: 12}}><div style={{...TIT, fontSize: 330 * KT, lineHeight: 0.92, color: C.amb, transform: `translateY(${(1 - up) * 105}%) scale(${1.12 - 0.12 * up})`, transformOrigin: 'left bottom'}}>{cif}</div></div>
        <div style={{height: 14, width: ap(f, 12, 16) * 900, background: C.amb, borderRadius: 7, margin: '14px 0 34px'}}/>
        {frase.split('\n').map((l, i) => {const a = sp(f, 15 + i * 5); return <div key={i} style={{overflow: 'hidden'}}><div style={{...TIT, fontSize: 150 * KT, lineHeight: 1.02, transform: `translateY(${(1 - a) * 105}%)`}}>{l}</div></div>;})}
      </div>
    </Marco>
  );
};

/** Escala: el grande crece y late; las n copias del pequeño aparecen una a una con contador. */
export const Escala: React.FC<{kicker: string; n: number; grande: string; pequeno: string; sub?: React.ReactNode; progreso?: number; dur?: number}> = ({kicker, n, grande, pequeno, sub, progreso, dur}) => {
  const f = useT(), s = sp(f, 3), pulse = 1 + 0.015 * Math.sin(f * 0.12);
  const t0 = 22, step = Math.max(0.3, 55 / n), cuenta = Math.max(0, Math.min(n, Math.floor((f - t0) / step) + 1));
  const rings = [0, 1].map(k => {const t = ((f + k * 22) % 44) / 44; return {sc: 1 + t * 0.45, o: (1 - t) * 0.35 * s};});
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso} dur={dur}>
      {rings.map((r, i) => <div key={i} style={{position: 'absolute', left: 960, top: 250, width: 640, height: 640, borderRadius: '50%', border: `6px solid ${C.amb}`, opacity: r.o, transform: `scale(${r.sc})`}}/>)}
      <div style={{position: 'absolute', left: 960, top: 250, width: 640, height: 640, borderRadius: '50%', transform: `scale(${s * pulse})`, background: `radial-gradient(circle at ${35 + 6 * Math.sin(f * 0.05)}% 35%, #FDE68A, ${C.amb} 55%, #B45309)`, boxShadow: `0 0 ${160 + 60 * Math.sin(f * 0.12)}px ${C.amb}77`}}/>
      <div style={{position: 'absolute', left: 120, right: 120, top: 1010, display: 'flex', justifyContent: 'space-between'}}>
        {Array.from({length: n}).map((_, i) => {const a = sp(f, t0 + i * step); return <div key={i} style={{width: 14, height: 14, borderRadius: '50%', background: i === 0 ? C.cel : '#3B82A8', transform: `scale(${a * (1 + 0.6 * Math.sin(Math.PI * a))})`, opacity: a, boxShadow: i === 0 ? `0 0 24px ${C.cel}` : 'none'}}/>;})}
      </div>
      <div style={{position: 'absolute', left: 120, top: 1050, height: 3, width: (W - 240) * ap(f, t0, n * step), background: C.sec, opacity: 0.6}}/>
      <div style={{position: 'absolute', right: 120, top: 830, ...TIT, fontSize: 120 * KT, color: C.amb, opacity: ap(f, t0, 6)}}>×{cuenta}</div>
      <div style={{position: 'absolute', left: 120, top: 1075, fontSize: 36, fontWeight: 600, color: C.cel, opacity: ap(f, t0, 10)}}>● {pequeno}</div>
      <div style={{position: 'absolute', right: 120, top: 1075, fontSize: 36, fontWeight: 600, color: C.sec, opacity: ap(f, t0 + n * step, 10)}}>{grande}</div>
    </Marco>
  );
};

/** Mapa: zoom desde el mundo hasta la zona de los puntos; chinchetas que caen con onda y etiquetas que se dibujan. */
export type Punto = {n: string; c: [number, number]; y?: string | number; lado?: 'left' | 'right'; dy?: number};
const TIERRA = feature(TOPO as any, (TOPO as any).objects.land), RED = geoGraticule10();
export const Mapa: React.FC<{kicker: string; puntos: Punto[]; zoom?: number; sub?: React.ReactNode; progreso?: number; dur?: number}> = ({kicker, puntos, zoom = 2.3, sub, progreso, dur}) => {
  const f = useT(), z = EO(cl((f - 4) / 54));
  const lon = puntos.reduce((a, p) => a + p.c[0], 0) / puntos.length, lat = puntos.reduce((a, p) => a + p.c[1], 0) / puntos.length;
  const [fx, fy] = geoNaturalEarth1().scale(1).translate([0, 0])([lon, lat])!;
  const s = 430 * interpolate(z, [0, 1], [1, zoom]), cy = interpolate(z, [0, 1], [700, 640]);
  const pr = geoNaturalEarth1().scale(s).translate([W / 2 - fx * z * s, cy - fy * z * s]), p = geoPath(pr);
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso} dur={dur}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <path d={p(RED) as string} fill="none" stroke={C.line} strokeWidth={1.5}/>
        <path d={p(TIERRA as any) as string} fill="#1B2A47" stroke="#2B3F66" strokeWidth={1.5}/>
        {puntos.map((t, i) => {
          const d = 44 + i * 10, a = sp(f, d), [x, y0] = pr(t.c)!, y = y0 - (1 - a) * 80;
          const left = (t.lado ?? 'right') === 'left', dy = t.dy ?? 0, ex = left ? x - 130 : x + 130, ey = y0 - 90 + dy;
          const len = Math.hypot(130, 90 - dy), dl = ap(f, d + 4, 10), tx = ap(f, d + 8, 10), ondas = f > d ? ((f - d) % 30) / 30 : 0;
          if (f < d) return null;
          return <g key={t.n}>
            <circle cx={x} cy={y0} r={13 + ondas * 70} fill="none" stroke={C.amb} strokeWidth={4} opacity={(1 - ondas) * 0.6}/>
            <circle cx={x} cy={y} r={34} fill={C.amb} opacity={0.18 * a}/><circle cx={x} cy={y} r={13} fill={C.amb} opacity={a}/>
            <line x1={x} y1={y0} x2={ex} y2={ey} stroke={C.amb} strokeWidth={3} strokeDasharray={len} strokeDashoffset={len * (1 - dl)}/>
            <g opacity={tx} transform={`translate(${(1 - tx) * (left ? 30 : -30)} 0)`}>
              <text x={left ? ex - 15 : ex + 15} y={ey - 6} textAnchor={left ? 'end' : 'start'} fontSize={54 * KT} fontWeight={CINE ? 400 : 800} letterSpacing={CINE ? 3 : 0} fill={C.txt} fontFamily={FT}>{CINE ? t.n.toUpperCase() : t.n}</text>
              {t.y !== undefined && <text x={left ? ex - 15 : ex + 15} y={ey + 40} textAnchor={left ? 'end' : 'start'} fontSize={36} fontWeight={600} fill={C.sec} fontFamily={F}>{t.y}</text>}
            </g>
          </g>;
        })}
      </svg>
    </Marco>
  );
};

/** Línea de tiempo: la línea se dibuja, cada punto salta al llegar, la tarjeta entra y el año rueda hasta su valor. */
export const TIEMPO_X0 = 430, TIEMPO_X1 = 2130, TIEMPO_T0 = 10, TIEMPO_PASO = 14;
export const Tiempo: React.FC<{kicker: string; eventos: {y: string | number; t: string; d: string}[]; avance?: number; sub?: React.ReactNode; progreso?: number; dur?: number}> = ({kicker, eventos, avance = 0.62, sub, progreso, dur}) => {
  const f = useT(), x0 = TIEMPO_X0, x1 = TIEMPO_X1, n = eventos.length, t0 = TIEMPO_T0, paso = TIEMPO_PASO;
  const k = Math.min(avance, cl((f - t0) / Math.max(1, (n - 1) * paso)));
  return (
    <Marco kicker={kicker} sub={sub} progreso={progreso} dur={dur}>
      <div style={{position: 'absolute', left: x0, width: (x1 - x0) * ap(f, 0, 12), top: 718, height: 8, background: C.line, borderRadius: 4}}/>
      <div style={{position: 'absolute', left: x0, width: (x1 - x0) * k, top: 718, height: 8, background: C.amb, borderRadius: 4, boxShadow: `0 0 30px ${C.amb}88`}}/>
      {eventos.map((e, i) => {
        const x = x0 + ((x1 - x0) * i) / Math.max(1, n - 1), arriba = i % 2 === 0, di = t0 + i * paso;
        const nodo = sp(f, di), card = sp(f, di + 3), yr = typeof e.y === 'number' ? Math.round(e.y - 40 * (1 - ap(f, di + 3, 14))) : e.y;
        return <React.Fragment key={String(e.y) + e.t}>
          <div style={{position: 'absolute', left: x - 22, top: 700, width: 44, height: 44, borderRadius: '50%', background: C.amb, border: `8px solid ${C.bg}`, boxShadow: `0 0 0 4px ${C.amb}`, transform: `scale(${nodo * (1 + 0.35 * Math.sin(Math.PI * nodo))})`}}/>
          <div style={{position: 'absolute', left: x - 2, top: arriba ? 520 + 180 * (1 - ap(f, di, 10)) : 750, width: 4, height: 180 * ap(f, di, 10), background: C.sec, opacity: 0.5}}/>
          <div style={{position: 'absolute', left: x - 290, top: arriba ? 250 : 930, width: 580, padding: '28px 32px', background: C.card, border: `3px solid ${C.line}`, borderRadius: 24, textAlign: 'center', opacity: card, transform: `translateY(${(1 - card) * (arriba ? -70 : 70)}px)`}}>
            <div style={{...TIT, fontSize: 92 * KT, color: C.cel, lineHeight: 0.95}}>{yr}</div>
            <div style={{...TIT, fontSize: 54 * KT, marginTop: 8}}>{e.t}</div>
            <div style={{fontSize: 34, fontWeight: 600, color: C.sec, marginTop: 8}}>{e.d}</div>
          </div>
        </React.Fragment>;
      })}
    </Marco>
  );
};
