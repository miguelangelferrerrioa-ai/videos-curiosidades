// @ts-nocheck
// Puestas en escena alternativas del vídeo largo (para que cada dato no siga la misma plantilla):
//  LUGAR (globo → escena → foto), ARCHIVO (foto real a pantalla completa + línea temporal), COMPARATIVA (pantalla
//  partida A | B con cifras) y DETALLE (lupa sobre la escena + ficha técnica). Usa los recursos de ./comun.
import React from 'react';
import {AbsoluteFill, Img, staticFile, interpolate, Easing} from 'remotion';
import {AMAR, AZUL, SANS, MONO, cl, IO, OUT, BACK, sombra} from './comun';

const img = (s: string) => staticFile('datos20/' + s);

// ---------- ficha técnica: panel lateral con filas que entran escalonadas ----------
export const Ficha: React.FC<{t: number; d: number; titulo: string; filas: [string, string][]; lado?: 1 | -1}> = ({t, d, titulo, filas, lado = 1}) => {
  if (t < 0 || t > d) return null;
  const u = interpolate(t, [0, 0.5], [0, 1], {...cl, easing: IO}), s = interpolate(t, [d - 0.4, d], [0, 1], {...cl, easing: IO});
  const x = lado > 0 ? {right: 90} : {left: 90};
  return <div style={{position: 'absolute', top: 200, width: 560, ...x, transform: `translateX(${(1 - u + s) * 640 * lado}px)`,
    background: 'rgba(10,14,24,0.82)', backdropFilter: 'blur(14px)', borderLeft: `8px solid ${AMAR}`, borderRadius: 6, padding: '30px 34px 18px', boxShadow: '0 30px 80px rgba(0,0,0,0.55)'}}>
    <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 22, color: AMAR, letterSpacing: 6, marginBottom: 18}}>{titulo}</div>
    {filas.map(([k, v], i) => {const e = interpolate(t, [0.35 + i * 0.22, 0.7 + i * 0.22], [0, 1], {...cl, easing: OUT});
      return <div key={i} style={{opacity: e, transform: `translateY(${(1 - e) * 16}px)`, borderTop: i ? '1px solid rgba(255,255,255,0.12)' : 'none', padding: '14px 0'}}>
        <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 18, color: 'rgba(255,255,255,0.55)', letterSpacing: 3}}>{k}</div>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 40, color: '#fff', lineHeight: 1.1, marginTop: 4}}>{v}</div></div>;})}
  </div>;
};

// ---------- lupa: círculo que amplía un punto de la escena, unido con una línea ----------
export const Lupa: React.FC<{t: number; d: number; src: string; fx: number; fy: number; x: number; y: number; r?: number; zoom?: number; txt?: string}> = ({t, d, src, fx, fy, x, y, r = 210, zoom = 2.6, txt}) => {
  if (t < 0 || t > d) return null;
  const u = interpolate(t, [0, 0.55], [0, 1], {...cl, easing: BACK}), s = interpolate(t, [d - 0.35, d], [1, 0], cl);
  const lin = interpolate(t, [0.1, 0.5], [0, 1], {...cl, easing: OUT}); const px = fx * 1920, py = fy * 1080;
  const z = zoom * interpolate(t, [0, d], [1, 1.12], cl);
  return <AbsoluteFill style={{opacity: s}}>
    <svg width={1920} height={1080} style={{position: 'absolute'}}>
      <circle cx={px} cy={py} r={34 * lin} fill="none" stroke={AMAR} strokeWidth={5} />
      <line x1={px} y1={py} x2={px + (x - px) * lin} y2={py + (y - py) * lin} stroke={AMAR} strokeWidth={4} />
    </svg>
    <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', overflow: 'hidden', transform: `scale(${u})`,
      border: `8px solid ${AMAR}`, boxShadow: '0 25px 70px rgba(0,0,0,0.7)'}}>
      <Img src={img(src)} style={{position: 'absolute', width: 1920 * z, height: 1080 * z, left: r - px * z, top: r - py * z}} />
    </div>
    {txt && <div style={{position: 'absolute', left: x - 300, width: 600, top: y + r + 22, textAlign: 'center', opacity: u, fontFamily: SANS, fontWeight: 800, fontSize: 34, color: '#fff', textShadow: sombra, letterSpacing: 2}}>{txt}</div>}
  </AbsoluteFill>;
};

// ---------- comparativa: pantalla partida en diagonal, A contra B, con cifra o rótulo en cada mitad ----------
export const Comparativa: React.FC<{t: number; d: number; a: {src: string; tit: string; val: string}; b: {src: string; tit: string; val: string}; vs?: string}> = ({t, d, a, b, vs = 'VS'}) => {
  if (t < 0 || t > d) return null;
  const ea = interpolate(t, [0, 0.5], [0, 1], {...cl, easing: IO}), eb = interpolate(t, [0.25, 0.75], [0, 1], {...cl, easing: IO});
  const s = interpolate(t, [d - 0.45, d], [0, 1], {...cl, easing: IO}); const kb = interpolate(t, [0, d], [1.0, 1.08], cl);
  const Mitad = ({m, e, izq}) => <div style={{position: 'absolute', top: 0, height: 1080, width: 1920, overflow: 'hidden',
      clipPath: izq ? 'polygon(0 0, 54% 0, 46% 100%, 0 100%)' : 'polygon(54% 0, 100% 0, 100% 100%, 46% 100%)',
      transform: `translateX(${((1 - e) + s) * (izq ? -60 : 60)}%)`}}>
    <Img src={img(m.src)} style={{width: 1920, height: 1080, objectFit: 'cover', transform: `scale(${kb})`, filter: 'brightness(0.72)'}} />
    <div style={{position: 'absolute', [izq ? 'left' : 'right']: 110, top: 150, textAlign: izq ? 'left' : 'right', width: 700}}>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 26, color: AMAR, letterSpacing: 6, textShadow: sombra}}>{m.tit}</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: m.val.length > 9 ? 84 : 130, color: '#fff', lineHeight: 1, marginTop: 10, textShadow: sombra}}>{m.val}</div>
    </div></div>;
  const v = interpolate(t, [0.55, 0.95], [0, 1], {...cl, easing: BACK});
  return <AbsoluteFill>
    <Mitad m={a} e={ea} izq />
    <Mitad m={b} e={eb} />
    <svg width={1920} height={1080} style={{position: 'absolute', opacity: eb * (1 - s)}}><line x1={1037} y1={0} x2={883} y2={1080} stroke={AMAR} strokeWidth={8} /></svg>
    <div style={{position: 'absolute', left: 960 - 70, top: 540 - 70, width: 140, height: 140, borderRadius: '50%', background: AMAR, display: 'flex', alignItems: 'center', justifyContent: 'center',
      transform: `scale(${v * (1 - s)})`, boxShadow: '0 10px 40px rgba(0,0,0,0.6)', fontFamily: SANS, fontWeight: 800, fontSize: vs.length > 2 ? 40 : 56, color: '#111'}}>{vs}</div>
  </AbsoluteFill>;
};

// ---------- archivo: foto real a pantalla completa (tono antiguo, Ken Burns) + línea temporal con el año ----------
export const Archivo: React.FC<{t: number; d: number; src: string; pie: string; cred: string; anio: number; desde?: number; hasta?: number; marca?: string; txt?: string}> = ({t, d, src, pie, cred, anio, desde = 1800, hasta = 2026, marca, txt}) => {
  if (t < 0 || t > d) return null;
  const o = interpolate(t, [0, 0.35, d - 0.35, d], [0, 1, 1, 0], cl), kb = interpolate(t, [0, d], [1.04, 1.16], cl);
  const p = interpolate(t, [0.4, 1.6], [0, 1], {...cl, easing: IO}); const pos = (anio - desde) / (hasta - desde);
  return <AbsoluteFill style={{opacity: o, background: '#0b0906'}}>
    <AbsoluteFill style={{filter: 'blur(28px) brightness(0.35) sepia(0.6)'}}><Img src={img(src)} style={{width: 1920, height: 1080, objectFit: 'cover'}} /></AbsoluteFill>
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 120}}>
      <div style={{height: 720, overflow: 'hidden', boxShadow: '0 30px 90px rgba(0,0,0,0.8)', border: '10px solid #efe6d2'}}>
        <Img src={img(src)} style={{height: 720, transform: `scale(${kb})`, filter: 'sepia(0.35) contrast(1.05)'}} /></div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 20, color: 'rgba(255,255,255,0.6)', marginTop: 14, letterSpacing: 2}}>{pie} · {cred}</div>
    </AbsoluteFill>
    {/* línea temporal */}
    <div style={{position: 'absolute', left: 160, right: 160, bottom: 150, height: 4, background: 'rgba(255,255,255,0.25)'}}>
      <div style={{width: `${pos * p * 100}%`, height: 4, background: AMAR}} />
      {[desde, hasta].map((y, k) => <div key={k} style={{position: 'absolute', [k ? 'right' : 'left']: 0, top: 14, fontFamily: MONO, fontWeight: 800, fontSize: 22, color: 'rgba(255,255,255,0.55)'}}>{marca && k ? marca : y}</div>)}
      <div style={{position: 'absolute', left: `${pos * p * 100}%`, top: -78, transform: 'translateX(-50%)', textAlign: 'center', opacity: p}}>
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 60, color: AMAR, textShadow: sombra, lineHeight: 1}}>{txt || (anio < 0 ? `${-anio} a. C.` : anio)}</div>
        <div style={{width: 18, height: 18, borderRadius: '50%', background: AMAR, margin: '8px auto 0', boxShadow: `0 0 20px ${AMAR}`}} /></div>
    </div>
  </AbsoluteFill>;
};
