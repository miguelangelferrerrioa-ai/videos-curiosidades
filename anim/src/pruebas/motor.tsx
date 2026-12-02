// Motor de los vídeos de prueba "ritmo extremo": un plano nuevo cada ~1,8 s con entrada rápida (cubic-bezier 0.16,1,0.3,1),
// empuje continuo de cámara, subtítulos Montserrat 900 con pop de escala en las palabras clave. Sin contornos negros.
// Datos de cada vídeo en <nombre>.json: {planos: [ms...], subs: [[ms, "texto con *clave*"]...], sfx: [[ms, "id", g]...]}
import React from 'react';
import {AbsoluteFill, interpolate, Easing} from 'remotion';
import {useMs} from '../lib/motion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';

export const FONT = 'Montserrat, sans-serif';
export const SNAP = Easing.bezier(0.16, 1, 0.3, 1);
export const IO = Easing.bezier(0.65, 0, 0.35, 1);
export const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const tw = (ms: number, a: number, d: number, e = SNAP) => interpolate(ms, [a, a + d], [0, 1], {...cl, easing: e});
export const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

type Datos = {planos: number[]; subs: [number, string][]};
type Plano = (t: number, ms: number) => React.ReactNode; // t = ms dentro del plano

// entradas alternas: zoom-punch, whip lateral, zoom-out, giro corto
const ENTRADAS = ['punch', 'whipL', 'out', 'whipR', 'tilt'] as const;

export const Video: React.FC<{datos: Datos; planos: Plano[]; acento: string; fondo: string; sombra?: string}> = ({datos, planos, acento, fondo, sombra = 'rgba(0,0,0,.85)'}) => {
  const ms = useMs(), P = datos.planos;
  let i = 0; while (i < P.length - 1 && ms >= P[i + 1]) i++;
  const t = ms - P[i], fin = (P[i + 1] ?? P[i] + 2000) - P[i];
  const e = ENTRADAS[i % ENTRADAS.length], k = i === 0 ? 1 : tw(t, 0, 380);
  const push = 1 + (t / fin) * 0.06; // empuje continuo
  const tr = e === 'punch' ? `scale(${1.25 - 0.25 * k})` : e === 'out' ? `scale(${0.8 + 0.2 * k})` : e === 'whipL' ? `translateX(${(1 - k) * -1080}px)`
    : e === 'whipR' ? `translateX(${(1 - k) * 1080}px)` : `rotate(${(1 - k) * -8}deg) scale(${1.15 - 0.15 * k})`;
  const blur = e.startsWith('whip') ? (1 - k) * 24 : (1 - k) * 8;
  return <AbsoluteFill style={{background: fondo, overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `${tr} scale(${push})`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined}}>
      {planos[i]?.(t, ms)}
    </AbsoluteFill>
    {/* destello breve en cada corte */}
    <AbsoluteFill style={{background: acento, opacity: i === 0 ? 0 : interpolate(t, [0, 60, 200], [0.18, 0.18, 0], cl), mixBlendMode: 'screen'}} />
    <Subs ms={ms} subs={datos.subs} acento={acento} sombra={sombra} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)'}} />
  </AbsoluteFill>;
};

// subtítulos: 2–3 palabras grandes. Modos: 'pop' (clave escala 1.45→1 en color), 'caja' (clave sobre bloque de color que se
// despliega), 'maquina' (letra a letra con cursor), 'corte' (palabras que entran cortadas desde abajo con máscara).
export const Subs: React.FC<{ms: number; subs: [number, string][]; acento: string; sombra?: string; modo?: 'pop' | 'caja' | 'maquina' | 'corte'; top?: number; size?: number; tintaCaja?: string}> =
  ({ms, subs, acento, sombra = 'rgba(0,0,0,.85)', modo = 'pop', top = 1300, size = 96, tintaCaja = '#0B0B12'}) => {
  const ws: {t: number; w: string; k: boolean; g: number}[] = []; let g = 0;
  subs.forEach(([t0, s], n) => {const p = s.split(' '), fin = subs[n + 1]?.[0] ?? t0 + p.length * 330, paso = Math.min(330, (fin - t0 - 150) / p.length);
    p.forEach((w, j) => {if (j && j % 3 === 0) g++; ws.push({t: t0 + j * paso, w: w.replace(/\*/g, ''), k: w.includes('*'), g});}); g++;});
  const dichas = ws.filter(w => w.t <= ms); if (!dichas.length) return null;
  const ult = dichas[dichas.length - 1]; if (ms - ult.t > 2500) return null;
  return <div style={{position: 'absolute', top, left: 50, right: 50, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1.12, letterSpacing: -1}}>
    {dichas.filter(w => w.g === ult.g).map((w, j) => {
      const p = tw(ms, w.t, w.k ? 320 : 200), txt = w.k ? w.w.toUpperCase() : w.w, sh = `0 6px 0 ${sombra}, 0 10px 30px ${sombra}`;
      if (modo === 'caja') return <span key={j} style={{display: 'inline-block', margin: '0 .12em', position: 'relative', padding: w.k ? '0 .18em' : 0, opacity: Math.min(1, p * 3),
        color: w.k ? tintaCaja : '#FFFFFF', textShadow: w.k ? 'none' : sh, transform: w.k ? `rotate(${-2 * p}deg)` : `translateY(${(1 - p) * 20}px)`}}>
        {w.k && <span style={{position: 'absolute', inset: '.08em 0', background: acento, borderRadius: 10, transform: `scaleX(${p})`, transformOrigin: 'left', zIndex: -1}} />}{txt}</span>;
      if (modo === 'maquina') {const n = Math.floor(txt.length * tw(ms, w.t, Math.min(300, txt.length * 45), (x: number) => x));
        return <span key={j} style={{display: 'inline-block', margin: '0 .14em', color: w.k ? acento : '#FFFFFF', textShadow: w.k ? `${sh}, 0 0 30px ${acento}` : sh}}>{txt.slice(0, n)}{n < txt.length && <span style={{opacity: 0.6}}>▌</span>}</span>;}
      if (modo === 'corte') return <span key={j} style={{display: 'inline-block', margin: '0 .14em', overflow: 'hidden', verticalAlign: 'bottom', paddingBottom: '.06em'}}>
        <span style={{display: 'inline-block', transform: `translateY(${(1 - p) * 110}%) skewY(${(1 - p) * 8}deg)`, color: w.k ? acento : '#FFFFFF', textShadow: w.k ? `0 0 40px ${acento}aa` : 'none'}}>{txt}</span></span>;
      return <span key={j} style={{display: 'inline-block', margin: '0 .14em', color: w.k ? acento : '#FFFFFF', opacity: Math.min(1, p * 2),
        transform: w.k ? `scale(${1.45 - 0.45 * p}) rotate(${(1 - p) * -6}deg)` : `translateY(${(1 - p) * 26}px)`,
        textShadow: `${sh}${w.k ? `, 0 0 40px ${acento}99` : ''}`}}>{txt}</span>;})}
  </div>;
};

// utilidades de dibujo comunes
// brillo con degradado radial (el filtro de desenfoque se recortaba en cuadrados con radios grandes)
export const Glow: React.FC<{x: number; y: number; r: number; c: string; o?: number}> = ({x, y, r, c, o = 0.55}) => {
  const id = 'g' + c.replace('#', '');
  return <g><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={1} /><stop offset="0.45" stopColor={c} stopOpacity={0.45} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></g>;
};
export const Defs: React.FC<{children?: React.ReactNode}> = ({children}) => <defs>
  <filter id="p_glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={40} /></filter>
  <filter id="p_soft"><feGaussianBlur stdDeviation={6} /></filter>
  {children}
</defs>;
export const Lienzo: React.FC<{children: React.ReactNode; defs?: React.ReactNode}> = ({children, defs}) =>
  <svg width={1080} height={1920} style={{position: 'absolute'}}><Defs>{defs}</Defs>{children}</svg>;
export const Num: React.FC<{x: number; y: number; t: number; at?: number; hasta: number; dur?: number; size?: number; c: string; suf?: string; pre?: string}> =
  ({x, y, t, at = 150, hasta, dur = 900, size = 200, c, suf = '', pre = ''}) => {
  const v = Math.round(hasta * tw(t, at, dur)), s = String(v).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  return <text x={x} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={size} fill={c} opacity={tw(t, at - 100, 150)}>{pre}{s}{suf}</text>;
};
