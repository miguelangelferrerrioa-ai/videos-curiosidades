// @ts-nocheck
// Vídeo 26 — Enterrado vivo · Parte 2 (copia adaptada de EnterradoBlender.tsx). Antes: vídeo 25 — Parte 1 (serie de ficción en 2.ª persona). Estilo «grabación encontrada» (Lemo-Opuscar,
// Liminal Found Footage) adaptado a la cámara de un móvil: el fondo es Blender (motor/blender_enterrado.py →
// public/enterrado/blender.mp4); aquí van el ruido de cámara de poca luz, REC y batería, subtítulos de subtitulado
// (mono, caja negra, clave en amarillo), las cifras, la pantalla del móvil y la tumba del siglo XIX como foto vieja.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import D from './enterrado2.json';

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


// ---------- golpes (los mismos que en Blender) ----------
const GOL = (() => {const c = kw(9, 'golpes'); return [[kw(8, 'una'), 0.8], [kw(8, 'dos'), 0.8], [c - 0.55, 1.1], [c + 0.05, 1.3], [kw(6, 'izquierda') + 0.1, 0.25]];})();
const impulso = (t: number) => GOL.reduce((a, [g, f]) => {const k = t - g; return a + (k >= 0 && k < 0.45 ? f * (1 - k / 0.45) ** 2 : 0);}, 0);
const APAGA = kw(12, '0');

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


// ---------- OSD: REC (sigue la grabación de la Parte 1) y batería al 1 % ----------
const hhmmss = (s: number) => {s = Math.floor(s); const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = s % 60; return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(x).padStart(2, '0')}`;};
const OSD: React.FC<{t: number}> = ({t}) => {
  if (t >= APAGA) return null;
  const st = {fontFamily: MONO, fontWeight: 700, fontSize: 40, color: '#fff', textShadow: '0 0 6px #000, 2px 2px 0 #000'};
  return <>
    <div style={{...st, position: 'absolute', left: 60, bottom: 70, display: 'flex', alignItems: 'center', gap: 16}}>
      <div style={{width: 26, height: 26, borderRadius: 13, background: ROJO, opacity: Math.floor(t * 1.6) % 2 ? 0.25 : 1, boxShadow: `0 0 14px ${ROJO}`}} />
      REC {hhmmss(3600 + 17 * 60 + 120 + t)}
    </div>
    <div style={{...st, position: 'absolute', right: 60, bottom: 70, display: 'flex', alignItems: 'center', gap: 12, color: ROJO}}>
      1%
      <div style={{width: 64, height: 30, border: `4px solid ${ROJO}`, borderRadius: 6, position: 'relative'}}>
        <div style={{position: 'absolute', left: 3, top: 3, bottom: 3, width: 3, background: ROJO, opacity: Math.floor(t * 2) % 2 ? 0.3 : 1}} />
        <div style={{position: 'absolute', right: -12, top: 6, width: 6, height: 10, background: ROJO}} />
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


// ---------- el chat en el móvil ----------
type Msg = {de: 'yo' | 'el'; txt: string; a: number; frase?: number};
const MSGS: Msg[] = [
  {de: 'el', txt: 'No grites. Te estoy oyendo.', a: -1},
  {de: 'yo', txt: '¿Hola? ¿Quién está ahí?', a: 0.25},
  {de: 'el', txt: 'Estoy enterrado a tu lado.', a: kw(1, 'estoy') - 0.15},
  {de: 'yo', txt: '¿Quién eres? Sácame de aquí.', a: kw(3, 'quien') - 0.1, frase: 3},
  {de: 'el', txt: 'No puedo. Yo también estoy enterrado.', a: kw(5, 'no') - 0.1},
  {de: 'el', txt: 'A tu izquierda. Llevo aquí 2 días.', a: T(6) - 0.1},
  {de: 'el', txt: 'Golpea 2 veces.', a: T(8) - 0.1},
  {de: 'el', txt: 'Hay un tubo de aire. Lo puso él. Esta noche vuelve a por ti.', a: kw(11, 'hay') - 0.1, frase: 11},
];
const visibleMovil = (t: number) => {const i = fase(t); return i <= 5 || (i === 6 && t < kw(6, 'izquierda') + 0.1) || (i === 8 && t < kw(8, 'golpeas') + 0.2) || i === 11 || (i === 12 && t < APAGA + 0.35);};
const Movil: React.FC<{t: number; f: number}> = ({t, f}) => {
  if (!visibleMovil(t)) return null;
  const i = fase(t);
  // entra desde abajo cada vez que vuelve, y se va hacia abajo cuando miras a la izquierda
  const entradas = [0, T(8) - 0.15, T(11) - 0.15], ent = entradas.filter(e => t >= e).pop() ?? 0;
  const sube = ent > 0 ? interpolate(t, [ent, ent + 0.4], [1000, 0], {...cl, easing: Easing.out(Easing.cubic)}) : 0;
  const baja = i === 6 ? interpolate(t, [kw(6, 'izquierda') - 0.35, kw(6, 'izquierda') + 0.1], [0, 1100], cl) : i === 8 ? interpolate(t, [kw(8, 'golpeas') - 0.3, kw(8, 'golpeas') + 0.2], [0, 1100], cl) : 0;
  const vibra = MSGS.some(m => m.de === 'el' && m.a > 0 && t >= m.a && t < m.a + 0.5) ? Math.sin(t * 90) * 12 : 0;
  const peq = i >= 11 ? interpolate(t, [kw(11, 'tubo') - 0.2, kw(11, 'tubo') + 0.4], [1, 0.58], {...cl, easing: Easing.inOut(Easing.cubic)}) : 1;  // se aparta para ver el tubo
  const gancho = interpolate(t, [2.2, 2.7], [200, 0], {...cl, easing: Easing.inOut(Easing.cubic)});
  const x = Math.sin(t * 1.3) * 10 + vibra + (1 - peq) * 520, y = 470 + gancho + sube + baja + Math.sin(t * 1.7) * 8 - (1 - peq) * 60, rot = -3 + Math.sin(t * 0.9) * 1.5 + (1 - peq) * 8;
  const muere = t >= APAGA - 0.3;
  const apagado = t >= APAGA;
  const lista = MSGS.filter(m => t >= m.a).slice(-4);
  return <div style={{position: 'absolute', left: W / 2 - 330 + x, top: y, width: 660, height: 1320, transform: `rotate(${rot}deg) scale(${peq})`, transformOrigin: '50% 30%',
    borderRadius: 80, background: '#0b0b0d', padding: 18, boxShadow: apagado ? 'none' : '0 0 160px 50px rgba(200,220,255,0.35), 0 30px 60px rgba(0,0,0,0.8)'}}>
    <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: 64, overflow: 'hidden', background: apagado ? '#000' : '#f2f2f7'}}>
      {!apagado && <>
        <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 30, color: '#111', display: 'flex', justifyContent: 'space-between', padding: '26px 40px 0'}}>
          <span>04:37</span><span style={{color: ROJO}}>{muere ? '0' : '1'} % ▮</span></div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 36, color: '#111', textAlign: 'center', padding: '18px 0 22px', borderBottom: '2px solid #d1d1d6'}}>Número desconocido</div>
        <div style={{padding: '10px 30px', display: 'flex', flexDirection: 'column', gap: 26}}>
          {lista.map((m, k) => {
            const txt = m.frase !== undefined ? (() => {const ws = F[m.frase].words.filter(p => /^[«¿]|»|\?/.test(p.w) || true); const ini = F[m.frase].words.findIndex(p => p.w.includes('«')); return F[m.frase].words.slice(Math.max(0, ini)).filter(p => t >= p.a - 0.05).map(p => p.w.replace(/[«»]/g, '')).join(' ');})() : m.txt;
            const p = interpolate(t, [m.a, m.a + 0.18], [0.6, 1], {...cl, easing: BACK});
            const yo = m.de === 'yo';
            return <div key={k} style={{alignSelf: yo ? 'flex-end' : 'flex-start', maxWidth: 500, padding: '24px 28px', transform: `scale(${m.a > 0 ? p : 1})`, transformOrigin: yo ? '100% 100%' : '0 100%',
              borderRadius: yo ? '34px 34px 8px 34px' : '34px 34px 34px 8px', background: yo ? '#0a84ff' : '#e5e5ea', fontFamily: SANS, fontWeight: 600, fontSize: 46, color: yo ? '#fff' : '#111', lineHeight: 1.18}}>{txt || '…'}</div>;
          })}
        </div>
        {/* sin cobertura para llamar, pero el SMS sale */}
        {i === 4 && <div style={{position: 'absolute', left: 30, right: 30, bottom: 60, padding: '24px 28px', borderRadius: 26, background: 'rgba(255,255,255,0.97)', border: '3px solid #d1d1d6', fontFamily: SANS, fontWeight: 800, fontSize: 38, color: '#111'}}>
          <div style={{color: t >= kw(4, 'cobertura') ? ROJO : '#888'}}>✆ Llamar: SIN SERVICIO</div>
          <div style={{marginTop: 12, color: t >= kw(4, 'sale') ? '#34c759' : '#888'}}>{t >= kw(4, 'sale') ? '✓ Mensaje enviado' : '… enviando'}</div>
        </div>}
        {muere && <AbsoluteFill style={{background: 'rgba(0,0,0,0.75)', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 70, color: ROJO, opacity: Math.floor(t * 8) % 2 ? 0.4 : 1}}>0 %</div></AbsoluteFill>}
      </>}
      {!apagado && <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(120deg, rgba(255,255,255,0.08), rgba(255,255,255,0) 40%)'}} />}
      {apagado && <AbsoluteFill style={{background: '#000', opacity: 1}}><div style={{position: 'absolute', left: '50%', top: '50%', width: interpolate(t, [APAGA, APAGA + 0.2], [600, 0], cl), height: 4, background: '#fff', transform: 'translate(-50%,-50%)', opacity: interpolate(t, [APAGA, APAGA + 0.25], [1, 0], cl)}} /></AbsoluteFill>}
    </div>
  </div>;
};

// golpes escritos: TOC en la pared izquierda (los tuyos) y los que contestan
const Toc: React.FC<{t: number; a: number; tuyo: boolean; k: number}> = ({t, a, tuyo, k}) => {
  if (t < a || t > a + 1.1) return null;
  const p = interpolate(t, [a, a + 0.15], [1.8, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.05, a + 0.8, a + 1.1], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: tuyo ? 90 + k * 30 : 140 + k * 260, top: tuyo ? 820 + k * 260 : 1020 - k * 40, opacity: o, transform: `scale(${p}) rotate(${tuyo ? -8 : 6}deg)`,
    fontFamily: SANS, fontWeight: 800, fontSize: tuyo ? 140 : 190, color: tuyo ? '#fff' : ROJO, textShadow: '0 0 30px #000, 0 8px 0 rgba(0,0,0,0.6)'}}>TOC</div>;
};

export const EnterradoBlender2: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const f = useCurrentFrame(), t = f / FPS, i = fase(t), imp = Math.min(1.5, impulso(t));
  const co2 = i === 10 ? interpolate(t, [T(10), T(10) + 1.2, T(11) - 0.4, T(11)], [0, 1, 1, 0], cl) : 0;
  const lat = co2 * (0.5 + 0.5 * Math.sin(t * 2 * Math.PI * 1.6));
  const dx = (hash(f, 1) - 0.5) * 26 * imp + co2 * Math.sin(t * 2.3) * 14, dy = (hash(f, 2) - 0.5) * 26 * imp;
  const filtro = `saturate(0.85) contrast(1.12) brightness(${1 + 0.3 * Math.min(1, imp)}) blur(${0.4 + 5 * lat}px)`;
  const negro = t >= APAGA + 0.1;
  const c = kw(9, 'golpes');
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(${1.04 + 0.04 * lat})`, filter: filtro}}>
      <OffthreadVideo src={staticFile('enterrado2/blender.mp4')} muted style={{width: W, height: H}} />
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.8) 100%)'}} />
    {co2 > 0 && <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) ${40 - 15 * lat}%, rgba(90,0,0,${0.55 * co2}) 100%)`}} />}
    <Ruido f={f} k={negro ? 0.05 : 0.15 + 0.12 * Math.min(1, imp)} />
    <Bloques f={f} k={Math.min(1, imp - 0.5) + (t >= APAGA - 0.1 && t < APAGA + 0.25 ? 1 : 0)} />
    <Movil t={t} f={f} />
    <Toc t={t} a={kw(8, 'una')} tuyo k={0} /><Toc t={t} a={kw(8, 'dos')} tuyo k={1} />
    <Toc t={t} a={c - 0.55} tuyo={false} k={0} /><Toc t={t} a={c + 0.05} tuyo={false} k={1} />
    {/* gancho: fotograma 0 lleno y con luz (el móvil ya encendido con el chat) */}
    {t < 2.6 && <div style={{position: 'absolute', left: 0, right: 0, top: 140, textAlign: 'center', opacity: interpolate(t, [2.3, 2.6], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111', marginBottom: 18}}>PARTE 2 · GANÓ LA A</div>
      {['«ESTOY ENTERRADO', 'A TU LADO»'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 112, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    <Cifra t={t} a={kw(4, 'menos')} b={T(5) - 0.1} txt="< 1 s" sub="de señal basta para un SMS" y={260} />
    <Cifra t={t} a={kw(6, '2')} b={T(7) + 1.0} txt="2 DÍAS" sub="enterrado a tu izquierda" y={1200} />
    <Cifra t={t} a={kw(7, '6') - 0.1} b={kw(7, 'fuera') + 0.4} txt="6 h" sub={t >= kw(7, 'fuera') - 0.2 ? '…salvo que entre aire' : 'de aire como mucho'} y={1200} color="#fff" />
    <Cifra t={t} a={kw(10, '5') - 0.1} b={kw(10, '10') - 0.1} txt="5 % CO₂" sub="dolor de cabeza" y={1200} />
    <Cifra t={t} a={kw(10, '10') - 0.1} b={T(11) - 0.1} txt="10 % CO₂" sub="te desmayas" y={1200} color={ROJO} />
    {/* final: dilema A/B de la Parte 3 */}
    {i >= 13 && [['A', 'CAVAS', 'HACIA ÉL', '#4da3ff', kw(13, 'cavas')], ['B', 'BUSCAS', 'EL TUBO DE AIRE', AMAR, kw(13, 'buscas')]].map(([l, a1, a2, cc, a0], k) => t >= a0 - 0.25 &&
      <div key={l} style={{position: 'absolute', left: 70, right: 70, top: 560 + k * 400, height: 340, borderRadius: 36, background: 'rgba(12,12,14,0.92)', border: `6px solid ${cc}`, display: 'flex', alignItems: 'center', gap: 36, padding: '0 40px',
        transform: `scale(${interpolate(t, [a0 - 0.25, a0], [0.5, 1], {...cl, easing: BACK}) * (i === 14 ? 1 + 0.03 * Math.sin(t * 6 + k * 3) : 1)})`}}>
        <div style={{width: 210, height: 210, borderRadius: 105, flexShrink: 0, background: cc, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 160, color: '#111', lineHeight: 1}}>{l}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 70, color: '#fff', lineHeight: 1.05}}>{a1}<br /><span style={{color: cc}}>{a2}</span></div>
      </div>)}
    {i === 14 && t >= kw(14, 'votado') - 0.3 && <div style={{position: 'absolute', left: 0, right: 0, top: 1400, textAlign: 'center',
      transform: `scale(${interpolate(t, [kw(14, 'votado') - 0.3, kw(14, 'votado')], [0.5, 1], {...cl, easing: BACK})})`}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '20px 40px 14px', fontFamily: SANS, fontWeight: 800, fontSize: 62, color: '#111', whiteSpace: 'nowrap'}}>VOTA EN COMENTARIOS ▼</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 46, color: '#fff', marginTop: 20, textShadow: '0 0 12px #000'}}>LO MÁS VOTADO DECIDE LA PARTE 3</div>
    </div>}
    <OSD t={t} />
    <Subtitulo t={t} />
    {audio && <Audio src={staticFile('enterrado2/mezcla.wav')} />}
  </AbsoluteFill>;
};

// portada: el chat con «Estoy enterrado a tu lado» iluminando el ataúd
export const EnterradoPortada2: React.FC = () => {
  const t = kw(1, 'lado') + 0.6;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'saturate(0.85) contrast(1.15) brightness(1.1)'}}>
      <OffthreadVideo src={staticFile('enterrado2/blender.mp4')} muted startFrom={Math.round(t * FPS)} style={{width: W, height: H}} />
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 30%, rgba(0,0,0,0.85) 100%)'}} />
    <div style={{transform: 'translateY(260px)'}}><Movil t={t} f={0} /></div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center'}}>
      {['ESTOY', 'ENTERRADO', 'A TU LADO'].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: k === 1 ? 142 : 140, lineHeight: 1.0, color: k === 2 ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
    </div>
    <div style={{position: 'absolute', left: 60, top: 80, fontFamily: MONO, fontWeight: 800, fontSize: 52, color: AMAR, textShadow: '0 0 10px #000'}}>PARTE 2</div>
  </AbsoluteFill>;
};
