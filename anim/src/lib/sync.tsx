// @ts-nocheck
// Sincronía voz ↔ planos de Blender + subtítulos de 2 líneas + zoom suave en planos lentos (skill elevenlabs-remotion-sync).
// Uso en el componente del vídeo:
//   import D from './wojtek.json'; import P from '../../videos/39-wojtek/plan.json';
//   const PL = planosVoz(D, P.planos);                       // [{p, a, b}] con los tiempos reales de la voz
//   {PL.map(q => <Sequence key={q.p} from={Math.round(q.a * FPS)} durationInFrames={...}><PlanoSync q={q} carpeta="wojtek" /></Sequence>)}
//   <Subs2L D={D} t={t} />
import React from 'react';
import {AbsoluteFill, Freeze, Img, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig, interpolate, Easing} from 'remotion';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');

/** Inicio/fin de cada plano: 0,3 s antes de su primera palabra (igual que motor/duraciones_planos.py). */
export const planosVoz = (D, planos: Record<string, [number, number]>, M?: Record<string, {tipo: string; dur_anim?: number}>) => {
  const F = D.frases, S = (i: number) => (i === 0 ? 0 : i >= F.length ? D.total : F[i].words[0].a - 0.3);
  const n = Object.keys(planos);   // M = public/<nombre>/planos.json de motor/montar_planos.py: marca los planos fijos
  return n.map((p, k) => ({p, a: S(planos[p][0]), b: k < n.length - 1 ? S(planos[p][1] + 1) : D.total, fija: M?.[p]?.tipo === 'fija', dur_anim: M?.[p]?.dur_anim}));
};

/** Plano de Blender (mp4) o imagen fija (jpg). Si dura más de `lento` s, o q.zoom, zoom suave 1 → 1.06 con easing.
 *  clip: duración real del mp4 (s); si no coincide con el hueco, se ajusta la velocidad entre 0,8 y 1,25 (no se nota). */
export const PlanoSync: React.FC<{q: any; carpeta: string; clip?: number; lento?: number; fija?: boolean}> = ({q, carpeta, clip, lento = 4, fija = q.fija}) => {
  const f = useCurrentFrame(), {fps, width, height} = useVideoConfig(), dur = q.b - q.a, k = Math.min(1, f / fps / dur);
  const zoom = q.zoom ?? (dur >= lento || fija);
  const [s0, s1] = Array.isArray(zoom) ? zoom : zoom ? [1.0, 1.06] : [1, 1];
  const s = s0 + (s1 - s0) * Easing.inOut(Easing.sin)(k);
  const rate = clip ? Math.min(1.25, Math.max(0.8, clip / dur)) : 1;
  return <AbsoluteFill style={{transform: `scale(${s})`}}>
    {fija ? <Img src={staticFile(`${carpeta}/${q.p}.jpg`)} style={{width, height}} />
      : q.dur_anim && f >= Math.floor(q.dur_anim * fps) - 1   // tramo animado acabado (techo de fotogramas): último fotograma congelado + zoom
        ? <Freeze frame={Math.floor(q.dur_anim * fps) - 2}><OffthreadVideo src={staticFile(`${carpeta}/${q.p}.mp4`)} muted style={{width, height}} /></Freeze>
        : <OffthreadVideo src={staticFile(`${carpeta}/${q.p}.mp4`)} muted playbackRate={q.dur_anim ? 1 : rate} style={{width, height}} />}
  </AbsoluteFill>;
};

/** Subtítulos limpios: máximo 2 líneas de ~`ancho` caracteres, la frase en tramos que caben, palabra clave en amarillo
 *  (campo `clave` de la frase, varias con «|»). Las palabras aparecen al decirse; el tramo se mantiene hasta el siguiente. */
const tramos = (fr, ancho: number) => {
  const r = []; let cur = [], lin = 1, len = 0;
  fr.words.forEach((w, j) => {
    const L = w.w.length + (len ? 1 : 0);
    if (len + L > ancho) {if (lin === 2) {r.push(cur); cur = []; lin = 1; len = 0;} else {lin = 2; len = 0;}}
    cur.push(j); len += w.w.length + (len ? 1 : 0);
    if (/[.?!…]$/.test(w.w) && j < fr.words.length - 1) {r.push(cur); cur = []; lin = 1; len = 0;}
  });
  if (cur.length) r.push(cur);
  return r;
};
export const Subs2L: React.FC<{D: any; t: number; top?: number; size?: number; ancho?: number; color?: string; font?: string; desde?: number}> =
  ({D, t, top = 200, size = 64, ancho = 20, color = '#FFD23F', font = 'Montserrat', desde = 0}) => {
  const F = D.frases; if (t < desde) return null;
  let i = -1; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  if (i < 0) return null;
  const fr = F[i]; if (t > fr.words[fr.words.length - 1].b + 0.6 && i < F.length - 1) return null;
  const claves = (fr.clave || '').split('|').map(nz).filter(Boolean);
  const esClave = (w: string) => claves.some(c => nz(w) === c || (c.length > 3 && nz(w).startsWith(c)));
  const TR = tramos(fr, ancho); let n = 0;
  for (let k = 0; k < TR.length; k++) if (t >= fr.words[TR[k][0]].a - 0.04) n = k;
  const a0 = fr.words[TR[n][0]].a - 0.04, o = interpolate(t, [a0, a0 + 0.1], [0, 1], cl), y = interpolate(t, [a0, a0 + 0.15], [12, 0], cl);
  return <div style={{position: 'absolute', left: 60, right: 60, top, textAlign: 'center', opacity: o, transform: `translateY(${y}px)`}}>
    <span style={{fontFamily: font, fontWeight: 800, fontSize: size, lineHeight: 1.18, color: '#fff', textTransform: 'uppercase',
      textShadow: '0 4px 0 rgba(0,0,0,.65), 0 0 24px rgba(0,0,0,.85)'}}>
      {TR[n].map((j, k) => <span key={j} style={{color: esClave(fr.words[j].w) ? color : '#fff', opacity: t >= fr.words[j].a - 0.04 ? 1 : 0.35}}>
        {(k ? ' ' : '') + fr.words[j].w.replace(/[«»"]/g, '')}</span>)}
    </span>
  </div>;
};
