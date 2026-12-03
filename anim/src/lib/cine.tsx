// Piezas comunes del estilo «ilustración cinematográfica 2.5D» (vídeo 18 en adelante):
// capas con paralaje y desenfoque por profundidad, degradados de cielo, halos de luz, nubes suaves,
// etiquetas y subtítulos GRANDES centrados con cambio de color instantáneo en claves y cifras.
import React from 'react';
import {interpolate, Easing} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';

export const FPS = 30, W = 1080, H = 1920, FONT = 'Montserrat, sans-serif';
export const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const IO = Easing.bezier(0.45, 0, 0.55, 1), SNAP = Easing.bezier(0.16, 1, 0.3, 1);
export const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};
export const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');

type Frase = {a: number; b: number; clave?: string; words: {w: string; a: number; b: number}[]};
export const tiempos = (F: Frase[], total: number) => ({
  kw: (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a,
  ini: (i: number) => (i === 0 ? 0 : F[i].a - 0.3),
  fin: (i: number) => (i < F.length - 1 ? F[i + 1].a - 0.3 : total),
});

// ---------- subtítulos centrados: grupos de 1–3 palabras; la clave/cifra cambia de color en el fotograma en que se dice ----------
type Pal = {w: string; a: number; b: number; key: boolean};
export const grupos = (F: Frase[]) => {
  const out: {a: number; b: number; ws: Pal[]}[] = [];
  F.forEach(f => {
    const keys = (f.clave || '').split('|').map(nz).filter(Boolean);
    let g: Pal[] = [], len = 0;
    const cierra = () => {if (g.length) out.push({a: g[0].a, b: g[g.length - 1].b, ws: g}); g = []; len = 0;};
    f.words.forEach(p => {
      const key = /\d/.test(p.w) || keys.some(k => nz(p.w) === k || (k.length > 4 && nz(p.w).startsWith(k)));
      if (g.length >= 3 || (g.length && len + p.w.length > 16)) cierra();
      g.push({w: p.w, a: p.a, b: p.b, key}); len += p.w.length;
      if (/[.,;:?!…]$/.test(p.w) && !(g.length === 1 && p.w.length <= 3)) cierra();
    });
    cierra();
  });
  return out;
};
export const Subs: React.FC<{t: number; color: string; G: ReturnType<typeof grupos>; top?: number}> = ({t, color, G, top = 800}) => {
  let i = -1; G.forEach((g, k) => {if (t >= g.a - 0.05 || k === 0) i = Math.max(i, k);});
  if (i < 0) return null;
  const g = G[i], next = G[i + 1]?.a ?? g.b + 1.2;
  if (t > Math.min(next, g.b + 1.2)) return null;
  const p = i === 0 ? 1 : interpolate(t, [g.a - 0.05, g.a + 0.12], [0, 1], {...cl, easing: SNAP});
  return <div style={{position: 'absolute', top, left: 50, right: 50, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 112,
    lineHeight: 1.06, letterSpacing: -2, transform: `scale(${0.84 + 0.16 * p})`, opacity: Math.min(1, p * 2)}}>
    {g.ws.map((w, k) => {const on = w.key && t >= w.a;
      const sc = on ? 1 + 0.12 * interpolate(t, [w.a, w.a + 0.07, w.a + 0.3], [0, 1, 0], cl) : 1;
      return <span key={k} style={{display: 'inline-block', margin: '0 .12em', color: on ? color : '#FFFFFF', transform: `scale(${sc})`,
        textShadow: `0 6px 0 rgba(0,0,0,.55), 0 0 50px rgba(0,0,0,.7)${on ? `, 0 0 40px ${color}aa` : ''}`}}>{w.key ? w.w.toUpperCase() : w.w}</span>;})}
  </div>;
};

// ---------- capas y luz ----------
export const Capa: React.FC<{k: number; d: number; blur?: number; dir?: number; children: React.ReactNode}> = ({k, d, blur = 0, dir = 1, children}) =>
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', filter: blur ? `blur(${blur}px)` : undefined,
    transform: `translateX(${-dir * d * 90 * k}px) scale(${1.04 + d * 0.1 * k})`, transformOrigin: '50% 60%'}}>{children}</svg>;
export const Cielo: React.FC<{c: string[]; y2?: number}> = ({c, y2 = 1}) => {const id = 'c' + c.join('').replace(/#/g, '');
  return <><defs><linearGradient id={id} x1="0" y1="0" x2="0" y2={y2}>{c.map((x, i) => <stop key={i} offset={i / (c.length - 1)} stopColor={x} />)}</linearGradient></defs>
    <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={`url(#${id})`} /></>;};
export const Halo: React.FC<{x: number; y: number; r: number; c: string; o?: number}> = ({x, y, r, c, o = 0.7}) => {
  const id = 'h' + c.replace('#', '');
  return <><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={1} /><stop offset=".35" stopColor={c} stopOpacity={.4} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <circle cx={x} cy={y} r={r} fill={`url(#${id})`} opacity={o} /></>;
};
export const Nube: React.FC<{x: number; y: number; rx: number; ry: number; c: string; o?: number; rot?: number}> = ({x, y, rx, ry, c, o = 0.35, rot = 0}) => {
  const id = 'n' + c.replace('#', '');
  return <><defs><radialGradient id={id}><stop offset="0" stopColor={c} stopOpacity={0.9} /><stop offset=".6" stopColor={c} stopOpacity={.25} /><stop offset="1" stopColor={c} stopOpacity={0} /></radialGradient></defs>
    <ellipse cx={x} cy={y} rx={rx} ry={ry} fill={`url(#${id})`} opacity={o} transform={`rotate(${rot} ${x} ${y})`} /></>;
};
export const Tag: React.FC<{t: number; at: number; x: number; y: number; text: string; c?: string; size?: number}> = ({t, at, x, y, text, c = '#F4EEE2', size = 42}) => {
  const p = interpolate(t, [at, at + 0.25], [0, 1], {...cl, easing: SNAP}); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, opacity: p, background: 'rgba(12,8,4,.6)',
    borderRadius: 999, padding: '10px 26px', fontFamily: FONT, fontWeight: 800, fontSize: size, color: c, boxShadow: `inset 0 0 0 2px ${c}66, 0 8px 30px rgba(0,0,0,.5)`, whiteSpace: 'nowrap'}}>{text}</div>;
};

// ---------- portada para YouTube (1080×1920): escena del vídeo + titular enorme en el centro ----------
export const Portada: React.FC<{l1: string; l2: string; color: string; top?: number; children: React.ReactNode}> = ({l1, l2, color, top = 640, children}) =>
  <div style={{position: 'absolute', inset: 0, background: '#000', overflow: 'hidden'}}>
    {children}
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(0,0,0,.1) 20%, rgba(0,0,0,.55) 45%, rgba(0,0,0,.1) 70%)'}} />
    <div style={{position: 'absolute', top, left: 40, right: 40, textAlign: 'center', fontFamily: FONT, fontWeight: 900, lineHeight: 0.98, letterSpacing: -3,
      textShadow: '0 10px 0 rgba(0,0,0,.6), 0 0 70px rgba(0,0,0,.8)'}}>
      <div style={{fontSize: l1.length > 9 ? 124 : 150, color: '#FFFFFF', whiteSpace: 'nowrap'}}>{l1}</div>
      <div style={{fontSize: 170, color, textShadow: `0 10px 0 rgba(0,0,0,.6), 0 0 60px ${color}99`}}>{l2}</div>
    </div>
    <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.6) 100%)'}} />
  </div>;
