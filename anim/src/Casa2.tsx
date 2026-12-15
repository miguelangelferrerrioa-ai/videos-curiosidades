// @ts-nocheck
// Vídeo 40 — Alguien vive en tu casa · Parte 2 (ganó la B: finges dormir y llamas a la policía en silencio).
// Planos de Blender (motor/blender_casa2.py → public/casa2/*.jpg|mp4, 24 fps) + la interfaz del móvil puesta sobre la pantalla
// renderizada (public/casa2/pantalla.json), subtítulos en mono con caja negra, cifras del dato real (999 / 55 / 50 al día) y el dilema.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './casa2.json';
import PANT from '../public/casa2/pantalla.json';

export const FPS2 = 24;
const FPS = FPS2, W = 1080, H = 1920;
const F = D.frases;
const AMAR = '#FFD23F', ROJO = '#ff3b30', VERDE = '#34c759';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;
const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
const fase = (t: number) => {let k = 0; for (let i = 0; i < F.length; i++) if (t >= T(i) - 0.05) k = i; return k;};
const MONO = 'JetBrains Mono', SANS = 'Montserrat';

// ---------- subtítulos (como en la Parte 1) ----------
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
  if (t < 2.9) return null;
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

const Ruido: React.FC<{f: number; k: number}> = ({f, k}) => <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, mixBlendMode: 'screen', opacity: k}}>
  <filter id="rn2"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rn2)" />
</svg>;
const Cifra: React.FC<{t: number; a: number; b: number; txt: string; sub?: string; y?: number; color?: string}> = ({t, a, b, txt, sub, y = 1150, color = AMAR}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.2, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 230, lineHeight: 1, color, textShadow: '0 0 30px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -4}}>{txt}</div>
    {sub && <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 18, textShadow: '0 0 16px #000, 3px 3px 0 #000', textTransform: 'uppercase'}}>{sub}</div>}
  </div>;
};
const Grande: React.FC<{t: number; a: number; b: number; txt: React.ReactNode; y?: number; color?: string; size?: number}> = ({t, a, b, txt, y = 1250, color = '#fff', size = 110}) => {
  if (t < a || t > b) return null;
  return <div style={{position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.05, color,
    textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)', opacity: interpolate(t, [a, a + 0.1, b - 0.25, b], [0, 1, 1, 0], cl),
    transform: `scale(${interpolate(t, [a, a + 0.22], [1.6, 1], {...cl, easing: BACK})})`}}>{txt}</div>;
};
// plano fijo con movimiento de cámara 2D (zoom lento) / plano animado
const Fija: React.FC<{src: string; a: number; b: number; t: number; z0?: number; z1?: number; ox?: number; oy?: number; filtro?: string}> = ({src, a, b, t, z0 = 1.03, z1 = 1.12, ox = 50, oy = 50, filtro = 'contrast(1.08)'}) => {
  if (t < a || t > b + 0.05) return null;
  const z = interpolate(t, [a, b], [z0, z1], {...cl, easing: Easing.inOut(Easing.sin)});
  return <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: `${ox}% ${oy}%`, filter: filtro}}><Img src={staticFile('casa2/' + src)} style={{width: W, height: H}} /></AbsoluteFill>;
};
const Clip: React.FC<{src: string; a: number; b: number; dur: number; filtro?: string}> = ({src, a, b, dur, filtro = 'contrast(1.08)'}) => {
  const rate = Math.min(1.4, Math.max(0.6, dur / (b - a)));
  return <Sequence from={Math.round(a * FPS)} durationInFrames={Math.round((b - a) * FPS) + 1}>
    <AbsoluteFill style={{filter: filtro}}><OffthreadVideo src={staticFile('casa2/' + src + '.mp4')} muted playbackRate={rate} style={{width: W, height: H}} /></AbsoluteFill>
  </Sequence>;
};

// ---------- interfaz del móvil (se pinta en un marco de 300×660 y se encaja en la pantalla renderizada) ----------
const PX = PANT.map(p => p[0]), PY = PANT.map(p => p[1]);
const BX0 = Math.min(...PX), BY0 = Math.min(...PY), BW = Math.max(...PX) - BX0, BH = Math.max(...PY) - BY0;
const TECLAS = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#'];
const UI: React.FC<{t: number; modo: string; t0: number; marcado?: string; pulsa?: number}> = ({t, modo, t0, marcado = '', pulsa = -1}) => {
  const s = Math.max(0, t - t0);
  const base = {width: 300, height: 660, background: modo === 'bloqueo' ? 'linear-gradient(170deg,#25324f,#0b0f1a)' : '#0c0d10', color: '#fff', fontFamily: SANS, position: 'relative', overflow: 'hidden'};
  return <div style={base}>
    <div style={{position: 'absolute', top: 12, left: 18, right: 18, display: 'flex', justifyContent: 'space-between', fontSize: 15, fontWeight: 600, opacity: 0.85}}><span>03:12</span><span>▮▮▮ 12%</span></div>
    {modo === 'bloqueo' && <>
      <div style={{textAlign: 'center', marginTop: 90, fontSize: 92, fontWeight: 600}}>03:12</div>
      <div style={{textAlign: 'center', fontSize: 20, color: '#c7d0e6'}}>miércoles</div>
    </>}
    {(modo === 'llamando' || modo === 'llamada' || modo === 'teclado') && <>
      <div style={{textAlign: 'center', marginTop: 70, fontSize: 34, fontWeight: 800}}>Emergencias</div>
      <div style={{textAlign: 'center', marginTop: 8, fontSize: 22, color: modo === 'llamando' ? '#c7d0e6' : VERDE}}>
        {modo === 'llamando' ? 'llamando' + '.'.repeat(1 + Math.floor(s * 2.5) % 3) : `00:${String(Math.floor(s + (modo === 'teclado' ? 14 : 1))).padStart(2, '0')}`}</div>
      {modo === 'llamada' && <div style={{textAlign: 'center', marginTop: 70}}>
        <div style={{display: 'inline-flex', width: 120, height: 120, borderRadius: 60, background: '#1f2126', alignItems: 'center', justifyContent: 'center', fontSize: 58}}>🎙️</div>
        <div style={{fontSize: 19, marginTop: 14, color: '#c7d0e6'}}>no puedes hablar</div></div>}
      {modo === 'teclado' && <>
        <div style={{textAlign: 'center', marginTop: 16, fontSize: 46, fontWeight: 800, letterSpacing: 8, minHeight: 54, color: AMAR}}>{marcado}</div>
        <div style={{display: 'grid', gridTemplateColumns: 'repeat(3, 68px)', gap: 9, justifyContent: 'center', marginTop: 4}}>
          {TECLAS.map((k, j) => {const on = k === '5' && pulsa >= 0 && t >= pulsa && t < pulsa + 0.35;
            return <div key={k} style={{width: 68, height: 68, borderRadius: 34, background: on ? '#ffffff' : '#2a2c31', color: on ? '#111' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 34, fontWeight: 600,
              transform: `scale(${on ? 1.12 : 1})`, boxShadow: on ? '0 0 30px #fff' : 'none'}}>{k}</div>;})}
        </div>
      </>}
      <div style={{position: 'absolute', bottom: 12, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
        <div style={{width: 64, height: 64, borderRadius: 32, background: ROJO, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 40}}>✆</div></div>
    </>}
  </div>;
};
const PantallaMovil: React.FC<{children: React.ReactNode}> = ({children}) => <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
  clipPath: `polygon(${PANT.map(p => `${p[0]}px ${p[1]}px`).join(',')})`}}>
  <div style={{position: 'absolute', left: BX0, top: BY0, width: 300, height: 660, transform: `scale(${BW / 300}, ${BH / 660})`, transformOrigin: '0 0', filter: 'brightness(1.05) blur(0.4px)'}}>{children}</div>
</div>;

// el móvil a pantalla completa con el mensaje del número desconocido
const Mensaje: React.FC<{t: number; a: number; b: number; aviso: number}> = ({t, a, b, aviso}) => {
  if (t < a || t > b) return null;
  const y = interpolate(t, [a, a + 0.45], [600, 0], {...cl, easing: Easing.out(Easing.cubic)}), o = interpolate(t, [b - 0.25, b], [1, 0], cl);
  const vib = t < aviso + 0.6 ? Math.sin(t * 90) * 7 * interpolate(t, [a, aviso + 0.6], [1, 0], cl) : 0;
  const n = interpolate(t, [aviso - 0.1, aviso + 0.2], [-260, 0], {...cl, easing: BACK});
  return <div style={{position: 'absolute', left: 170, top: 520, width: 740, height: 1250, borderRadius: 80, background: 'linear-gradient(160deg,#1f2a44,#0d111c)', border: '16px solid #111', boxShadow: '0 30px 120px rgba(0,0,0,0.8)',
    transform: `translate(${vib}px, ${y}px) rotate(-3deg)`, opacity: o, overflow: 'hidden'}}>
    <div style={{textAlign: 'center', marginTop: 130, fontFamily: SANS, fontWeight: 600, fontSize: 170, color: '#fff'}}>03:13</div>
    <div style={{textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 40, color: '#cfd6e6'}}>miércoles</div>
    {t >= aviso - 0.1 && <div style={{position: 'absolute', left: 30, right: 30, top: 460, transform: `translateY(${n}px)`, background: 'rgba(240,240,245,0.96)', borderRadius: 40, padding: '28px 30px', display: 'flex', gap: 24, alignItems: 'center'}}>
      <div style={{width: 90, height: 90, borderRadius: 22, background: VERDE, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 50, flexShrink: 0, color: '#fff'}}>✉</div>
      <div><div style={{fontFamily: SANS, fontWeight: 800, fontSize: 36, color: '#111'}}>+34 6•• ••• ••• · ahora</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 52, color: '#111', lineHeight: 1.1, marginTop: 6}}>Sé que no duermes.</div></div>
    </div>}
  </div>;
};

export const Casa2: React.FC<{audio?: string}> = ({audio = 'casa2/mezcla.wav'}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t);
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const P1 = F[5].words[1]?.a ?? S(5) + 0.8, P2 = F[5].words[2]?.a ?? S(5) + 1.4;   // «Pulsas. 5. 5.»
  // zoom hacia el móvil mientras se usa (bajo el edredón)
  const ox = (BX0 + BW / 2) / W * 100, oy = (BY0 + BH / 2) / H * 100;
  const zMovil = t < S(3) ? interpolate(t, [0, S(1), S(1) + 0.5, S(3)], [1.0, 1.14, 1.55, 1.7], cl) : interpolate(t, [S(5), S(5) + 0.4, S(6)], [1.5, 1.75, 1.85], cl);
  const enSabana = t < S(3) || (t >= S(5) && t < S(6));
  const modo = t < S(1) ? 'bloqueo' : t < kw(2, 'contestan') ? 'llamando' : t < S(3) ? 'llamada' : 'teclado';
  const marcado = t >= S(5) ? (t >= P2 ? '55' : t >= P1 ? '5' : '') : '';
  const golpe = Math.max(0, 1 - Math.abs(t - S(8)) / 0.3) + Math.max(0, 1 - Math.abs(t - kw(9, 'vibra')) / 0.3);
  const noche = 'contrast(1.12) brightness(1.9) saturate(0.85)', nocheF = 'contrast(1.05) brightness(2.7) saturate(0.85)';
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${(hash(f, 1) - 0.5) * 16 * golpe}px, ${(hash(f, 2) - 0.5) * 10 * golpe}px)`}}>
      {enSabana && <AbsoluteFill style={{transform: `translate(${Math.sin(t * 1.3) * 7 + Math.sin(t * 3.1) * 3}px, ${Math.sin(t * 0.9 + 1) * 6}px) rotate(${Math.sin(t * 0.7) * 0.6}deg) scale(${zMovil * (1 + 0.012 * Math.sin(t * 1.6))})`, transformOrigin: `${ox}% ${oy}%`}}>
        <Img src={staticFile('casa2/sabana.jpg')} style={{width: W, height: H, filter: 'contrast(1.05) brightness(1.15)'}} />
        <PantallaMovil><UI t={t} modo={modo} t0={t < S(3) ? (modo === 'llamando' ? S(1) : kw(2, 'contestan')) : S(5)} marcado={marcado} pulsa={t >= P2 ? P2 : P1} /></PantallaMovil>
      </AbsoluteFill>}
      {/* el dato: el armario entreabierto, oscuro y desenfocado detrás de las cifras */}
      {t >= S(3) && t < S(5) && <AbsoluteFill style={{filter: 'blur(10px) brightness(0.55)'}}><Fija src="armario.jpg" a={S(3)} b={S(5)} t={t} z0={1.15} z1={1.3} filtro={nocheF} /></AbsoluteFill>}
      <Fija src="luz.jpg" a={S(6)} b={S(7)} t={t} z0={1.0} z1={1.22} ox={62} oy={50} filtro={nocheF} />
      <Fija src="armario.jpg" a={S(7)} b={S(8)} t={t} z0={1.02} z1={1.2} ox={45} oy={45} filtro={nocheF} />
      <Clip src="pasos" a={S(8)} b={S(9)} dur={3.4} filtro={noche} />
      {t >= S(9) && <Fija src="sombra.jpg" a={S(9)} b={D.total + 0.1} t={t} z0={1.0} z1={1.15} ox={55} oy={45} filtro={t < S(10) ? nocheF + ' blur(6px) brightness(0.6)' : nocheF + ' brightness(1.1)'} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.6) 100%)'}} />
      <Ruido f={f} k={0.16} />
    </AbsoluteFill>
    {/* gancho: legible en el segundo 0, con la luz del móvil */}
    {t < 2.9 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.6, 2.9], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 2 · GANÓ LA B</div>
      {['ALGUIEN RESPIRA', 'EN TU ARMARIO'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 96, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Cifra t={t} a={kw(3, '999')} b={kw(3, '55') - 0.1} txt="999" sub="emergencias · Reino Unido" />
    <Cifra t={t} a={kw(3, '55')} b={S(4) - 0.05} txt="55" sub="si no puedes hablar" color={VERDE} />
    <Cifra t={t} a={kw(4, '50')} b={S(5) - 0.05} txt="~50" sub="llamadas al día" />
    <Grande t={t} a={kw(7, 'para')} b={S(8)} txt={<>SE<br /><span style={{color: ROJO}}>PARA</span></>} size={130} y={1300} />
    <Mensaje t={t} a={S(9)} b={S(10) + 0.1} aviso={kw(9, 'numero')} />
    {i >= 10 && <AbsoluteFill style={{background: 'rgba(0,0,0,0.15)'}} />}
    {i >= 10 && [['A', 'ABRES', 'LOS OJOS', '#4da3ff', kw(10, 'abres')], ['B', 'SALES CORRIENDO', 'HACIA LA PUERTA', AMAR, kw(10, 'sales')]].map(([l, a1, a2, cc, a0], k) => t >= (a0 as number) - 0.25 &&
      <div key={l as string} style={{position: 'absolute', left: 60, right: 60, top: 330 + k * 300, height: 270, borderRadius: 36, background: 'rgba(12,12,14,0.92)', border: `6px solid ${cc}`, display: 'flex', alignItems: 'center', gap: 30, padding: '0 36px',
        transform: `scale(${interpolate(t, [(a0 as number) - 0.25, a0 as number], [0.5, 1], {...cl, easing: BACK}) * (i === 11 ? 1 + 0.03 * Math.sin(t * 6 + k * 3) : 1)})`}}>
        <div style={{width: 160, height: 160, borderRadius: 80, flexShrink: 0, background: cc as string, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 120, color: '#111', lineHeight: 1}}>{l}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 58, color: '#fff', lineHeight: 1.08}}>{a1}<br /><span style={{color: cc as string}}>{a2}</span></div>
      </div>)}
    {i === 11 && t >= kw(11, 'votado') - 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1380, textAlign: 'center',
      transform: `scale(${interpolate(t, [kw(11, 'votado') - 0.3, kw(11, 'votado')], [0.5, 1], {...cl, easing: BACK})})`}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 62, color: '#111', whiteSpace: 'nowrap'}}>VOTA EN COMENTARIOS ▼</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', marginTop: 20, textShadow: '0 0 12px #000'}}>LO MÁS VOTADO DECIDE LA PARTE 3</div>
    </div>}
    {i < 10 && !(t >= S(9) && t < S(10)) && <Subtitulo t={t} />}
    {audio && <Audio src={staticFile(audio)} />}
  </AbsoluteFill>;
};

export const CasaPortada2: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.1) brightness(3.0) saturate(0.85)'}}><Img src={staticFile('casa2/sombra.jpg')} style={{width: W, height: H, transform: 'scale(1.1)', transformOrigin: '55% 45%'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 170, textAlign: 'center'}}>
    {['SÉ QUE NO', 'DUERMES'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1.02, color: k === 1 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1450, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 80, color: ROJO, textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>Y ESTÁ JUNTO A TU CAMA</div>
  <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 2</div>
</AbsoluteFill>;
