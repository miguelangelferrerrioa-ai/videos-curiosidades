// @ts-nocheck
// Vídeo 25 — Enterrado vivo · Parte 1 (serie de ficción en 2.ª persona). Estilo «grabación encontrada» (Lemo-Opuscar,
// Liminal Found Footage) adaptado a la cámara de un móvil: el fondo es Blender (motor/blender_enterrado.py →
// public/enterrado/blender.mp4); aquí van el ruido de cámara de poca luz, REC y batería, subtítulos de subtitulado
// (mono, caja negra, clave en amarillo), las cifras, la pantalla del móvil y la tumba del siglo XIX como foto vieja.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './enterrado1.json';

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
  if (t < 2.0) return null;  // el gancho manda en los 2 primeros segundos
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

// ---------- golpes (los mismos que en Blender): sacudida + destello de exposición ----------
const GOLPES = () => {
  const g = [[kw(2, 'tierra'), 1], [kw(2, 'tierra') + 0.6, 0.6], [kw(2, 'cayendo') + 0.3, 0.8], [kw(3, 'enterrado'), 1.2],
    [kw(4, 'golpeas'), 0.7], [kw(4, 'golpeas') + 0.25, 0.7], [kw(4, 'tapa'), 0.8],
    [kw(8, 'tierra'), 0.5], [kw(8, 'toneladas'), 1.3], [kw(8, 'empujar') + 0.1, 0.9], [kw(8, 'sirve'), 0.5]];
  const o = F[14].words[F[14].words.length - 1].b + 0.5; g.push([o, 1], [o + 0.45, 1], [o + 0.9, 1.2]);
  return g;
};
const G = GOLPES();
const impulso = (t: number) => G.reduce((a, [g, f]) => {const k = t - g; return a + (k >= 0 && k < 0.45 ? f * (1 - k / 0.45) ** 2 : 0);}, 0);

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

// ---------- OSD de la cámara: REC, tiempo grabando, batería ----------
const hhmmss = (s: number) => {s = Math.floor(s); const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = s % 60; return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(x).padStart(2, '0')}`;};
const OSD: React.FC<{t: number; f: number}> = ({t, f}) => {
  const salto = t >= T(13) ? 3600 + 17 * 60 : 0;   // «Una hora después»: el contador salta
  const bat = t >= T(13) ? 1 : 3, rojo = t >= kw(10, '3');
  const st = {fontFamily: MONO, fontWeight: 700, fontSize: 40, color: '#fff', textShadow: '0 0 6px #000, 2px 2px 0 #000'};
  return <>
    <div style={{...st, position: 'absolute', left: 60, bottom: 70, display: 'flex', alignItems: 'center', gap: 16}}>
      <div style={{width: 26, height: 26, borderRadius: 13, background: ROJO, opacity: Math.floor(t * 1.6) % 2 ? 0.25 : 1, boxShadow: `0 0 14px ${ROJO}`}} />
      REC {hhmmss(37 + t + salto)}
    </div>
    <div style={{...st, position: 'absolute', right: 60, bottom: 70, display: 'flex', alignItems: 'center', gap: 12, color: rojo ? ROJO : '#fff', transform: `scale(${rojo ? interpolate(t, [kw(10, '3'), kw(10, '3') + 0.25], [1.8, 1], {...cl, easing: BACK}) : 1})`, transformOrigin: '100% 50%'}}>
      {bat}%
      <div style={{width: 64, height: 30, border: `4px solid ${rojo ? ROJO : '#fff'}`, borderRadius: 6, position: 'relative'}}>
        <div style={{position: 'absolute', left: 3, top: 3, bottom: 3, width: Math.max(3, 52 * bat / 100), background: ROJO, opacity: Math.floor(t * 2) % 2 ? 0.3 : 1}} />
        <div style={{position: 'absolute', right: -12, top: 6, width: 6, height: 10, background: rojo ? ROJO : '#fff'}} />
      </div>
    </div>
  </>;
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

// ---------- la pantalla del móvil ----------
const Movil: React.FC<{t: number; f: number}> = ({t, f}) => {
  const i = fase(t);
  if (i < 10 || i === 12) return null;
  const a = i === 10 ? T(10) : i === 13 ? T(13) : -1;
  const sube = a > 0 ? interpolate(t, [a, a + 0.5], [900, 0], {...cl, easing: Easing.out(Easing.cubic)}) : 0;
  const vibra = i === 13 && t < kw(13, 'mensaje') + 0.8 ? Math.sin(t * 90) * 10 : 0;
  const x = Math.sin(t * 1.3) * 10 + vibra, y = 520 + sube + Math.sin(t * 1.7) * 8, rot = -3 + Math.sin(t * 0.9) * 1.5;
  const pantalla = (() => {
    const hora = <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 30, color: '#fff', display: 'flex', justifyContent: 'space-between', padding: '26px 40px 0'}}>
      <span>{t >= T(13) ? '04:34' : '03:17'}</span><span style={{color: ROJO}}>{t >= T(13) ? '1' : '3'} % ▮</span></div>;
    if (i === 10) return <>{hora}
      <div style={{textAlign: 'center', marginTop: 150, fontFamily: SANS, fontWeight: 600, fontSize: 150, color: '#fff'}}>03:17</div>
      <div style={{textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 36, color: '#cfd6e6'}}>lunes, 8 de diciembre</div>
      {t >= kw(10, '3') - 0.1 && <div style={{margin: '120px auto 0', width: 470, padding: '26px 30px', borderRadius: 30, background: 'rgba(40,20,20,0.85)', border: `3px solid ${ROJO}`,
        transform: `scale(${interpolate(t, [kw(10, '3') - 0.1, kw(10, '3') + 0.15], [0.6, 1], {...cl, easing: BACK})})`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 44, color: ROJO}}>Batería baja</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 34, color: '#fff', marginTop: 8}}>Queda un 3 %</div>
      </div>}
    </>;
    if (i === 11) {
      const n = interpolate(t, [kw(11, '112') - 0.1, kw(11, '112') + 0.7], [0, 3], cl);
      const falla = t >= kw(11, 'cobertura') - 0.3;
      return <>{hora}
        <div style={{textAlign: 'center', marginTop: 170, fontFamily: SANS, fontWeight: 600, fontSize: 150, color: '#fff', letterSpacing: 8}}>{'112'.slice(0, Math.floor(n))}<span style={{opacity: Math.floor(t * 3) % 2}}>|</span></div>
        <div style={{textAlign: 'center', marginTop: 30, fontFamily: SANS, fontWeight: 800, fontSize: 50, color: falla ? ROJO : '#9fb0c8'}}>{falla ? 'SIN SERVICIO' : n >= 3 ? 'Llamando…' : 'Emergencias'}</div>
        <div style={{margin: '140px auto 0', width: 170, height: 170, borderRadius: 85, background: falla ? '#5a1d1d' : '#2fbf4f', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 80, color: '#fff'}}>{falla ? '✕' : '✆'}</div>
      </>;
    }
    // 13–15: el mensaje
    const llega = kw(13, 'mensaje');
    if (i === 13) return <>{hora}
      <div style={{textAlign: 'center', marginTop: 150, fontFamily: SANS, fontWeight: 600, fontSize: 150, color: '#fff'}}>04:34</div>
      {t >= llega - 0.2 && <div style={{margin: '90px 30px 0', padding: '26px 30px', borderRadius: 30, background: 'rgba(235,235,240,0.95)',
        transform: `translateY(${interpolate(t, [llega - 0.2, llega + 0.15], [-120, 0], {...cl, easing: BACK})}px)`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: '#555'}}>MENSAJES · ahora</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 44, color: '#111', marginTop: 6}}>{t >= kw(13, 'desconocido') - 0.1 ? 'Número desconocido' : '…'}</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 36, color: '#333', marginTop: 4}}>1 mensaje nuevo</div>
      </div>}
    </>;
    const chat = <div style={{padding: '30px 34px'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 36, color: '#fff', textAlign: 'center', paddingBottom: 24, borderBottom: '2px solid #333'}}>Número desconocido</div>
      <div style={{marginTop: 60, maxWidth: 520, padding: '26px 30px', borderRadius: '34px 34px 34px 8px', background: '#2c2c2e', fontFamily: SANS, fontWeight: 600, fontSize: 52, color: '#fff', lineHeight: 1.2}}>
        {i === 14 ? F[14].words.filter(p => t >= p.a - 0.05).map(p => p.w.replace(/[«»]/g, '')).join(' ') : 'No grites. Te estoy oyendo.'}
      </div>
    </div>;
    return <>{hora}{chat}
      {i >= 16 && <div style={{position: 'absolute', left: 30, right: 30, top: 470, padding: '22px 28px', borderRadius: 26, background: 'rgba(60,15,15,0.95)', border: `3px solid ${ROJO}`,
        transform: `scale(${interpolate(t, [T(16), T(16) + 0.2], [0.6, 1], {...cl, easing: BACK})})`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 42, color: ROJO}}>Batería al 1 %</div>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 32, color: '#fff', marginTop: 6}}>El teléfono se apagará pronto</div></div>}
      {i >= 15 && <div style={{position: 'absolute', left: 30, right: 30, bottom: 60, height: 90, borderRadius: 45, border: '3px solid #444', display: 'flex', alignItems: 'center', padding: '0 34px',
        fontFamily: SANS, fontWeight: 600, fontSize: 40, color: '#888'}}><span style={{color: '#4da3ff', opacity: Math.floor(t * 2.5) % 2 ? 0 : 1, marginRight: 8}}>|</span>Escribe un mensaje</div>}
    </>;
  })();
  return <div style={{position: 'absolute', left: W / 2 - 330 + x, top: y, width: 660, height: 1320, transform: `rotate(${rot}deg)`,
    borderRadius: 80, background: '#0b0b0d', padding: 18, boxShadow: '0 0 120px 30px rgba(140,170,255,0.18), 0 30px 60px rgba(0,0,0,0.8)'}}>
    <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: 64, overflow: 'hidden', background: i >= 14 ? '#000' : 'linear-gradient(160deg,#1c2541,#0b0f1d 60%,#2a1530)'}}>
      {pantalla}
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(120deg, rgba(255,255,255,0.08), rgba(255,255,255,0) 40%)'}} />
    </div>
  </div>;
};

// ---------- la tumba del siglo XIX: foto/película vieja ----------
const Vieja: React.FC<{f: number}> = ({f}) => <>
  <AbsoluteFill style={{background: 'rgba(120,80,30,0.25)', mixBlendMode: 'multiply'}} />
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    {Array.from({length: 5}).map((_, j) => {const x = hash(Math.floor(f / 2), j) * W; return <line key={j} x1={x} y1={0} x2={x + (hash(j, f) - 0.5) * 30} y2={H} stroke="rgba(250,240,220,0.35)" strokeWidth={1 + hash(f, j) * 2} />;})}
    {Array.from({length: 14}).map((_, j) => <circle key={'p' + j} cx={hash(f, j + 40) * W} cy={hash(j + 40, f) * H} r={1 + hash(j, f + 3) * 5} fill={hash(j, f) > 0.5 ? 'rgba(20,10,0,0.7)' : 'rgba(255,245,220,0.6)'} />)}
  </svg>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(10,5,0,0.75) 100%)', opacity: 0.85 + 0.15 * hash(f, 77)}} />
</>;

export const EnterradoBlender: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t), imp = Math.min(1.5, impulso(t));
  const tumba = i === 12, salto = t >= T(13) && t < T(13) + 0.5;
  const dx = (hash(f, 1) - 0.5) * 26 * imp, dy = (hash(f, 2) - 0.5) * 26 * imp;
  const expo = 1 + 0.35 * Math.min(1, imp) - (salto ? 0.6 * hash(f, 5) : 0);
  const filtro = tumba ? 'sepia(0.9) contrast(1.25) brightness(1.15) blur(0.6px)' : `saturate(0.8) contrast(1.12) brightness(${expo}) blur(0.4px)`;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.04)`, filter: filtro}}>
      <OffthreadVideo src={staticFile('enterrado/blender.mp4')} muted style={{width: W, height: H}} />
    </AbsoluteFill>
    {tumba ? <Vieja f={f} /> : <>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.82) 100%)'}} />
      <Ruido f={f} k={0.16 + 0.12 * Math.min(1, imp) + (salto ? 0.4 : 0)} />
      <Bloques f={f} k={Math.min(1, imp - 0.5) + (salto ? 1 : 0)} />
    </>}
    <Movil t={t} f={f} />
    {/* gancho: fotograma 0 lleno */}
    {t < 2.2 && <div style={{position: 'absolute', left: 0, right: 0, top: 640, textAlign: 'center', opacity: interpolate(t, [1.9, 2.2], [1, 0], cl)}}>
      {['TE HAN', 'ENTERRADO', 'VIVO'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 1 ? 150 : 130, lineHeight: 1.02, color: k === 2 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 8}px)`}}>{l}</div>)}
    </div>}
    <Cifra t={t} a={kw(1, '10')} b={T(2) - 0.1} txt="10 cm" sub="entre tu cara y la tapa" />
    <Cifra t={t} a={kw(5, 'horas') - 0.15} b={T(6) - 0.1} txt="5 h 30 min" sub="de aire… con calma" />
    <Cifra t={t} a={kw(8, 'metros') - 0.15} b={kw(8, 'toneladas') - 0.05} txt="2 m" sub="de tierra encima" />
    <Cifra t={t} a={kw(8, 'toneladas') - 0.05} b={T(9) - 0.1} txt="+2 t" sub="sobre la tapa" color="#fff" />
    <Cifra t={t} a={kw(12, 'siglo')} b={kw(12, 'campana') + 0.2} txt="1800s" sub="ataúdes con campana" y={1240} color="#f3e2b8" />
    {i === 13 && t < T(13) + 1.6 && <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 60, color: '#fff', textShadow: '0 0 14px #000, 3px 3px 0 #000',
      opacity: interpolate(t, [T(13), T(13) + 0.1, T(13) + 1.3, T(13) + 1.6], [0, 1, 1, 0], cl)}}>[ 1 HORA DESPUÉS ]</div>}
    {/* final: el dilema A/B, lo decide la gente en los comentarios */}
    {F.length > 18 && i >= 17 && <AbsoluteFill style={{background: 'rgba(0,0,0,0.55)'}} />}
    {F.length > 18 && i >= 17 && [['A', 'CONTESTAS', 'AL MENSAJE', '#4da3ff', kw(17, 'contestas')], ['B', 'ENCIENDES', 'LA LINTERNA', AMAR, kw(17, 'enciendes')]].map(([l, a1, a2, c, a0], k) => t >= a0 - 0.25 &&
      <div key={l} style={{position: 'absolute', left: 70, right: 70, top: 560 + k * 400, height: 340, borderRadius: 36, background: 'rgba(12,12,14,0.92)', border: `6px solid ${c}`, display: 'flex', alignItems: 'center', gap: 36, padding: '0 40px',
        transform: `scale(${interpolate(t, [a0 - 0.25, a0], [0.5, 1], {...cl, easing: BACK}) * (i === 18 ? 1 + 0.03 * Math.sin(t * 6 + k * 3) : 1)})`}}>
        <div style={{width: 210, height: 210, borderRadius: 105, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 160, color: '#111', lineHeight: 1}}>{l}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 76, color: '#fff', lineHeight: 1.05}}>{a1}<br /><span style={{color: c}}>{a2}</span></div>
      </div>)}
    {F.length > 18 && i === 18 && t >= kw(18, 'comentarios') - 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1400, textAlign: 'center',
      transform: `scale(${interpolate(t, [kw(18, 'comentarios') - 0.3, kw(18, 'comentarios')], [0.5, 1], {...cl, easing: BACK})})`}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 62, color: '#111', whiteSpace: 'nowrap'}}>VOTA EN COMENTARIOS ▼</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 46, color: '#fff', marginTop: 20, textShadow: '0 0 12px #000'}}>LO MÁS VOTADO DECIDE LA PARTE 2</div>
    </div>}
    {!tumba && <OSD t={t} f={f} />}
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('enterrado/mezcla.wav')} />}
  </AbsoluteFill>;
};

// portada: la tapa a 10 cm, arañazos, el móvil con el mensaje y el titular
export const EnterradoPortada: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'saturate(0.85) contrast(1.15) brightness(1.1)'}}>
    <OffthreadVideo src={staticFile('enterrado/blender.mp4')} muted startFrom={Math.round((kw(4, 'nadie') + 1.4) * FPS)} style={{width: W, height: H}} />
  </AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.85) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 230, textAlign: 'center'}}>
    {['ESTÁS', 'ENTERRADO', 'VIVO'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 1 ? 142 : 150, lineHeight: 1.0, color: k === 2 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1500, textAlign: 'center'}}>
    <div style={{display: 'inline-block', background: '#2c2c2e', borderRadius: '40px 40px 40px 10px', padding: '28px 40px', fontFamily: SANS, fontWeight: 600, fontSize: 60, color: '#fff'}}>«Te estoy oyendo.»</div>
  </div>
  <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 1</div>
  <OSD t={kw(10, '3') + 1} f={0} />
</AbsoluteFill>;
