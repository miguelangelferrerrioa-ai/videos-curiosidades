// Kit común de las demos de estilo: subtítulos dinámicos a partir de frases con tiempo (sin voz).
// frase: [inicioMs, "texto con *clave* marcada"]; cada palabra entra a ~260 ms.
import React from 'react';
import {interpolate} from 'remotion';
import {EASE} from '../lib/motion';

export const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const tw = (ms: number, a: number, d: number, e = EASE.out) => interpolate(ms, [a, a + d], [0, 1], {...cl, easing: e});
export const SANS = '"Inter Display", Inter, sans-serif';
export const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

type W = {t: number; w: string; k: boolean; g: number};
export const palabras = (frases: [number, string][], paso = 260): W[] => {
  const out: W[] = []; let g = 0;
  frases.forEach(([t0, s]) => {
    const ws = s.split(' ');
    ws.forEach((w, i) => {if (i && i % 3 === 0) g++; out.push({t: t0 + i * paso, w: w.replace(/\*/g, ''), k: w.includes('*'), g});});
    g++;
  });
  return out;
};

export const Subs: React.FC<{ms: number; ws: W[]; top?: number; color?: string; clave?: string; size?: number; font?: string; rebote?: boolean; sombra?: string; caps?: boolean}> =
  ({ms, ws, top = 260, color = '#FFFFFF', clave = '#FFD23F', size = 90, font = SANS, rebote = true, sombra = '0 6px 18px rgba(0,0,0,.7)', caps}) => {
  const dichas = ws.filter(w => w.t <= ms);
  if (!dichas.length) return null;
  const ult = dichas[dichas.length - 1];
  if (ms - ult.t > 1600) return null;
  const grupo = dichas.filter(w => w.g === ult.g);
  return <div style={{position: 'absolute', top, left: 60, right: 60, textAlign: 'center', fontFamily: font, fontWeight: 900, fontSize: size, lineHeight: 1.05, letterSpacing: -2}}>
    {grupo.map((w, i) => {const p = tw(ms, w.t, rebote ? 220 : 90);
      const tr = rebote ? `translateY(${(1 - p) * 30}px) scale(${w.k ? 1 + 0.2 * (1 - p) : 1})` : 'none';
      return <span key={i} style={{display: 'inline-block', margin: '0 .16em', color: w.k ? clave : color, opacity: rebote ? p : p > 0.5 ? 1 : 0, transform: tr,
        textShadow: w.k ? `0 0 36px ${clave}88, ${sombra}` : sombra}}>{caps || w.k ? w.w.toUpperCase() : w.w}</span>;})}
  </div>;
};
