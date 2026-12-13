// Prueba de 15 s «La explosión de Halifax» (6 dic 1917): escena de Blender (motor/blender_halifax.py) con cámara documental,
// textos grandes y sonido sintetizado (motor/sonido_halifax.py). Sin voz: es la prueba de estilo para las curiosidades.
import React from 'react';
import {AbsoluteFill, Audio, Easing, OffthreadVideo, interpolate, staticFile, useCurrentFrame} from 'remotion';

const FPS = 30, W = 1080, H = 1920, TB = 5.0;
const AMAR = '#FFD23F';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const SANS = 'Montserrat', MONO = 'JetBrains Mono';

const Bloque: React.FC<{t: number; a: number; b: number; top: number; children: React.ReactNode}> = ({t, a, b, top, children}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.25], [1.5, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.08, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 30, right: 30, top, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>{children}</div>;
};
const grande = (c = '#fff', s = 130): React.CSSProperties => ({fontFamily: SANS, fontWeight: 800, fontSize: s, lineHeight: 1.02, color: c, textShadow: '0 0 40px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -2});
const sub: React.CSSProperties = {fontFamily: MONO, fontWeight: 800, fontSize: 48, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000'};

export const HalifaxPrueba: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS, e = t - TB;
  const sac = e > 0.9 ? Math.max(0, 1 - (e - 0.9) / 2.5) : 0;
  const dx = (hash(f, 1) - 0.5) * 40 * sac, dy = (hash(f, 2) - 0.5) * 40 * sac;
  const blanco = interpolate(t, [TB, TB + 0.05, TB + 0.9], [0, 1, 0], cl);
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(1.05)`, filter: 'contrast(1.12) saturate(0.9)'}}>
      <OffthreadVideo src={staticFile('halifax/blender.mp4')} muted style={{width: W, height: H}} />
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.65) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.5) 100%)'}} />
    {blanco > 0 && <AbsoluteFill style={{background: '#fff8ea', opacity: blanco}} />}
    <Bloque t={t} a={0} b={2.8} top={170}>
      <div style={grande('#fff', 112)}>LA MAYOR<br />EXPLOSIÓN</div>
      <div style={{...grande(AMAR, 64), marginTop: 12}}>ANTES DE LA BOMBA ATÓMICA</div>
    </Bloque>
    <Bloque t={t} a={2.8} b={TB - 0.05} top={190}>
      <div style={grande(AMAR, 120)}>1917</div>
      <div style={sub}>HALIFAX · CANADÁ</div>
      <div style={{...sub, fontSize: 40, color: '#ffd9b0'}}>UN BARCO CON 2.500 T DE EXPLOSIVOS ARDE</div>
    </Bloque>
    <Bloque t={t} a={TB + 1.3} b={TB + 4.2} top={1300}>
      <div style={grande(AMAR, 118)}>3 KILOTONES</div>
      <div style={sub}>EN UN SEGUNDO</div>
    </Bloque>
    <Bloque t={t} a={TB + 4.4} b={15.1} top={1300}>
      <div style={grande('#fff', 120)}>≈2.000 MUERTOS</div>
      <div style={{...sub, color: AMAR}}>9.000 HERIDOS</div>
    </Bloque>
    <Audio src={staticFile('halifax/sonido.wav')} />
  </AbsoluteFill>;
};
