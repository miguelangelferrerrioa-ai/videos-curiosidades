// @ts-nocheck
// Vídeo 30 — Centralia: el pueblo que arde bajo tierra desde 1962. Curiosidad, estilo único «Blender cine», cámara documental.
// Planos de Blender (motor/blender_centralia.py con PLANO=…, videos/30-centralia/render_planos.sh) → public/centralia/*.mp4|jpg.
// Mismo montaje que Halifax.tsx: cada plano ocupa sus frases según la voz (centralia.json), subtítulos arriba, cifras abajo.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/800.css';
import D from './centralia.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const AMAR = '#FFD23F';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;
const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
const S = (i: number) => (i === 0 ? 0 : i >= F.length ? D.total : T(i) - 0.3);
const MONO = 'JetBrains Mono', SANS = 'Montserrat';

// ---------- planos ----------
const ABRE = kw(6, 'abre');                         // el suelo se abre en «abre»
const CLIP = {gancho: 7.5, pueblo: 5.5, corte: 7.5, arder: 4.5, socavon: 10.0, derribo: 5.5, hoy: 7.0};
const PL = [
  {p: 'gancho', a: 0, b: S(2)},
  {p: 'pueblo', a: S(2), b: S(3)},
  {p: 'corte', a: S(3), b: S(4)},
  {p: 'arder', a: S(4), b: S(5)},
  {p: 'humo', a: S(5), b: S(6), kb: [1.0, 1.18, 0, 40]},
  {p: 'socavon', a: S(6), b: S(9), fija: 2.0, en: ABRE},
  {p: 'derribo', a: S(9), b: S(10)},
  {p: 'hoy', a: S(10), b: S(11)},
  {p: 'final', a: S(11), b: D.total, kb: [1.0, 1.12, 0, -40]},
];
const Plano: React.FC<{q: any}> = ({q}) => {
  const f = useCurrentFrame(), dur = q.b - q.a, k = f / FPS / dur;
  if (q.kb) {
    const [s0, s1, x, y] = q.kb, e = Easing.inOut(Easing.sin)(Math.min(1, k));
    return <AbsoluteFill style={{transform: `scale(${s0 + (s1 - s0) * e}) translate(${x * e}px, ${y * e}px)`}}>
      <Img src={staticFile(`centralia/${q.p}.jpg`)} style={{width: W, height: H}} />
    </AbsoluteFill>;
  }
  const c = CLIP[q.p], rate = q.fija ? q.fija / (q.en - q.a) : Math.min(1.6, Math.max(0.55, c / dur));
  return <OffthreadVideo src={staticFile(`centralia/${q.p}.mp4`)} muted playbackRate={rate} style={{width: W, height: H}} />;
};

// ---------- subtítulos (mismo sistema que Enterrado vivo) ----------
const CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && (nz(w) === c || (c.length > 3 && nz(w).startsWith(c))));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w) && !/^\d+:\d+$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number}> = ({t}) => {
  if (t < T(1) - 0.1) return null;  // el titular del gancho dice lo mismo
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  const fr = F[i], tr = TROZOS[i];
  if (t > fr.words[fr.words.length - 1].b + 0.7 && i < F.length - 1) return null;
  let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  const vis = tr[n].filter(j => t >= fr.words[j].a - 0.04);
  if (!vis.length) return null;
  const a0 = fr.words[tr[n][0]].a - 0.04, p = interpolate(t, [a0, a0 + 0.12], [0.85, 1], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 170, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${p})`, background: 'rgba(0,0,0,0.85)', padding: '14px 26px 10px'}}>
      <span style={{fontFamily: MONO, fontWeight: 800, fontSize: 76, lineHeight: 1.05, color: '#fff', textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : '#fff', marginLeft: k ? 24 : 0}}>{fr.words[j].w.replace(/[«»"]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};

// ---------- titulares y cifras ----------
const Bloque: React.FC<{t: number; a: number; b: number; top: number; children: React.ReactNode}> = ({t, a, b, top, children}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.25], [1.5, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.06, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 30, right: 30, top, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>{children}</div>;
};
const grande = (c = '#fff', s = 130): React.CSSProperties => ({fontFamily: SANS, fontWeight: 800, fontSize: s, lineHeight: 1.02, color: c, textShadow: '0 0 40px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -2});
const sub: React.CSSProperties = {fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000'};
const CIFRAS = [
  {a: kw(2, '1.000') - 0.1, b: S(3), big: '1.000', s: 'VECINOS SOBRE CARBÓN'},
  {a: kw(3, '1962') - 0.1, b: S(4), big: '1962', s: 'MAYO · EL VERTEDERO'},
  {a: kw(6, '1981') - 0.1, b: S(7), big: '1981', s: 'UN NIÑO DE 12 AÑOS'},
  {a: kw(7, '46') - 0.1, b: S(8), big: '46 M', s: 'DE AGUJERO · GAS MORTAL'},
  {a: kw(10, '5') - 0.1, b: kw(10, '250') - 0.15, big: '5', s: 'VECINOS HOY'},
  {a: kw(10, '250') - 0.1, b: S(11), big: '250 AÑOS', s: 'MÁS DE FUEGO'},
];

export const Centralia: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS;
  const e = t - ABRE, sac = e > 0 && e < 1.5 ? 1 - e / 1.5 : 0, blanco = 0;   // tiembla cuando se abre el suelo
  const dx = (hash(f, 1) - 0.5) * 36 * sac, dy = (hash(f, 2) - 0.5) * 36 * sac;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.05)`, filter: 'contrast(1.12) saturate(0.92)'}}>
      {PL.map(q => <Sequence key={q.p} from={Math.round(q.a * FPS)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * FPS))}><Plano q={q} /></Sequence>)}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.6) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 65%, rgba(0,0,0,0.55) 100%)'}} />
    {blanco > 0 && <AbsoluteFill style={{background: '#fff8ea', opacity: blanco}} />}
    <Bloque t={t} a={0} b={T(1) - 0.1} top={190}>
      <div style={grande('#fff', 118)}>ARDE BAJO<br />TIERRA</div>
      <div style={{...grande(AMAR, 96), marginTop: 12}}>DESDE 1962</div>
    </Bloque>
    {CIFRAS.map((c, k) => <Bloque key={k} t={t} a={c.a} b={c.b} top={1320}>
      <div style={grande(AMAR, 150)}>{c.big}</div>
      <div style={sub}>{c.s}</div>
    </Bloque>)}
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('centralia/mezcla.wav')} />}
  </AbsoluteFill>;
};

export const CentraliaPortada: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.12) saturate(1.05) brightness(1.05)'}}>
    <Img src={staticFile('centralia/portada.jpg')} style={{width: W, height: H}} />
  </AbsoluteFill>
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 35%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.6) 100%)'}} />
  <div style={{position: 'absolute', left: 30, right: 30, top: 170, textAlign: 'center'}}>
    <div style={grande('#fff', 124)}>ARDE BAJO<br />TIERRA</div>
    <div style={{...grande(AMAR, 104), marginTop: 14}}>DESDE 1962</div>
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1480, textAlign: 'center', ...grande('#fff', 100)}}>CENTRALIA</div>
</AbsoluteFill>;
