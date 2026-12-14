// @ts-nocheck
// Montaje común de las curiosidades en Blender cine (vídeos 36–39): planos de Blender sincronizados con la voz
// (lib/sync: planosVoz + PlanoSync, 24 fps), titular grande en el primer segundo, cifras grandes abajo, subtítulos de
// 2 líneas arriba con la clave en amarillo, viñeta y mezcla. Cada vídeo es un objeto CFG (abajo) y dos composiciones.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/jetbrains-mono/800.css';
import {planosVoz, PlanoSync, Subs2L} from './lib/sync';
import MO from './monowi.json'; import GA from './garbo.json'; import LU from './luna.json'; import WO from './wojtek.json';
import PMO from '../../videos/36-monowi/plan.json'; import PGA from '../../videos/37-garbo/plan.json';
import PLU from '../../videos/38-basura-luna/plan.json'; import PWO from '../../videos/39-wojtek/plan.json';
import MMO from '../public/monowi/planos.json'; import MGA from '../public/garbo/planos.json';
import MLU from '../public/luna/planos.json'; import MWO from '../public/wojtek/planos.json';

export const FPS = 24; const W = 1080, H = 1920, AMAR = '#FFD23F';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const SANS = 'Montserrat', MONO = 'JetBrains Mono';
const grande = (c = '#fff', s = 130): React.CSSProperties => ({fontFamily: SANS, fontWeight: 800, fontSize: s, lineHeight: 1.02, color: c,
  textShadow: '0 0 40px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -2});
const sub: React.CSSProperties = {fontFamily: MONO, fontWeight: 800, fontSize: 48, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000'};

const fn = (D) => {
  const F = D.frases, T = (i: number) => (i < F.length ? F[i].words[0].a : D.total), S = (i: number) => (i === 0 ? 0 : i >= F.length ? D.total : T(i) - 0.3);
  const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;
  return {T, S, kw};
};
// cifra: [frase, palabra donde aparece, texto grande, texto pequeño]
export const CFG = {
  monowi: {D: MO, P: PMO, M: MMO, tit: ['ESTE PUEBLO TIENE', 'UNA SOLA', 'VECINA'], pie: 'MONOWI · NEBRASKA', sepia: [2, 2],
    cifras: [[2, '150', '150', 'VECINOS HACIA 1930'], [4, '2000', '2', 'QUEDABAN EN EL AÑO 2000'], [9, '5.000', '5.000', 'LIBROS DE RUDY'], [10, 'segundo', 'POP. 2', 'EN EL CENSO DE 2020']]},
  garbo: {D: GA, P: PGA, M: MGA, tit: ['ENGAÑÓ A HITLER', 'CON 27 ESPÍAS', 'INVENTADOS'], pie: 'JUAN PUJOL · «GARBO»', sepia: [1, 2],
    cifras: [[5, '27', '27', 'ESPÍAS QUE NO EXISTÍAN'], [7, 'Calais', 'CALAIS', 'LOS NAZIS ESPERANDO'], [8, 'Hierro', '2 MEDALLAS', 'UNA DE CADA BANDO']]},
  luna: {D: LU, P: PLU, M: MLU, tit: ['EN LA LUNA HAY', '96 BOLSAS', 'DE CACA'], pie: 'MISIONES APOLO · 1969–1972', sepia: null,
    cifras: [[0, '96', '96', 'BOLSAS DE RESIDUOS'], [4, '50', '+50 AÑOS', 'ALLÍ SIGUEN'], [7, 'millones', '3 MILLONES $', 'PARA RECICLARLAS']]},
  wojtek: {D: WO, P: PWO, M: MWO, tit: ['ESTE OSO FUE', 'CABO DEL', 'EJÉRCITO'], pie: 'WOJTEK · 1942–1963', sepia: [1, 6],
    cifras: [[5, '45', '45 KG', 'CAJAS DE PROYECTILES'], [7, 'Edimburgo', '1963', 'MUERE EN EDIMBURGO']]},
};
export const durCur = (n: string) => Math.ceil(CFG[n].D.total * FPS);

const Bloque: React.FC<{t: number; a: number; b: number; top: number; children: React.ReactNode}> = ({t, a, b, top, children}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.25], [1.5, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.06, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 30, right: 30, top, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>{children}</div>;
};

export const Curiosidad: React.FC<{n: string; audio?: boolean}> = ({n, audio = true}) => {
  const {D, P, M, tit, pie, cifras, sepia} = CFG[n]; const {T, S, kw} = fn(D);
  const PL = planosVoz(D, P.planos, M);
  const f = useCurrentFrame(), t = f / FPS;
  const sep = sepia && t >= S(sepia[0]) && t < S(sepia[1] + 1);
  const CIF = cifras.map(([i, w, big, s]) => ({a: kw(i, w) - 0.1, b: S(i + 1) - 0.05, big, s}));
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: sep ? 'sepia(0.7) contrast(1.08) saturate(0.85)' : 'contrast(1.06) saturate(1.05)'}}>
      {PL.map(q => <Sequence key={q.p} from={Math.round(q.a * FPS)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * FPS))}>
        <PlanoSync q={q} carpeta={n} clip={M[q.p]?.tipo === 'anim' ? M[q.p].fotogramas * (M[q.p].paso || 2) / FPS : undefined} /></Sequence>)}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 65%, rgba(0,0,0,0.55) 100%)'}} />
    <Bloque t={t} a={0} b={T(1) - 0.1} top={560}>
      <div style={grande('#fff', 96)}>{tit[0]}</div>
      <div style={{...grande(AMAR, 120), marginTop: 6}}>{tit[1]}<br />{tit[2]}</div>
    </Bloque>
    {CIF.map((c, k) => <Bloque key={k} t={t} a={c.a} b={c.b} top={1320}>
      <div style={grande(AMAR, 140)}>{c.big}</div>
      <div style={sub}>{c.s}</div>
    </Bloque>)}
    {t >= T(1) - 0.1 && t < S(2) && <div style={{position: 'absolute', left: 0, right: 0, top: 1480, textAlign: 'center', ...sub, fontSize: 44,
      opacity: interpolate(t, [T(1) - 0.1, T(1) + 0.2], [0, 1], cl)}}>{pie}</div>}
    <Subs2L D={D} t={t} top={200} size={66} />
    {audio && <Audio src={staticFile(`${n}/mezcla.wav`)} />}
  </AbsoluteFill>;
};

export const CuriosidadPortada: React.FC<{n: string}> = ({n}) => {
  const {tit, pie, M} = CFG[n];
  const g = M.gancho?.tipo === 'fija';
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.1) brightness(1.05)'}}>
      {g ? <Img src={staticFile(`${n}/gancho.jpg`)} style={{width: W, height: H}} />
        : <OffthreadVideo src={staticFile(`${n}/gancho.mp4`)} muted startFrom={36} style={{width: W, height: H}} />}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0) 38%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.6) 100%)'}} />
    <div style={{position: 'absolute', left: 30, right: 30, top: 170, textAlign: 'center'}}>
      <div style={grande('#fff', 100)}>{tit[0]}</div>
      <div style={{...grande(AMAR, 124), marginTop: 6}}>{tit[1]}<br />{tit[2]}</div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1560, textAlign: 'center', ...sub, fontSize: 50}}>{pie}</div>
  </AbsoluteFill>;
};
