// Pruebas de transiciones del estilo documental (24 fps, 2560x1440). Guía: canal/estilo_largos.md
import React from 'react';
import {AbsoluteFill, Audio, interpolate, spring, useCurrentFrame, Easing} from 'remotion';
import {Amb, C, F, W, H, Gancho, Escala, Mapa, Tiempo} from './lib/doc';
import jcut from './trans/jcut.wav';

export const FPS_T = 24, DUR_T = 84, CORTE = 42, TR = 10; // corte a mitad; transición de 10 frames
const EO = Easing.bezier(0.22, 1, 0.36, 1);

const A_Gancho = () => <Gancho kicker="DATO 01 · LONDRES, 1928" cifra="1 moho" frase={<>en una placa<br/>olvidada</>} sub={<>Un descuido de vacaciones… <Amb>salvó millones de vidas</Amb></>} progreso={0.2}/>;
const A_Escala = () => <Escala kicker="ESCALA" n={109} grande="Sol · 1.391.000 km" pequeno="Tierra · 12.742 km" sub={<>Para cruzar el Sol harían falta <Amb>109 Tierras</Amb></>} progreso={0.3}/>;
const B_Mapa = () => <Mapa kicker="DÓNDE PASÓ" sub={<>Tres sitios, <Amb>un mismo mapa</Amb></>} progreso={0.45} puntos={[{n: 'Surtsey', c: [-20.6, 63.3], y: 1963}, {n: 'Halifax', c: [-63.6, 44.6], y: 1917, dy: 190}, {n: 'Monowi', c: [-98.3, 42.8], y: 2020, lado: 'left'}]}/>;
const B_Tiempo = () => <Tiempo kicker="LÍNEA DE TIEMPO" sub={<>Cuatro inventos, <Amb>un mismo error</Amb></>} progreso={0.45} eventos={[{y: 1895, t: 'Rayos X', d: 'Röntgen ve sus huesos'}, {y: 1928, t: 'Penicilina', d: 'Un moho olvidado'}, {y: 1945, t: 'Microondas', d: 'Una chocolatina derretida'}, {y: 1964, t: 'Big Bang', d: 'Un ruido en la antena'}]}/>;

const Etiqueta: React.FC<{t: string}> = ({t}) => (
  <div style={{position: 'absolute', right: 120, top: 100, fontFamily: F, fontSize: 36, fontWeight: 800, letterSpacing: 4, color: C.bg, background: C.cel, padding: '10px 26px', borderRadius: 999, zIndex: 50}}>{t}</div>
);
const p01 = (f: number, ini: number, dur: number) => Math.min(1, Math.max(0, (f - ini) / dur));

// 1) MATCH CUT: el Sol (círculo ámbar) se encoge y se convierte en el punto de la línea de tiempo
export const TrMatchCut: React.FC = () => {
  const f = useCurrentFrame(), p = EO(p01(f, CORTE - TR / 2, TR));
  const r = interpolate(p, [0, 1], [320, 30]), cx = interpolate(p, [0, 1], [W / 2, 430 + 1700 / 3]), cy = interpolate(p, [0, 1], [570, 722]);
  const swell = Math.sin(Math.PI * p) * 70; // un golpe de escala a mitad
  return <AbsoluteFill style={{background: C.bg}}>
    <Etiqueta t="1 · MATCH CUT"/>
    {f < CORTE ? <A_Escala/> : <B_Tiempo/>}
    {/* tapa el círculo original mientras se mueve el que viaja */}
    {f >= CORTE - TR / 2 && f < CORTE + TR / 2 && <AbsoluteFill style={{background: C.bg, opacity: interpolate(p, [0, 0.5, 1], [0, 0.85, 0])}}/>}
    {f >= CORTE - TR / 2 && f <= CORTE + TR / 2 && <div style={{position: 'absolute', left: cx - r - swell, top: cy - r - swell, width: 2 * (r + swell), height: 2 * (r + swell), borderRadius: '50%', background: `radial-gradient(circle at 35% 35%, #FDE68A, ${C.amb} 55%, #B45309)`, boxShadow: `0 0 120px ${C.amb}88`}}/>}
  </AbsoluteFill>;
};

// 2) WHIP PAN lateral con freno spring (sin rebote) y desenfoque de movimiento
export const TrWhipPan: React.FC = () => {
  const f = useCurrentFrame();
  const p = spring({frame: f - (CORTE - TR / 2), fps: FPS_T, config: {damping: 200}, durationInFrames: TR});
  const x = interpolate(p, [0, 1], [0, -W]), blur = 16 * Math.sin(Math.PI * Math.min(1, p));
  return <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
    <Etiqueta t="2 · WHIP PAN"/>
    <AbsoluteFill style={{transform: `translateX(${x}px) scaleX(${1 + blur / 250})`, filter: `blur(${blur}px)`}}><A_Gancho/></AbsoluteFill>
    <AbsoluteFill style={{transform: `translateX(${x + W}px) scaleX(${1 + blur / 250})`, filter: `blur(${blur}px)`}}><B_Mapa/></AbsoluteFill>
  </AbsoluteFill>;
};

// 3) CORTINA DE DATO: banda ámbar en diagonal que muestra el título del bloque
export const TrCortina: React.FC = () => {
  const f = useCurrentFrame(), p = p01(f, CORTE - TR / 2, TR), pe = Easing.inOut(Easing.cubic)(p);
  const s = 400, bw = 1.6 * W, lead = pe * (W + bw + s), L = lead - bw;
  const banda = (l: number, r: number) => `polygon(${l + s}px 0, ${r + s}px 0, ${r}px ${H}px, ${l}px ${H}px)`;
  const txt = interpolate(p, [0.25, 0.4, 0.6, 0.75], [0, 1, 1, 0]);
  return <AbsoluteFill style={{background: C.bg}}>
    <Etiqueta t="3 · CORTINA DE DATO"/>
    {p < 0.5 ? <A_Escala/> : <B_Tiempo/>}
    {p > 0 && p < 1 && <>
      <AbsoluteFill style={{background: C.bg, clipPath: banda(L - 420, lead - 420)}}/>
      <AbsoluteFill style={{background: C.amb, clipPath: banda(L, lead)}}/>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: txt, fontFamily: F, color: C.bg}}>
        <div style={{fontSize: 330, fontWeight: 800, lineHeight: 1}}>02</div>
        <div style={{fontSize: 96, fontWeight: 800, letterSpacing: 6}}>LA PENICILINA</div>
      </AbsoluteFill>
    </>}
  </AbsoluteFill>;
};

// 4) J-CUT: la voz del bloque B entra 12 frames antes que la imagen
export const TrJCut: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.bg}}>
    <Etiqueta t="4 · J-CUT (con sonido)"/>
    {f < CORTE ? <A_Gancho/> : <B_Mapa/>}
    <Audio src={jcut}/>
    {f >= CORTE - 12 && f < CORTE && <div style={{position: 'absolute', left: 120, bottom: 190, fontFamily: F, fontSize: 40, fontWeight: 600, color: C.cel}}>▶ la voz del siguiente bloque ya suena…</div>}
  </AbsoluteFill>;
};
