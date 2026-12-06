// @ts-nocheck
// Vídeo 24 — El gato espía de la CIA (Acoustic Kitty). Estilo: «spy-titles» (Lemo-Opuscar) hecho en Blender como diorama de
// recortes de papel (motor/blender_gato.py → public/gato/blender.mp4). Aquí solo va encima: textura de papel, grano,
// sacudidas en los golpes y subtítulos en tira de papel negro (League Spartan, clave en amarillo), arriba.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/league-spartan/700.css';
import '@fontsource/league-spartan/900.css';
import D from './gato.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const K = '#1b1714', C = '#efe4c9', AMAR = '#FFD23F', R = '#d23a22';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.7, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;

// ---------- subtítulos: grupos de 2–4 palabras ----------
const CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && nz(w).startsWith(c));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 17)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});

const Subtitulo: React.FC<{t: number}> = ({t}) => {
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  const fr = F[i], tr = TROZOS[i];
  if (t > fr.words[fr.words.length - 1].b + 0.7 && i < F.length - 1) return null;
  let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  const vis = tr[n].filter(j => t >= fr.words[j].a - 0.04);
  if (!vis.length) return null;
  const a0 = fr.words[tr[n][0]].a - 0.04, p = interpolate(t, [a0, a0 + 0.2], [0.6, 1], {...cl, easing: BACK});
  const rot = (hash(i, n) - 0.5) * 3;
  return <div style={{position: 'absolute', left: 0, right: 0, top: 150, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${p}) rotate(${rot}deg)`, background: K, padding: '22px 36px 12px', boxShadow: '8px 10px 0 rgba(0,0,0,0.28)',
      clipPath: 'polygon(0 4%, 3% 0, 50% 3%, 97% 0, 100% 6%, 99% 96%, 96% 100%, 52% 97%, 2% 100%, 0 93%)', maxWidth: 960}}>
      <span style={{fontFamily: 'League Spartan', fontWeight: 900, fontSize: 98, lineHeight: 1, letterSpacing: 1, color: C, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : C, marginLeft: k ? 22 : 0}}>{fr.words[j].w.replace(/[«»"]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};

// ---------- golpes: pequeña sacudida de cámara en las revelaciones ----------
const GOLPES = () => [kw(0, 'millones'), kw(1, 'sovi'), kw(3, 'kitty'), kw(4, 'bater'), kw(6, 'problema'), kw(9, 'taxi'), kw(10, 'fracas'), kw(11, '1967'), kw(12, 'tachad')];
const sacudida = (t: number) => {let a = 0; for (const g of GOLPES()) {const k = t - g; if (k >= 0 && k < 0.35) a += 14 * Math.pow(1 - k / 0.35, 2);} const f = Math.round(t * FPS); return [(hash(f, 1) - 0.5) * 2 * a, (hash(f, 2) - 0.5) * 2 * a];};

const Grano: React.FC<{f: number}> = ({f}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'multiply', opacity: 0.22}}>
  <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={Math.floor(f / 2) % 50} /><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.4  0 0 0 0 0.35  0 0 0 -1.4 1.25" /></filter>
  <rect width={W} height={H} filter="url(#g)" />
</svg>;
const Papel = () => <>
  <Img src={staticFile('gato/papel.jpg')} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, mixBlendMode: 'multiply', opacity: 0.4}} />
  <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(20,12,6,0.32) 100%)'}} />
</>;

export const GatoBlender: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, [dx, dy] = sacudida(t);
  return <AbsoluteFill style={{background: K}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.02)`}}>
      <OffthreadVideo src={staticFile('gato/blender.mp4')} muted style={{width: W, height: H}} />
    </AbsoluteFill>
    <Papel />
    <Grano f={f} />
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('gato/mezcla.wav')} />}
  </AbsoluteFill>;
};

// portada: el gato con micrófono y batería + titular de 2 líneas en tiras de papel
const Tira: React.FC<{txt: string; top: number; rot: number; fondo: string; color: string; size: number}> = ({txt, top, rot, fondo, color, size}) =>
  <div style={{position: 'absolute', left: 0, right: 0, top, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `rotate(${rot}deg)`, background: fondo, padding: '26px 40px 10px', boxShadow: '10px 12px 0 rgba(0,0,0,0.3)',
      clipPath: 'polygon(0 4%, 3% 0, 50% 3%, 97% 0, 100% 6%, 99% 96%, 96% 100%, 52% 97%, 2% 100%, 0 93%)'}}>
      <span style={{fontFamily: 'League Spartan', fontWeight: 900, fontSize: size, lineHeight: 1, color, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>{txt}</span>
    </div>
  </div>;
export const GatoPortada: React.FC = () => <AbsoluteFill style={{background: 'rgb(170,45,25)'}}>
  <Img src={staticFile('gato/portada_fondo.png')} style={{width: W, height: H, transform: 'translateY(230px) scale(1.12)', transformOrigin: '50% 0%'}} />
  <Papel />
  <Tira txt="LA CIA CONVIRTIÓ" top={190} rot={-2} fondo={K} color={C} size={104} />
  <Tira txt="UN GATO EN ESPÍA" top={350} rot={1.5} fondo={R} color={AMAR} size={112} />
</AbsoluteFill>;
