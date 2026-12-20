// @ts-nocheck
// Vídeo 35 · Shorts/TikTok (1080×1920) cortados de la EDICIÓN NUEVA (Edicion35 + largo35.json):
// un invento por Short, sin «Número X» ni el avance del siguiente; el montaje horizontal entero (fotos, clips, rótulos,
// música continua) a lo ancho en el centro, copia desenfocada de fondo, titular arriba y subtítulos grandes abajo.
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing} from 'remotion';
import {Edicion35} from './Edicion35';
import P from './largo35.json';
import TC from './short35_tiempos.json';   // cortes medidos en la voz real (motor/d35/shorts_tiempos.py)

const FPS = 24, FIN = 2.6, cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const SANS = 'Montserrat, Arial Black, sans-serif', AMAR = '#F59E0B';
export const CORTES35N = [
  {id: 'Short35a', n: 5, titulo: 'LA CHOCOLATINA QUE INVENTÓ EL MICROONDAS'},
  {id: 'Short35b', n: 2, titulo: 'LA PENICILINA NACIÓ DE UN DESCUIDO'},
  {id: 'Short35c', n: 4, titulo: 'LOS RAYOS X SE DESCUBRIERON POR ERROR'},
  {id: 'Short35d', n: 9, titulo: 'EL SUPER GLUE ERA UN FRACASO'},
  {id: 'Short35e', n: 1, titulo: 'UNAS PALOMAS Y EL ECO DEL BIG BANG'},
  {id: 'Short35f', n: 8, titulo: 'UN PERRO Y UNOS CARDOS INVENTARON EL VELCRO'},
  {id: 'Short35g', n: 6, titulo: 'EL PÓSIT ERA UN PEGAMENTO FALLIDO'},
];
const limpio = (w: string) => w.replace(/[^\p{L}\p{N}]/gu, '').toUpperCase();
// tramo [a, b] del largo: desde la 3.ª palabra (sin «Número X.») hasta antes de «Y el siguiente… / Y atención…»
export const tramo35 = (n: number) => {
  const bd = P.badges.find(x => x.n === n); const ws = P.words.filter(w => w.a >= bd.t && w.a < bd.t + bd.d);
  const kT = ws.findIndex((w, k) => k > ws.length - 25 && limpio(w.w) === 'Y' && /[.…]$/.test(ws[k - 1].w) && ws.slice(k, k + 3).some(x => /atenci|siguiente/i.test(x.w)));
  const {a, b} = TC[n];   // a: tras «Número X.»; b: donde acaba de verdad la última frase
  return {a, b: b + 0.35, voz: b, ws: ws.slice(2, kT > 0 ? kT : ws.length)};
};
export const durShort35 = (n: number) => {const r = tramo35(n); return Math.round((r.b - r.a + FIN) * FPS);};

// subtítulos: bloques de hasta 3 palabras, cortando en la puntuación
const bloques = (ws) => {const out = []; let cur = [];
  for (const w of ws) {cur.push(w); if (cur.length === 3 || /[.,:;…?!]$/.test(w.w)) {out.push(cur); cur = [];}}
  if (cur.length) out.push(cur); return out;};

export const Short35: React.FC<{n: number; titulo: string}> = ({n, titulo}) => {
  const f = useCurrentFrame(), t = f / FPS; const {a, b, voz, ws} = tramo35(n); const T = a + t; const L = b - a;
  const bl = bloques(ws); const act = bl.find((g, k) => T >= g[0].a - 0.05 && T < (bl[k + 1] ? bl[k + 1][0].a - 0.05 : g[g.length - 1].b + 0.4));
  const fin = interpolate(t, [L, L + 0.35], [0, 1], cl);
  const ent = interpolate(t, [0, 0.35], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const W = 1080, k = W / 1920, H = 1080 * k, Y = 700;
  return <AbsoluteFill style={{background: '#0B1220'}}>
    {/* fondo: el mismo plano, a pantalla completa y desenfocado */}
    <AbsoluteFill style={{filter: 'blur(28px) brightness(0.42) saturate(1.2)'}}>
      <div style={{position: 'absolute', left: (W - 1920 * 1.78) / 2, top: 0, width: 1920, height: 1080, transform: 'scale(1.78)', transformOrigin: '0 0'}}>
        <Sequence from={-Math.round(a * FPS)}><Edicion35 fondo /></Sequence></div>
    </AbsoluteFill>
    {/* montaje horizontal entero, con audio */}
    <div style={{position: 'absolute', left: 0, top: Y, width: W, height: H, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.7)', borderTop: `4px solid ${AMAR}`, borderBottom: `4px solid ${AMAR}`}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transform: `scale(${k})`, transformOrigin: '0 0'}}>
        <Sequence from={-Math.round(a * FPS)}><Edicion35 sinBadge vozHasta={voz} musHasta={b + FIN} desde={a} sfxVol={0.7} /></Sequence></div>
    </div>
    {/* titular: grande en el fotograma 0 */}
    <div style={{position: 'absolute', left: 60, right: 60, top: 230, textAlign: 'center', opacity: 1 - fin}}>
      <div style={{display: 'inline-block', fontFamily: SANS, fontWeight: 800, fontSize: 34, letterSpacing: 4, color: '#0B1220', background: AMAR, padding: '8px 20px', borderRadius: 6}}>INVENTO POR ERROR</div>
      <div style={{marginTop: 26, fontFamily: SANS, fontWeight: 800, fontSize: 74, lineHeight: 1.08, color: '#fff', textShadow: '0 6px 24px rgba(0,0,0,0.8)', transform: `scale(${0.92 + 0.08 * ent})`}}>{titulo}</div>
    </div>
    {/* subtítulos */}
    {act && <div style={{position: 'absolute', left: 50, right: 50, top: Y + H + 120, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 84, lineHeight: 1.1, textShadow: '0 6px 20px rgba(0,0,0,0.9)', opacity: 1 - fin}}>
      {act.map((w, i) => <span key={i} style={{color: T >= w.a - 0.03 && T < w.b + 0.1 ? AMAR : '#fff'}}>{w.w.toUpperCase()} </span>)}
    </div>}
    {/* final: al vídeo completo */}
    <AbsoluteFill style={{background: 'rgba(11,18,32,0.92)', opacity: fin, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 82, color: '#fff', textAlign: 'center', lineHeight: 1.15, transform: `translateY(${(1 - fin) * 40}px)`}}>
        LOS <span style={{color: AMAR}}>16 INVENTOS</span><br />EN EL VÍDEO<br />COMPLETO</div>
    </AbsoluteFill>
  </AbsoluteFill>;
};
