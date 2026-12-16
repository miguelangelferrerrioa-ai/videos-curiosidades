// @ts-nocheck
// Vídeo 41 — Alguien vive en tu casa · Parte 3, FINAL A (ganó «abres los ojos»). Cierra la serie.
// Planos fijos de Blender (motor/blender_casa3.py → public/casa3a/*.jpg) con movimiento de cámara 2D, subtítulos en mono,
// el dato real (Denver 1941, «el Hombre Araña de Denver»), sirenas rojo/azul y pregunta abierta al final (sin votos).
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './casa3a.json';

export const FPS3 = 24;
const FPS = FPS3, W = 1080, H = 1920;
const F = D.frases;
const AMAR = '#FFD23F', ROJO = '#ff3b30', AZUL = '#2f6bff';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;
const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
const fase = (t: number) => {let k = 0; for (let i = 0; i < F.length; i++) if (t >= T(i) - 0.05) k = i; return k;};
const MONO = 'JetBrains Mono', SANS = 'Montserrat';

const CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && (nz(w) === c || (c.length > 3 && nz(w).startsWith(c))));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay|si)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number}> = ({t}) => {
  if (t < 2.6) return null;
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.1) i = k;
  const fr = F[i], tr = TROZOS[i];
  if (t > fr.words[fr.words.length - 1].b + 0.7 && i < F.length - 1) return null;
  let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  const vis = tr[n].filter(j => t >= fr.words[j].a - 0.04);
  if (!vis.length) return null;
  const a0 = fr.words[tr[n][0]].a - 0.04, p = interpolate(t, [a0, a0 + 0.12], [0.85, 1], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 170, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${p})`, background: 'rgba(0,0,0,0.88)', padding: '14px 26px 10px'}}>
      <span style={{fontFamily: MONO, fontWeight: 800, fontSize: 82, lineHeight: 1.05, color: '#fff', textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : '#fff', marginLeft: k ? 26 : 0}}>{fr.words[j].w.replace(/[«»"¿?]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};
const Ruido: React.FC<{f: number; k: number}> = ({f, k}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: k}}>
  <filter id="rn3"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rn3)" />
</svg>;
const Cifra: React.FC<{t: number; a: number; b: number; txt: string; sub?: string; y?: number; color?: string}> = ({t, a, b, txt, sub, y = 1150, color = AMAR}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.2, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 220, lineHeight: 1, color, textShadow: '0 0 30px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -4}}>{txt}</div>
    {sub && <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 18, textShadow: '0 0 16px #000, 3px 3px 0 #000', textTransform: 'uppercase'}}>{sub}</div>}
  </div>;
};
const Grande: React.FC<{t: number; a: number; b: number; txt: React.ReactNode; y?: number; color?: string; size?: number}> = ({t, a, b, txt, y = 1250, color = '#fff', size = 110}) => {
  if (t < a || t > b) return null;
  return <div style={{position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color,
    textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)', opacity: interpolate(t, [a, a + 0.1, b - 0.25, b], [0, 1, 1, 0], cl),
    transform: `scale(${interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK})})`}}>{txt}</div>;
};
const LUZ = 'contrast(1.05) brightness(2.5) saturate(0.85)';
const Fija: React.FC<{src: string; a: number; b: number; t: number; z0?: number; z1?: number; ox?: number; oy?: number; filtro?: string}> = ({src, a, b, t, z0 = 1.03, z1 = 1.12, ox = 50, oy = 50, filtro = LUZ}) => {
  if (t < a || t > b + 0.05) return null;
  const z = interpolate(t, [a, b], [z0, z1], {...cl, easing: Easing.inOut(Easing.sin)});
  return <AbsoluteFill style={{transform: `scale(${z}) translate(${Math.sin(t * 1.3) * 4}px, ${Math.sin(t * 0.9 + 1) * 4}px)`, transformOrigin: `${ox}% ${oy}%`, filter: filtro}}><Img src={staticFile('casa3a/' + src)} style={{width: W, height: H}} /></AbsoluteFill>;
};

export const Casa3a: React.FC<{audio?: string}> = ({audio = 'casa3a/mezcla.wav'}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t);
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const ARRASTRA = kw(3, 'arrastra');
  const golpe = Math.max(0, 1 - Math.abs(t - ARRASTRA) / 0.35) + Math.max(0, 1 - Math.abs(t - kw(8, 'caliente')) / 0.3);
  const sirena = t >= S(7) && t < S(10);   // rojo/azul por la ventana
  const rojo = Math.floor(t * 3) % 2 === 0;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${(hash(f, 1) - 0.5) * 18 * golpe}px, ${(hash(f, 2) - 0.5) * 12 * golpe}px)`}}>
      <Fija src="a_ojos.jpg" a={0} b={S(2)} t={t} z0={1.0} z1={1.25} ox={48} oy={30} />
      <Fija src="a_techo.jpg" a={S(2)} b={S(4)} t={t} z0={1.0} z1={1.45} ox={45} oy={38} />
      <Fija src="a_ojos.jpg" a={S(4)} b={S(5)} t={t} z0={1.3} z1={1.4} ox={48} oy={25} filtro={LUZ + ' sepia(0.3) hue-rotate(-30deg)'} />
      {t >= S(5) && t < S(7) && <AbsoluteFill style={{filter: 'blur(9px) brightness(0.6)'}}><Fija src="a_desvan.jpg" a={S(5)} b={S(7)} t={t} z0={1.1} z1={1.25} /></AbsoluteFill>}
      <Fija src="a_sirenas.jpg" a={S(7)} b={S(8)} t={t} z0={1.0} z1={1.12} ox={60} oy={40} />
      <Fija src="a_desvan.jpg" a={S(8)} b={S(9)} t={t} z0={1.0} z1={1.18} ox={35} oy={55} />
      <Fija src="a_vacio.jpg" a={S(9)} b={D.total + 0.1} t={t} z0={1.0} z1={1.14} ox={40} oy={40} />
      {sirena && <AbsoluteFill style={{background: `radial-gradient(ellipse at ${rojo ? 85 : 95}% 35%, ${rojo ? 'rgba(255,40,40,0.55)' : 'rgba(40,90,255,0.6)'} 0%, rgba(0,0,0,0) 65%)`, mixBlendMode: 'screen'}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.6) 100%)'}} />
      <Ruido f={f} k={0.16} />
    </AbsoluteFill>
    {t < 2.7 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.4, 2.7], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 3 · FINAL · GANÓ LA A</div>
      {['ABRES LOS OJOS', 'Y ESTÁ AHÍ'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 104, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Grande t={t} a={kw(1, 'labios')} b={S(2)} txt="SHHH…" size={150} y={1250} />
    <Grande t={t} a={kw(4, 'escondia')} b={S(5)} txt={<>SE ESCONDÍA<br /><span style={{color: ROJO}}>DE ÉL</span></>} size={115} y={1250} />
    <Cifra t={t} a={kw(5, '1941')} b={S(6) - 0.05} txt="1941" sub="Denver · caso real" />
    <Cifra t={t} a={kw(6, 'casi')} b={kw(6, 'llamaron') - 0.1} txt="~1 AÑO" sub="escondido en el desván" />
    <Grande t={t} a={kw(6, 'llamaron')} b={S(7)} txt={<>EL HOMBRE ARAÑA<br /><span style={{color: AMAR}}>DE DENVER</span></>} size={100} y={1200} />
    <Grande t={t} a={kw(8, 'caliente') - 0.1} b={S(9)} txt={<>TODAVÍA<br /><span style={{color: ROJO}}>CALIENTE</span></>} size={130} y={1300} />
    {i >= 10 && <>
      <AbsoluteFill style={{background: 'rgba(0,0,0,0.35)'}} />
      <div style={{position: 'absolute', left: 50, right: 50, top: 560, textAlign: 'center', transform: `scale(${interpolate(t, [S(10), S(10) + 0.3], [0.6, 1], {...cl, easing: BACK})})`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 118, lineHeight: 1.05, color: '#fff', textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>¿VOLVERÍAS A DORMIR <span style={{color: AMAR}}>EN ESA CASA?</span></div>
        <div style={{display: 'inline-block', marginTop: 60, background: AMAR, padding: '18px 36px 12px', fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#111'}}>RESPONDE EN COMENTARIOS ▼</div>
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 46, color: '#fff', marginTop: 26, textShadow: '0 0 12px #000'}}>FIN DE «ALGUIEN VIVE EN TU CASA»</div>
      </div>
    </>}
    {i < 10 && <Subtitulo t={t} />}
    {audio && <Audio src={staticFile(audio)} />}
  </AbsoluteFill>;
};

export const CasaPortada3a: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.1) brightness(2.6) saturate(0.85)'}}><Img src={staticFile('casa3a/a_techo.jpg')} style={{width: W, height: H, transform: 'scale(1.3)', transformOrigin: '45% 38%'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 170, textAlign: 'center'}}>
    {['NO SE ESCONDÍA', 'DE TI'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 128, lineHeight: 1.02, color: k === 1 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1450, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 84, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>ALGUIEN VIVE EN TU DESVÁN</div>
  <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 3 · FINAL</div>
</AbsoluteFill>;
