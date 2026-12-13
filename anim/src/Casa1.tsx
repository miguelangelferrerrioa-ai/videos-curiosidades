// @ts-nocheck
// Vídeo 33 — Alguien vive en tu casa · Parte 1 (serie POV con votos A/B). Mismo estilo que «Enterrado vivo»: tus ojos en Blender
// (motor/blender_casa1.py → public/casa1/*.mp4/jpg) + la cámara de seguridad en blanco y negro con hora y REC, y el móvil.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './casa1.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const AMAR = '#FFD23F', ROJO = '#ff3b30';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
const fase = (t: number) => {let k = 0; for (let i = 0; i < F.length; i++) if (t >= T(i) - 0.05) k = i; return k;};
const MONO = 'JetBrains Mono', SANS = 'Montserrat';

// ---------- subtítulos: grupos de hasta ~3 palabras / 16 letras, caja negra de subtitulado ----------
const CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && nz(w) === c || (c.length > 3 && nz(w).startsWith(c)));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number}> = ({t}) => {
  if (t < 2.4) return null;  // el gancho manda en los primeros segundos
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
        {vis.map((j, k) => <span key={j} style={{color: esClave(i, fr.words[j].w) ? AMAR : '#fff', marginLeft: k ? 26 : 0}}>{fr.words[j].w.replace(/[«»"]/g, '')}</span>)}
      </span>
    </div>
  </div>;
};



// ---------- ruido de cámara de móvil con poca luz ----------
const Ruido: React.FC<{f: number; k: number}> = ({f, k}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: k}}>
  <filter id="rn"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rn)" />
</svg>;
const Bloques: React.FC<{f: number; k: number}> = ({f, k}) => {  // macrobloques de compresión en los golpes y saltos
  if (k < 0.05) return null;
  const n = Math.floor(6 + 20 * k);
  return <>{Array.from({length: n}).map((_, j) => {const x = Math.floor(hash(f, j) * 16) * 68, y = Math.floor(hash(j, f) * 28) * 68, s = 68 * (1 + Math.floor(hash(f + j, 3) * 3));
    return <div key={j} style={{position: 'absolute', left: x, top: y, width: s, height: s * 0.5, background: `rgba(${60 + hash(j, 9) * 60},${45 + hash(j, 8) * 40},${30 + hash(j, 7) * 30},${0.35 * k})`, mixBlendMode: 'hard-light'}} />;})}</>;
};


// ---------- cifras grandes ----------
const Cifra: React.FC<{t: number; a: number; b: number; txt: string; sub?: string; y?: number; color?: string}> = ({t, a, b, txt, sub, y = 1220, color = AMAR}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 170, lineHeight: 1, color, textShadow: '0 0 30px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -4}}>{txt}</div>
    {sub && <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 52, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000', textTransform: 'uppercase'}}>{sub}</div>}
  </div>;
};



const Clip: React.FC<{src: string; a: number; b: number; dur: number; brillo?: number; cctv?: boolean}> = ({src, a, b, dur, brillo = 1.05, cctv}) => {
  const rate = Math.min(1.6, Math.max(0.55, dur / (b - a)));
  return <Sequence from={Math.round(a * FPS)} durationInFrames={Math.round((b - a) * FPS) + 1}>
    <AbsoluteFill style={{filter: cctv ? 'grayscale(1) contrast(1.35) brightness(1.05) blur(0.8px)' : `saturate(0.9) contrast(1.1) brightness(${brillo}) blur(0.3px)`}}>
      <OffthreadVideo src={staticFile('casa1/' + src + '.mp4')} muted playbackRate={rate} style={{width: W, height: H}} />
    </AbsoluteFill>
  </Sequence>;
};
const Fija: React.FC<{src: string; a: number; b: number; t: number; z0?: number; z1?: number; ox?: number; oy?: number; filtro?: string}> = ({src, a, b, t, z0 = 1.04, z1 = 1.14, ox = 50, oy = 50, filtro = 'saturate(0.9) contrast(1.1)'}) => {
  if (t < a || t > b + 0.05) return null;
  const z = interpolate(t, [a, b], [z0, z1], cl);
  return <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: `${ox}% ${oy}%`, filter: filtro}}><Img src={staticFile('casa1/' + src)} style={{width: W, height: H}} /></AbsoluteFill>;
};
// rótulos de la cámara de seguridad
const pad = (n: number) => String(Math.floor(n)).padStart(2, '0');
const CCTV: React.FC<{t: number; t0: number; f: number; hora?: number}> = ({t, t0, f, hora = 11 * 3600 + 2 * 60 + 7}) => {
  const s = hora + (t - t0);
  return <>
    <Ruido f={f} k={0.28} />
    <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.18) 0px, rgba(0,0,0,0.18) 2px, rgba(0,0,0,0) 2px, rgba(0,0,0,0) 5px)'}} />
    <div style={{position: 'absolute', left: 50, bottom: 120, fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', textShadow: '2px 2px 0 #000'}}>CAM 01 · DORMITORIO</div>
    <div style={{position: 'absolute', left: 50, bottom: 60, fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', textShadow: '2px 2px 0 #000'}}>MAR {pad(s / 3600)}:{pad((s / 60) % 60)}:{pad(s % 60)}</div>
    <div style={{position: 'absolute', right: 50, bottom: 60, fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', textShadow: '2px 2px 0 #000', display: 'flex', alignItems: 'center', gap: 14}}>
      <div style={{width: 30, height: 30, borderRadius: 15, background: ROJO, opacity: Math.floor(t * 2) % 2 ? 1 : 0.2}} />REC</div>
  </>;
};
// el móvil con la notificación de la cámara
const Movil: React.FC<{t: number; a: number; b: number; aviso: number}> = ({t, a, b, aviso}) => {
  if (t < a || t > b) return null;
  const y = interpolate(t, [a, a + 0.5], [500, 0], {...cl, easing: Easing.out(Easing.cubic)}), o = interpolate(t, [b - 0.25, b], [1, 0], cl);
  const n = interpolate(t, [aviso - 0.1, aviso + 0.2], [-260, 0], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 170, top: 470, width: 740, height: 1250, borderRadius: 80, background: 'linear-gradient(160deg,#1f2a44,#0d111c)', border: '16px solid #111', boxShadow: '0 30px 120px rgba(0,0,0,0.8)',
    transform: `translateY(${y}px) rotate(-3deg)`, opacity: o, overflow: 'hidden'}}>
    <div style={{textAlign: 'center', marginTop: 140, fontFamily: SANS, fontWeight: 600, fontSize: 170, color: '#fff'}}>11:02</div>
    <div style={{textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 40, color: '#cfd6e6'}}>martes</div>
    {t >= aviso - 0.1 && <div style={{position: 'absolute', left: 30, right: 30, top: 470, transform: `translateY(${n}px)`, background: 'rgba(240,240,245,0.95)', borderRadius: 40, padding: '28px 30px', display: 'flex', gap: 24, alignItems: 'center'}}>
      <div style={{width: 90, height: 90, borderRadius: 22, background: ROJO, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 54, flexShrink: 0}}>●</div>
      <div><div style={{fontFamily: SANS, fontWeight: 800, fontSize: 38, color: '#111'}}>Cámara · ahora</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 40, color: '#222', lineHeight: 1.15}}>Movimiento detectado: <b>dormitorio</b></div></div>
    </div>}
  </div>;
};
const Grande: React.FC<{t: number; a: number; b: number; txt: React.ReactNode; y?: number; color?: string; size?: number}> = ({t, a, b, txt, y = 1250, color = '#fff', size = 110}) => {
  if (t < a || t > b) return null;
  return <div style={{position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color,
    textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)', opacity: interpolate(t, [a, a + 0.1, b - 0.25, b], [0, 1, 1, 0], cl),
    transform: `scale(${interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK})})`}}>{txt}</div>;
};

export const Casa1: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t);
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const esCctv = t >= S(5) && t < S(8);
  const noche = t >= S(9);
  const SALE = kw(6, 'alguien');
  const glitch = Math.max(0, 1 - Math.abs(t - SALE) / 0.35) + Math.max(0, 1 - Math.abs(t - S(7)) / 0.3);
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${(hash(f, 1) - 0.5) * 20 * glitch}px, 0)`}}>
      <Clip src="nevera" a={0} b={S(2)} dur={9} />
      <Fija src="ducha.jpg" a={S(2)} b={S(3)} t={t} z0={1.02} z1={1.15} oy={40} />
      <Fija src="camara.jpg" a={S(3)} b={S(4)} t={t} z0={1.0} z1={1.18} ox={45} oy={35} />
      {t >= S(4) && t < S(5) && <AbsoluteFill style={{filter: 'blur(14px) brightness(0.45)'}}><Fija src="camara.jpg" a={S(4)} b={S(5)} t={t} z0={1.2} z1={1.25} /></AbsoluteFill>}
      <Clip src="cctv" a={S(5)} b={S(7)} dur={5} cctv />
      <Fija src="cctv_fin.jpg" a={S(7)} b={S(8)} t={t} z0={1.0} z1={1.9} ox={38} oy={55} filtro="grayscale(1) contrast(1.35) blur(1.2px)" />
      <Clip src="altillo" a={S(8)} b={S(9)} dur={7} brillo={1.1} />
      <Clip src="noche" a={S(9)} b={S(10)} dur={5} brillo={2.5} />
      <Clip src="cama" a={S(10)} b={D.total + 0.1} dur={9} brillo={3.0} />
      {esCctv && <CCTV t={t} t0={S(5)} f={f} />}
      {!esCctv && <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) ${noche ? 25 : 40}%, rgba(0,0,0,${noche ? 0.65 : 0.6}) 100%)`}} />}
      {!esCctv && <Ruido f={f} k={noche ? 0.22 : 0.1} />}
      <Bloques f={f} k={Math.min(1, glitch)} />
    </AbsoluteFill>
    <Movil t={t} a={S(4)} b={S(5) + 0.2} aviso={kw(4, 'movimiento')} />
    {/* gancho */}
    {t < 2.9 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.6, 2.9], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 1 · TÚ DECIDES</div>
      {['ALGUIEN VIVE', 'EN TU CASA'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 130, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Grande t={t} a={kw(6, 'alguien')} b={S(7)} txt="SALE ALGUIEN" size={130} color={ROJO} y={1350} />
    <Cifra t={t} a={kw(7, '2008')} b={S(8) - 0.05} txt="2008" sub="Japón · caso real" y={1200} />
    <Cifra t={t} a={kw(8, '58')} b={kw(8, 'llevaba') - 0.1} txt="58 AÑOS" sub="en el altillo del armario" y={1200} />
    <Cifra t={t} a={kw(8, 'llevaba')} b={kw(8, 'colchon') - 0.1} txt="~1 AÑO" sub="viviendo allí" y={1200} />
    <Grande t={t} a={kw(8, 'colchon')} b={S(9) - 0.05} txt={<>COLCHÓN<br /><span style={{color: AMAR}}>Y DUCHA</span></>} size={100} y={1250} />
    <Grande t={t} a={kw(10, 'respiracion')} b={S(11)} txt={<>NO ES<br /><span style={{color: ROJO}}>LA TUYA</span></>} size={120} y={1300} />
    {i >= 11 && <AbsoluteFill style={{background: 'rgba(0,0,0,0.45)'}} />}
    {i >= 11 && [['A', 'ABRES', 'EL ARMARIO', '#4da3ff', kw(11, 'abres')], ['B', 'FINGES DORMIR', 'Y LLAMAS A LA POLICÍA', AMAR, kw(11, 'finges')]].map(([l, a1, a2, cc, a0], k) => t >= (a0 as number) - 0.25 &&
      <div key={l as string} style={{position: 'absolute', left: 60, right: 60, top: 540 + k * 400, height: 340, borderRadius: 36, background: 'rgba(12,12,14,0.92)', border: `6px solid ${cc}`, display: 'flex', alignItems: 'center', gap: 30, padding: '0 36px',
        transform: `scale(${interpolate(t, [(a0 as number) - 0.25, a0 as number], [0.5, 1], {...cl, easing: BACK}) * (i === 12 ? 1 + 0.03 * Math.sin(t * 6 + k * 3) : 1)})`}}>
        <div style={{width: 190, height: 190, borderRadius: 95, flexShrink: 0, background: cc as string, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 145, color: '#111', lineHeight: 1}}>{l}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 58, color: '#fff', lineHeight: 1.08}}>{a1}<br /><span style={{color: cc as string}}>{a2}</span></div>
      </div>)}
    {i === 12 && t >= kw(12, 'votado') - 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1380, textAlign: 'center',
      transform: `scale(${interpolate(t, [kw(12, 'votado') - 0.3, kw(12, 'votado')], [0.5, 1], {...cl, easing: BACK})})`}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 62, color: '#111', whiteSpace: 'nowrap'}}>VOTA EN COMENTARIOS ▼</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 20, textShadow: '0 0 12px #000'}}>LO MÁS VOTADO DECIDE LA PARTE 2</div>
    </div>}
    {(i < 11) && <Subtitulo t={t} />}
    {audio && <Audio src={staticFile('casa1/mezcla.wav')} />}
  </AbsoluteFill>;
};

export const CasaPortada1: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'grayscale(1) contrast(1.35) brightness(1.1)'}}><Img src={staticFile('casa1/cctv_fin.jpg')} style={{width: W, height: H, transform: 'scale(1.35)', transformOrigin: '38% 55%'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 170, textAlign: 'center'}}>
    {['ALGUIEN VIVE', 'EN TU CASA'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 140, lineHeight: 1.02, color: k === 1 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1450, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 86, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>Y SALE DE TU ARMARIO</div>
  <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 1</div>
  <div style={{position: 'absolute', left: 50, bottom: 60, fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', textShadow: '2px 2px 0 #000'}}>CAM 01 · DORMITORIO · REC ●</div>
</AbsoluteFill>;
