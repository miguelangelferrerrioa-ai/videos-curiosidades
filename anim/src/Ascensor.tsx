// @ts-nocheck
// Serie «Atrapado en el ascensor» (vídeos 42–44): un componente para las 5 partes; config abajo. (Basado en el vídeo 41 — Alguien vive en tu casa · Parte 3, FINAL A (ganó «abres los ojos»). Cierra la serie.
// Planos fijos de Blender (motor/blender_casa3.py → public/casa3a/*.jpg) con movimiento de cámara 2D, subtítulos en mono,
// el dato real (Denver 1941, «el Hombre Araña de Denver»), sirenas rojo/azul y pregunta abierta al final (sin votos).
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/jetbrains-mono/700.css';
import '@fontsource/jetbrains-mono/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import J1 from './ascensor1.json';import J2a from './ascensor2a.json';import J2b from './ascensor2b.json';import J3a from './ascensor3a.json';import J3b from './ascensor3b.json';

export const FPSA = 24;
const FPS = FPSA, W = 1080, H = 1920;
const AMAR = '#FFD23F', ROJO = '#ff3b30', AZUL = '#2f6bff';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (F: any, i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;

const MONO = 'JetBrains Mono', SANS = 'Montserrat';

const trozos = (D: any) => D.frases.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 3), Math.ceil(largo / 16)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|lo|tu|te|no|hay|si)$/i;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 4) r[k + 1].unshift(r[k].pop());
  return r;
});
const Subtitulo: React.FC<{t: number; D: any}> = ({t, D}) => {
  const F = D.frases, TROZOS = trozos(D), CLAVES = F.map(f => (f.clave || '').split('|').map(nz));
  const esClave = (i: number, w: string) => CLAVES[i].some(c => c && (nz(w) === c || (c.length > 3 && nz(w).startsWith(c))));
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
  <filter id="rnA"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={f % 97} /><feColorMatrix values="0.6 0.2 0 0 0  0.2 0.5 0.1 0 0  0 0.2 0.7 0 0  0 0 0 2.2 -1.05" /></filter>
  <rect width={W} height={H} filter="url(#rnA)" />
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
const LUZ = 'contrast(1.08) brightness(1.75) saturate(0.8)';
const Fija: React.FC<{src: string; a: number; b: number; t: number; z0?: number; z1?: number; ox?: number; oy?: number; filtro?: string}> = ({src, a, b, t, z0 = 1.03, z1 = 1.12, ox = 50, oy = 50, filtro = LUZ}) => {
  if (t < a || t > b + 0.05) return null;
  const z = interpolate(t, [a, b], [z0, z1], {...cl, easing: Easing.inOut(Easing.sin)});
  return <AbsoluteFill style={{transform: `scale(${z}) translate(${Math.sin(t * 1.3) * 4}px, ${Math.sin(t * 0.9 + 1) * 4}px)`, transformOrigin: `${ox}% ${oy}%`, filter: filtro}}><Img src={staticFile('ascensor/' + src)} style={{width: W, height: H}} /></AbsoluteFill>;
};


// ---- config de cada parte: plano por frase [img, z0, z1, ox, oy, sepia], textos grandes y final ----
type Txt = {i: number; w: string; hasta?: number; cifra?: string; sub?: string; big?: React.ReactNode; color?: string; y?: number; size?: number};
type Cfg = {D: any; hook: [string, string, string]; planos: any[]; txt: Txt[]; golpes: [number, string][]; dilema?: [string, string]; pregunta?: React.ReactNode; portada: [string, string, string, string]};
const P = (img: string, z0 = 1.0, z1 = 1.15, ox = 50, oy = 50, sep = 0) => [img, z0, z1, ox, oy, sep];
const DIL_P = ['SUBES POR LA TRAMPILLA', 'TE QUEDAS QUIETO, EN SILENCIO'] as [string, string];
export const CFG: Record<string, Cfg> = {
  '1': {D: J1, hook: ['PARTE 1 · ATRAPADO EN EL ASCENSOR', 'SE PARA', 'ENTRE DOS PISOS'],
    planos: [P('parada', 1.0, 1.2), P('botones', 1.0, 1.15), P('parada', 1.15, 1.3, 50, 40), P('botones', 1.1, 1.35, 40, 20), P('parada', 1.0, 1.1), P('cabina', 1.0, 1.15),
      P('hueco', 1.1, 1.3, 50, 50, 1), P('parada', 1.2, 1.35), P('cabina', 1.05, 1.2), P('parada', 1.0, 1.1), P('parada', 1.1, 1.15), P('parada', 1.15, 1.2)],
    txt: [{i: 6, w: '1999', hasta: 7, cifra: '1999', sub: 'Nueva York · caso real'}, {i: 7, w: 'cuarenta', hasta: 8, cifra: '41 HORAS', sub: 'sin agua · sin nadie'},
      {i: 4, w: 'lunes', hasta: 5, big: <>NADIE VUELVE<br /><span style={{color: AMAR}}>HASTA EL LUNES</span></>}],
    golpes: [[2, 'seco']], dilema: ['FUERZAS LAS PUERTAS', 'ESPERAS Y PULSAS LA ALARMA'],
    portada: ['parada', 'ATRAPADO', 'EN EL ASCENSOR', '41 HORAS · CASO REAL']},
  '2a': {D: J2a, hook: ['PARTE 2 · GANÓ LA A', 'DETRÁS', 'NO HAY RELLANO'],
    planos: [P('parada', 1.1, 1.25), P('pared39', 1.0, 1.15), P('pared39', 1.15, 1.4, 50, 52), P('hueco', 1.0, 1.2), P('parada', 1.2, 1.3), P('hueco', 1.1, 1.3, 50, 50, 1),
      P('hueco', 1.2, 1.35, 50, 50, 1), P('parada', 1.0, 1.15), P('techo', 1.0, 1.3, 50, 35), P('techo', 1.2, 1.25), P('techo', 1.25, 1.3)],
    txt: [{i: 5, w: '1854', hasta: 6, cifra: '1854', sub: 'Elisha Otis · Nueva York'}, {i: 6, w: 'freno', hasta: 7, big: <>SU FRENO<br /><span style={{color: AMAR}}>LA SUJETÓ</span></>},
      {i: 4, w: 'frena', hasta: 5, big: <>SE FRENA<br /><span style={{color: AMAR}}>EN SECO</span></>, size: 130}],
    golpes: [[3, 'cae'], [4, 'frena']], dilema: DIL_P, portada: ['pared39', 'DETRÁS DE', 'LA PUERTA…', 'PARTE 2']},
  '2b': {D: J2b, hook: ['PARTE 2 · GANÓ LA B', 'EL BOTÓN', 'NO HACE NADA'],
    planos: [P('botones', 1.0, 1.15), P('botones', 1.15, 1.3, 40, 20), P('botones', 1.1, 1.3, 50, 60), P('parada', 1.0, 1.15), P('botones', 1.2, 1.35, 50, 60, 1), P('botones', 1.3, 1.4, 50, 60, 1),
      P('parada', 1.1, 1.25), P('parada', 1.25, 1.4, 60, 40), P('cabina', 1.0, 1.15), P('techo', 1.0, 1.3, 50, 35), P('techo', 1.2, 1.25), P('techo', 1.25, 1.3)],
    txt: [{i: 4, w: '1990', hasta: 5, cifra: '1990', sub: 'el botón no hace nada'}, {i: 5, w: 'controlas', hasta: 6, big: <>ES UN<br /><span style={{color: AMAR}}>PLACEBO</span></>, size: 130},
      {i: 7, w: 'muevas', hasta: 8, big: <span style={{color: ROJO}}>«NO TE MUEVAS»</span>, size: 110}],
    golpes: [[7, 'muevas']], dilema: DIL_P, portada: ['botones', 'ESTE BOTÓN', 'ES FALSO', 'PARTE 2']},
  '3a': {D: J3a, hook: ['FINAL · GANÓ LA A', 'LA CABINA CAE', 'CONTIGO ENCIMA'],
    planos: [P('techo', 1.0, 1.25, 50, 35), P('hueco', 1.0, 1.2), P('hueco', 1.2, 1.4, 50, 20), P('hueco', 1.3, 1.6), P('parada', 1.0, 1.1), P('hueco', 1.1, 1.3, 50, 50, 1),
      P('hueco', 1.2, 1.35, 50, 50, 1), P('parada', 1.1, 1.2), P('sotano', 1.0, 1.2, 50, 45), P('sotano', 1.2, 1.45, 50, 45), P('sotano', 1.4, 1.45, 50, 45)],
    txt: [{i: 5, w: '1945', hasta: 5, cifra: '1945', sub: 'Empire State · Nueva York'}, {i: 5, w: 'setenta', hasta: 6, cifra: '75 PISOS', sub: 'y sobrevivió'},
      {i: 6, w: 'cojin', hasta: 7, big: <>EL AIRE<br /><span style={{color: AMAR}}>LA FRENÓ</span></>, size: 130},
      {i: 9, w: 'movieras', hasta: 10, big: <span style={{color: ROJO}}>«TE DIJE QUE NO TE MOVIERAS»</span>, size: 90}],
    golpes: [[3, 'cae'], [7, 'despiertas']], pregunta: <>¿QUIÉN CREES<br /><span style={{color: AMAR}}>QUE ERA?</span></>, portada: ['hueco', 'LA CABINA', 'CAE', 'FINAL']},
  '3b': {D: J3b, hook: ['FINAL · GANÓ LA B', 'ALGUIEN ABRE', 'LA TRAMPILLA'],
    planos: [P('parada', 1.1, 1.25), P('bombero', 1.0, 1.2), P('bombero', 1.2, 1.35), P('bombero', 1.1, 1.2), P('hueco', 1.0, 1.25), P('cabina', 1.0, 1.1), P('hueco', 1.1, 1.3, 50, 50, 1),
      P('hueco', 1.2, 1.35, 50, 50, 1), P('cabina', 1.1, 1.2), P('parada', 1.2, 1.35), P('parada', 1.3, 1.35)],
    txt: [{i: 6, w: 'cuatro', hasta: 7, cifra: '4 A 8', sub: 'cables por ascensor'}, {i: 7, w: 'cada', hasta: 8, big: <>CADA UNO<br /><span style={{color: AMAR}}>AGUANTA LA CABINA</span></>, size: 100},
      {i: 9, w: 'voz', hasta: 10, big: <span style={{color: ROJO}}>«UNA VOZ. DESDE DENTRO»</span>, size: 100}],
    golpes: [[1, 'abre'], [4, 'roto']], pregunta: <>¿QUIÉN ESTABA<br /><span style={{color: AMAR}}>AHÍ DENTRO CONTIGO?</span></>, portada: ['bombero', 'ALGUIEN ABRE', 'LA TRAMPILLA', 'FINAL']},
};
export const durAsc = (id: string) => Math.ceil(CFG[id].D.total * FPSA);

export const Ascensor: React.FC<{id: string; audio?: string}> = ({id, audio = ''}) => {
  const C = CFG[id], D = C.D, F = D.frases, f = useCurrentFrame(), t = f / FPS;
  const T = (i: number) => (i < F.length ? F[i].words[0].a : D.total);
  let i = 0; for (let k = 0; k < F.length; k++) if (t >= T(k) - 0.05) i = k;
  const S = (k: number) => (k === 0 ? 0 : T(k) - 0.15);
  const golpe = C.golpes.reduce((a, [k, w]) => a + Math.max(0, 1 - Math.abs(t - kw(F, k, w)) / 0.35), 0);
  const fin = C.dilema ? F.length - 2 : F.length - 1;   // desde aquí: dilema o pregunta final
  const pl = C.planos;
  const emer = 0.85 + 0.15 * Math.sin(t * 7) * (hash(Math.floor(t * 6)) > 0.8 ? 1 : 0.3);   // la luz de emergencia tiembla
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${(hash(f, 1) - 0.5) * 22 * golpe}px, ${(hash(f, 2) - 0.5) * 14 * golpe}px)`, filter: `brightness(${emer})`}}>
      {pl.map(([img, z0, z1, ox, oy, sep], k) => <Fija key={k} src={img + '.jpg'} a={S(k)} b={k === pl.length - 1 ? D.total + 0.1 : S(k + 1)} t={t} z0={z0} z1={z1} ox={ox} oy={oy}
        filtro={LUZ + (sep ? ' sepia(0.7) blur(2px)' : '')} />)}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.65) 100%)'}} />
      <Ruido f={f} k={0.16} />
    </AbsoluteFill>
    {t < 2.7 && <div style={{position: 'absolute', left: 0, right: 0, top: 150, textAlign: 'center', opacity: interpolate(t, [2.4, 2.7], [1, 0], cl)}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 40, color: '#111', marginBottom: 18}}>{C.hook[0]}</div>
      {C.hook.slice(1).map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 108, lineHeight: 1.04, color: k === 1 ? AMAR : '#fff',
        textShadow: '0 0 40px rgba(0,0,0,0.95), 0 8px 0 rgba(0,0,0,0.7)', transform: `translateX(${(hash(f, k) - 0.5) * 6}px)`}}>{l}</div>)}
    </div>}
    {C.txt.map((x, k) => {const a = kw(F, x.i, x.w) - (x.big ? 0.05 : 0), b = x.hasta === x.i ? kw(F, x.i, 'setenta') - 0.1 : S(x.hasta ?? x.i + 1);
      return x.cifra ? <Cifra key={k} t={t} a={a} b={b} txt={x.cifra} sub={x.sub} /> : <Grande key={k} t={t} a={a} b={b} txt={x.big} size={x.size ?? 115} y={x.y ?? 1250} />;})}
    {i >= fin && <>
      <AbsoluteFill style={{background: 'rgba(0,0,0,0.45)'}} />
      {C.dilema ? <div style={{position: 'absolute', left: 60, right: 60, top: 360}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 96, color: '#fff', textAlign: 'center', marginBottom: 50, textShadow: '0 0 30px #000'}}>¿QUÉ HACES?</div>
        {C.dilema.map((o, k) => {const p = interpolate(t, [S(fin) + 0.25 * k, S(fin) + 0.25 * k + 0.3], [0, 1], {...cl, easing: BACK});
          return <div key={k} style={{display: 'flex', alignItems: 'center', gap: 30, background: k ? 'rgba(255,255,255,0.95)' : AMAR, padding: '34px 36px', marginBottom: 40, transform: `scale(${p})`}}>
            <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 130, color: '#111', lineHeight: 1}}>{k ? 'B' : 'A'}</div>
            <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 58, color: '#111', lineHeight: 1.1}}>{o}</div></div>;})}
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 50, color: '#fff', textAlign: 'center', marginTop: 30, textShadow: '0 0 12px #000'}}>COMENTA A o B ▼</div>
      </div> : <div style={{position: 'absolute', left: 50, right: 50, top: 600, textAlign: 'center', transform: `scale(${interpolate(t, [S(fin), S(fin) + 0.3], [0.6, 1], {...cl, easing: BACK})})`}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 112, lineHeight: 1.05, color: '#fff', textShadow: '0 0 40px #000, 0 8px 0 rgba(0,0,0,0.7)'}}>{C.pregunta}</div>
        <div style={{display: 'inline-block', marginTop: 60, background: AMAR, padding: '18px 36px 12px', fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#111'}}>RESPONDE EN COMENTARIOS ▼</div>
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#fff', marginTop: 26, textShadow: '0 0 12px #000'}}>FIN DE «ATRAPADO EN EL ASCENSOR»</div>
      </div>}
    </>}
    {i < fin && <Subtitulo t={t} D={D} />}
    {audio && <Audio src={staticFile(audio)} />}
  </AbsoluteFill>;
};

export const AscensorPortada: React.FC<{id: string}> = ({id}) => {const [img, l1, l2, eti] = CFG[id].portada; return <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{filter: 'contrast(1.1) brightness(2.6) saturate(0.9)'}}><Img src={staticFile('ascensor/' + img + '.jpg')} style={{width: W, height: H, transform: 'scale(1.2)'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.75) 100%)'}} />
  <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center'}}>
    {[l1, l2].map((l, k) => <div key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 132, lineHeight: 1.02, color: k ? AMAR : '#fff', textShadow: '0 0 40px #000, 0 10px 0 rgba(0,0,0,0.7)'}}>{l}</div>)}
  </div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 1480, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 70, color: '#fff', textShadow: '0 0 30px #000'}}>{eti}</div>
</AbsoluteFill>;};
