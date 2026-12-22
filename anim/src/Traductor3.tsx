// «El traductor de casas · Parte 2» (vídeo 54): plano secuencia de Blender (motor/blender_traductor3.py) + subtítulos, gancho y A/B.
// Acento POV: naranja #F59E0B. Nada tapa las manos ni la pared; textos dentro de la zona segura (260 arriba, 480 abajo, 160 derecha).
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing, getInputProps} from 'remotion';
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import J from './traductor2.json';

export const FPS3T = 24, DUR3T = Math.round(53.0 * 24);
const AMB = '#F59E0B', TXT = '#F8FAFC', F = 'Montserrat, sans-serif';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const OUT = Easing.out(Easing.cubic), BACK = Easing.bezier(0.34, 1.5, 0.64, 1);
type W = {w: string; a: number; b: number};
const FR = (J as any).frases as {words: W[]; clave?: string}[];
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const CLAVE = ['mismo|ruido|romper', 'golpes|calla|pasos', 'calla|pensando', 'responde|detras', 'boca|crujido', 'fin|siguiente', 'nombres|tachados', 'tuyo|tachar', 'cierra|lapiz', '', ''].map(s => s.split('|').filter(Boolean));
// grupos de lectura: cortan en la puntuación y no pasan de 22 letras
const GR = FR.flatMap((f, i) => {
  const r: {ws: W[]; i: number}[] = []; let c: W[] = [];
  const largo = (x: W[]) => x.map(w => w.w).join(' ').length;
  f.words.forEach((w, k) => {if (c.length && largo([...c, w]) > 22) {r.push({ws: c, i}); c = [];} c.push(w); if (/[.:;…?!»,]$/.test(w.w) && (largo(c) > 7 || (/[.…?!]$/.test(w.w) && largo(c) > 3) || k === f.words.length - 1)) {r.push({ws: c, i}); c = [];}});
  if (c.length) r.push({ws: c, i});
  return r;
}).filter(g => g.i < 9);
const SOMBRA = '0 0 18px rgba(0,0,0,0.95), 0 3px 10px rgba(0,0,0,0.9)';

const Subs: React.FC<{t: number}> = ({t}) => {
  if (t < 2.15) return null;
  const k = GR.findIndex((g, j) => t >= g.ws[0].a - 0.06 && t < Math.min(GR[j + 1] ? GR[j + 1].ws[0].a - 0.06 : 99, g.ws[g.ws.length - 1].b + 0.6));
  if (k < 0) return null;
  const g = GR[k], a = g.ws[0].a - 0.06;
  return <div style={{position: 'absolute', left: 60, right: 160, top: 1290, height: 150, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center',
    opacity: interpolate(t, [a, a + 0.1], [0, 1], cl), transform: `translateY(${interpolate(t, [a, a + 0.18], [16, 0], {...cl, easing: OUT})}px)`}}>
    <div style={{fontFamily: F, fontWeight: 800, fontSize: 66, lineHeight: 1.12, color: TXT, textShadow: SOMBRA, textWrap: 'balance' as any, background: 'rgba(11,18,32,0.62)', borderRadius: 18, padding: '10px 28px 14px'}}>
      {g.ws.map((w, j) => {const on = t >= w.a - 0.04, cv = CLAVE[g.i].includes(nz(w.w)); return <span key={j} style={{color: cv ? AMB : TXT, opacity: on ? 1 : 0.5}}>{w.w}{j < g.ws.length - 1 ? ' ' : ''}</span>;})}
    </div>
  </div>;
};
const Gancho: React.FC<{t: number}> = ({t}) => t > 2.15 ? null : <div style={{position: 'absolute', left: 60, right: 160, top: 280, opacity: interpolate(t, [1.85, 2.12], [1, 0], cl), transform: `scale(${interpolate(t, [0, 2.1], [1, 1.05], cl)})`, transformOrigin: '0 0'}}>
  <div style={{fontFamily: F, fontWeight: 800, fontSize: 92, lineHeight: 1.02, color: TXT, textShadow: SOMBRA}}>LE HAS</div>
  <div style={{fontFamily: F, fontWeight: 800, fontSize: 122, lineHeight: 1.0, color: AMB, textShadow: SOMBRA, marginTop: 6, whiteSpace: 'nowrap'}}>CONTESTADO</div>
</div>;
const Carta: React.FC<{t: number; a: number; l: string; txt: string; viva: boolean}> = ({t, a, l, txt, viva}) => {
  if (t < a) return null;
  const p = interpolate(t, [a, a + 0.28], [0, 1], {...cl, easing: BACK});
  return <div style={{display: 'flex', alignItems: 'center', gap: 28, background: 'rgba(11,18,32,0.82)', borderLeft: `12px solid ${viva ? AMB : 'rgba(248,250,252,0.35)'}`, borderRadius: 14, padding: '20px 30px', marginBottom: 22,
    transform: `translateX(${(1 - p) * -120}px)`, opacity: Math.min(1, p) * (viva ? 1 : 0.72)}}>
    <div style={{fontFamily: F, fontWeight: 800, fontSize: 104, lineHeight: 1, color: viva ? AMB : TXT}}>{l}</div>
    <div style={{fontFamily: F, fontWeight: 800, fontSize: 52, lineHeight: 1.12, color: TXT, textWrap: 'balance' as any}}>{txt}</div>
  </div>;
};
const Dilema: React.FC<{t: number}> = ({t}) => {
  if (t < 43.4 || t > 53) return null;
  const q = interpolate(t, [43.4, 43.62], [1.3, 1], {...cl, easing: OUT}), com = t >= 51.26;
  return <div style={{position: 'absolute', left: 60, right: 160, top: 280}}>
    <div style={{fontFamily: F, fontWeight: 800, fontSize: 96, color: TXT, textShadow: SOMBRA, transform: `scale(${q})`, transformOrigin: '0 50%', opacity: interpolate(t, [43.4, 43.52], [0, 1], cl), marginBottom: 28}}>
      {com ? <>COMENTA <span style={{color: AMB}}>A</span> o <span style={{color: AMB}}>B</span></> : '¿QUÉ HACES?'}</div>
    <Carta t={t} a={45.08} l="A" txt="Borras tu nombre y pones otro" viva={t < 48.45 || com} />
    <Carta t={t} a={48.45} l="B" txt="Te quedas a escucharla para siempre" viva />
  </div>;
};
const Grano: React.FC<{f: number}> = ({f}) => <svg width={1080} height={1920} style={{position: 'absolute', mixBlendMode: 'overlay', opacity: 0.20}}>
  <filter id="g3"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="1" seed={f % 60} /><feColorMatrix type="saturate" values="0" /></filter><rect width={1080} height={1920} filter="url(#g3)" /></svg>;
export const Traductor3: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS3T, v = (getInputProps() as any).video ?? 'traductor3/plano.mp4';
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'brightness(1.22) contrast(1.05) saturate(1.04)'}}><OffthreadVideo src={staticFile(v)} muted style={{width: 1080, height: 1920}} /></AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 65% at 50% 48%, transparent 45%, rgba(4,7,14,0.55) 100%)'}} />
    <Grano f={f} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(4,7,14,0.35) 0%, rgba(4,7,14,0.72) 18%, rgba(4,7,14,0.6) 28%, transparent 42%)', opacity: interpolate(t, [1.85, 2.15], [1, 0], cl)}} />
    <Gancho t={t} /><Subs t={t} /><Dilema t={t} />
    <Audio src={staticFile('traductor3/mezcla.wav')} />
  </AbsoluteFill>;
};
