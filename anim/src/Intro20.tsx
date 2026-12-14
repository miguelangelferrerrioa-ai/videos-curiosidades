// @ts-nocheck
// Intro «Ensamblaje» del canal (vídeos largos, desde el 34): fotogramas de Blender (motor/blender_intro_ojo.py, 1920×1080,
// 30 fps, public/datos20/intro_final) + resplandor de las luces altas, lema, viñeta, grano y sonido sincronizado con cada
// pieza que encaja. 6,5 s.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/montserrat/600.css';

const FPS = 24, N = 195, FPS_PNG = 30,  // la secuencia de Blender está a 30: se elige el fotograma por tiempo
  SANS = 'Montserrat';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const OUT = Easing.bezier(0.16, 1, 0.3, 1);
export const INTRO_DUR = 6.5;
// mismos tiempos que el script de Blender: llegada de cada pieza y bloqueo
const GOLPES = [1.30, 1.47, 1.64, 1.81, 1.98, 2.15, 2.32, 2.49, 2.66, 2.83], LOCK = 2.88, TXT = LOCK + 0.9;

export const Intro20: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS;
  const src = staticFile(`datos20/intro_final/${String(Math.min(Math.round(t * FPS_PNG), N - 1)).padStart(4, '0')}.png`);
  const st = {position: 'absolute', inset: 0, width: 1920, height: 1080};
  const lema = interpolate(t, [5.45, 6.0], [0, 1], {...cl, easing: OUT});
  const fuera = interpolate(t, [INTRO_DUR - 0.4, INTRO_DUR], [1, 0], cl);
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{opacity: fuera}}>
      <Img src={src} style={st} />
      {/* resplandor: solo lo más brillante, difuminado encima */}
      <Img src={src} style={{...st, filter: 'brightness(0.55) contrast(3) blur(12px)', mixBlendMode: 'screen', opacity: 0.55}} />
      <Img src={src} style={{...st, filter: 'brightness(0.5) contrast(3.5) blur(40px)', mixBlendMode: 'screen', opacity: 0.45}} />
      <div style={{position: 'absolute', top: 935, width: '100%', textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 28,
        letterSpacing: interpolate(lema, [0, 1], [26, 13]), color: '#a9acb4', opacity: lema * 0.9}}>CURIOSIDADES QUE NO TE ESPERAS</div>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.7) 100%)'}} />
      <AbsoluteFill style={{opacity: 0.06, mixBlendMode: 'overlay', backgroundImage: `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' seed='${f % 9}'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")`}} />
    </AbsoluteFill>
    {/* sonido */}
    <Audio src={staticFile('datos20/sfx/bass-rumble-long.wav')} volume={(fr) => interpolate(fr / FPS, [0, 0.6, 4.5, 6.4], [0, 0.45, 0.45, 0], cl)} />
    <Sequence from={Math.round((LOCK - 2.19) * FPS)}><Audio src={staticFile('datos20/sfx/riser-2s-soft.wav')} volume={0.45} /></Sequence>
    {GOLPES.map((g, i) => <React.Fragment key={i}>
      <Sequence from={Math.round((g - 0.28) * FPS)}><Audio src={staticFile('datos20/sfx/whoosh-fast-medium.wav')} volume={0.18} /></Sequence>
      <Sequence from={Math.round(g * FPS)}><Audio src={staticFile(`datos20/sfx/mechanical-latch-${i % 2 ? 'light' : 'heavy'}.wav`)} volume={0.55} /></Sequence>
    </React.Fragment>)}
    <Sequence from={Math.round(1.7 * FPS)}><Audio src={staticFile('datos20/sfx/mechanical-ratchet-light.wav')} volume={0.3} /></Sequence>
    <Sequence from={Math.round(LOCK * FPS)}><Audio src={staticFile('datos20/sfx/mechanical-lock-heavy.wav')} volume={0.8} /></Sequence>
    <Sequence from={Math.round(LOCK * FPS)}><Audio src={staticFile('datos20/sfx/cinematic-metal-massive.wav')} volume={0.6} /></Sequence>
    <Sequence from={Math.round(LOCK * FPS)}><Audio src={staticFile('datos20/sfx/bass-sub-drop-medium.wav')} volume={0.6} /></Sequence>
    <Sequence from={Math.round(TXT * FPS)}><Audio src={staticFile('datos20/sfx/sting-bold-long.wav')} volume={0.45} /></Sequence>
  </AbsoluteFill>;
};
