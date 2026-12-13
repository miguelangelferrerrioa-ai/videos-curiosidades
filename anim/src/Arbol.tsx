// @ts-nocheck
// Vídeo 31 — El árbol que es dueño de sí mismo (Athens, Georgia). Curiosidad, estilo único «Blender cine», cámara documental.
// Planos de Blender (motor/blender_arbol.py con PLANO=…, videos/30-arbol/render_planos.sh) → public/arbol/*.mp4|jpg.
// Mismo montaje que Halifax.tsx: cada plano ocupa sus frases según la voz (arbol.json), subtítulos arriba, cifras abajo.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/800.css';
import D from './arbol.json';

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
const CAE = kw(6, 'cayó');                          // el roble toca el suelo en «cayó»
const CLIP = {gancho: 6.0, calle: 7.5, circulo: 6.5, tronco: 5.5, tormenta: 6.5, planton: 6.5, hoy: 7.0};
const SEPIA = (t: number) => (t >= S(2) && t < S(6) ? 1 : 0);
const PL = [
  {p: 'gancho', a: 0, b: S(2)},
  {p: 'calle', a: S(2), b: S(3)},
  {p: 'circulo', a: S(3), b: S(4)},
  {p: 'tronco', a: S(4), b: S(5)},
  {p: 'fija_calle', a: S(5), b: S(6), kb: [1.0, 1.15, 0, 20]},
  {p: 'tormenta', a: S(6), b: S(7), fija: 4.3, en: CAE},
  {p: 'planton', a: S(7), b: S(8)},
  {p: 'hoy', a: S(8), b: S(9)},
  {p: 'final', a: S(9), b: D.total, kb: [1.0, 1.12, 0, -30]},
];
const Plano: React.FC<{q: any}> = ({q}) => {
  const f = useCurrentFrame(), dur = q.b - q.a, k = f / FPS / dur;
  if (q.kb) {
    const [s0, s1, x, y] = q.kb, e = Easing.inOut(Easing.sin)(Math.min(1, k));
    return <AbsoluteFill style={{transform: `scale(${s0 + (s1 - s0) * e}) translate(${x * e}px, ${y * e}px)`}}>
      <Img src={staticFile(`arbol/${q.p}.jpg`)} style={{width: W, height: H}} />
    </AbsoluteFill>;
  }
  const c = CLIP[q.p], rate = q.fija ? q.fija / (q.en - q.a) : Math.min(1.6, Math.max(0.55, c / dur));
  return <OffthreadVideo src={staticFile(`arbol/${q.p}.mp4`)} muted playbackRate={rate} style={{width: W, height: H}} />;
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
  {a: kw(3, '8') - 0.1, b: S(4), big: '8 PIES', s: '≈ 2,4 METROS ALREDEDOR'},
  {a: kw(6, '1942') - 0.1, b: S(7), big: '1942', s: 'EL ROBLE CAE'},
  {a: kw(7, 'bellotas') - 0.3, b: S(8), big: '1946', s: 'NACE DE UNA BELLOTA'},
  {a: kw(8, 'heredado') - 0.2, b: S(9), big: 'EL HIJO', s: 'HEREDÓ SU TIERRA'},
];

// ---------- papeles: la escritura (siglo XIX) y el periódico de 1890 ----------
const SERIF = 'Georgia, "Times New Roman", serif';
const Papel: React.FC<{t: number; a: number; b: number; children: React.ReactNode; rot?: number; fondo?: string}> = ({t, a, b, children, rot = -3, fondo = '#efe4c8'}) => {
  if (t < a || t > b) return null;
  const e = interpolate(t, [a, a + 0.45], [0, 1], {...cl, easing: BACK}), o = interpolate(t, [b - 0.3, b], [1, 0], cl);
  return <div style={{position: 'absolute', left: 110, right: 110, top: 520, transform: `translateY(${(1 - e) * 500}px) rotate(${rot + (1 - e) * 8}deg) scale(${0.9 + 0.1 * e})`, opacity: o,
    background: fondo, padding: '54px 56px', boxShadow: '0 30px 80px rgba(0,0,0,0.6)', borderRadius: 4, color: '#2b2116', fontFamily: SERIF}}>{children}</div>;
};
const Lluvia: React.FC<{f: number}> = ({f}) => <svg width={W} height={H} style={{position: 'absolute', inset: 0}}>
  {Array.from({length: 140}, (_, k) => {const x = (hash(k, 1) * W + f * 9) % W, y = (hash(k, 2) * H + f * 95 * (0.8 + hash(k, 3) * 0.5)) % H;
    return <line key={k} x1={x} y1={y} x2={x - 14} y2={y + 70} stroke="rgba(200,215,235,0.35)" strokeWidth={2.5} />;})}
</svg>;

export const Arbol: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS;
  const e = t - CAE, sac = e > 0 && e < 1.0 ? 1 - e : 0, blanco = 0;   // tiembla cuando el roble toca el suelo
  const sep = SEPIA(t), lluvia = t >= S(6) && t < S(7);
  const dx = (hash(f, 1) - 0.5) * 36 * sac, dy = (hash(f, 2) - 0.5) * 36 * sac;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.05)`, filter: sep ? 'sepia(0.75) contrast(1.08) saturate(0.85) brightness(0.95)' : 'contrast(1.1) saturate(1.05)'}}>
      {PL.map(q => <Sequence key={q.p} from={Math.round(q.a * FPS)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * FPS))}><Plano q={q} /></Sequence>)}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.6) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 65%, rgba(0,0,0,0.55) 100%)'}} />
    {lluvia && <Lluvia f={f} />}
    <Papel t={t} a={kw(2, 'escritura') - 0.25} b={S(5) - 0.1}>
      <div style={{fontSize: 40, fontStyle: 'italic', textAlign: 'center', marginBottom: 26, letterSpacing: 2}}>Escritura de propiedad</div>
      <div style={{fontSize: 44, lineHeight: 1.35, fontStyle: 'italic'}}>«Por el gran amor que le tengo, cedo a este roble la propiedad de sí mismo y de toda la tierra a ocho pies a su alrededor.»</div>
      <div style={{fontSize: 46, textAlign: 'right', marginTop: 30, fontStyle: 'italic'}}>— W. H. Jackson</div>
      <div style={{fontSize: 24, textAlign: 'center', marginTop: 18, fontFamily: MONO, opacity: 0.7}}>TEXTO DE LA PLACA (SEGÚN LA LEYENDA)</div>
      {t > kw(4, 'papel') - 0.1 && <div style={{position: 'absolute', left: 40, right: 40, top: '38%', textAlign: 'center', transform: `rotate(-14deg) scale(${interpolate(t, [kw(4, 'papel') - 0.1, kw(4, 'papel') + 0.15], [1.6, 1], {...cl, easing: BACK})})`,
        border: '10px solid #b3261e', color: '#b3261e', fontFamily: SANS, fontWeight: 800, fontSize: 70, padding: '10px 0', background: 'rgba(239,228,200,0.6)'}}>NUNCA ENCONTRADA</div>}
    </Papel>
    <Papel t={t} a={kw(5, '1890') - 0.25} b={S(6) - 0.05} rot={2} fondo="#e9e2cf">
      <div style={{fontSize: 30, textAlign: 'center', borderBottom: '3px double #2b2116', paddingBottom: 10, letterSpacing: 3}}>ATHENS WEEKLY BANNER · 12 DE AGOSTO DE 1890</div>
      <div style={{fontSize: 74, fontWeight: 800, textAlign: 'center', lineHeight: 1.05, margin: '26px 0'}}>EL ÁRBOL QUE ES DUEÑO DE SÍ MISMO</div>
      <div style={{fontSize: 24, textAlign: 'center', fontFamily: MONO, opacity: 0.7}}>RECREACIÓN</div>
    </Papel>
    <Bloque t={t} a={0} b={T(1) - 0.1} top={190}>
      <div style={grande('#fff', 104)}>ESTE ÁRBOL ES</div>
      <div style={{...grande(AMAR, 104), marginTop: 6}}>DUEÑO DE<br />SÍ MISMO</div>
    </Bloque>
    {CIFRAS.map((c, k) => <Bloque key={k} t={t} a={c.a} b={c.b} top={1320}>
      <div style={grande(AMAR, 150)}>{c.big}</div>
      <div style={sub}>{c.s}</div>
    </Bloque>)}
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('arbol/mezcla.wav')} />}
  </AbsoluteFill>;
};

export const ArbolPortada: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.08) brightness(1.05)'}}>
    <Img src={staticFile('arbol/portada.jpg')} style={{width: W, height: H}} />
  </AbsoluteFill>
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 35%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.6) 100%)'}} />
  <div style={{position: 'absolute', left: 30, right: 30, top: 170, textAlign: 'center'}}>
    <div style={grande('#fff', 110)}>ESTE ÁRBOL ES</div>
    <div style={{...grande(AMAR, 116), marginTop: 6}}>DUEÑO DE<br />SÍ MISMO</div>
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1500, textAlign: 'center', ...grande('#fff', 84)}}>Y DE SU TIERRA</div>
</AbsoluteFill>;
