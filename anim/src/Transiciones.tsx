// Transiciones del estilo documental (24 fps, 2560x1440) y un clip seguido con las 4 escenas. Guía: canal/estilo_largos.md
import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, spring, useCurrentFrame, Easing} from 'remotion';
import {C, F, FT, KT, W, H, DUR, EO, camEscala, TIEMPO_X0, TIEMPO_X1, TIEMPO_T0, TIEMPO_PASO} from './lib/doc';
import {DocGancho, DocEscala, DocMapa, DocTiempo} from './EstiloDoc';
import jcut from './trans/jcut.wav';

export const FPS_T = 24, DUR_T = 84, CORTE = 42, TR = 10;
const cl = (v: number) => Math.min(1, Math.max(0, v));

const Etiqueta: React.FC<{t: string}> = ({t}) => (
  <div style={{position: 'absolute', right: 120, top: 100, fontFamily: F, fontSize: 36, fontWeight: 800, letterSpacing: 4, color: C.bg, background: C.cel, padding: '10px 26px', borderRadius: 999, zIndex: 50}}>{t}</div>
);

/* ---------- Capas de transición reutilizables (reciben el frame global y el frame del corte) ---------- */

/** Match cut: el Sol de la escena de escala (centro 1280,570 r=320 bajo la cámara de A) vuela hasta el 2.º punto de la línea de tiempo. */
const MatchSolANodo: React.FC<{f: number; corte: number; fA: number}> = ({f, corte, fA}) => {
  const ini = corte - TR / 2, fin = corte + TIEMPO_T0 + TIEMPO_PASO; // se queda en el nodo hasta que el nodo de B aparece
  if (f < ini || f >= fin) return null;
  const p = EO(cl((f - ini) / TR)), cam = camEscala(fA);
  const r0 = 320 * cam, x0 = W / 2, y0 = H / 2 + (570 - H / 2) * cam;
  const xn = TIEMPO_X0 + (TIEMPO_X1 - TIEMPO_X0) / 3, yn = 722;
  const r = interpolate(p, [0, 1], [r0, 30]) + Math.sin(Math.PI * p) * 70;
  const x = interpolate(p, [0, 1], [x0, xn]), y = interpolate(p, [0, 1], [y0, yn]) - Math.sin(Math.PI * p) * 120; // arco
  return <>
    {f < corte && <AbsoluteFill style={{background: C.bg, opacity: interpolate(p, [0, 0.25], [0, 1], {extrapolateRight: 'clamp'})}}/>}
    <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: '50%', background: `radial-gradient(circle at 35% 35%, #FDE68A, ${C.amb} 55%, #B45309)`, boxShadow: `0 0 ${120 * (1 - p) + 30}px ${C.amb}`}}/>
  </>;
};

/** Cortina de dato: banda ámbar en diagonal (y estela oscura) con número y título del bloque. */
const Cortina: React.FC<{f: number; corte: number; num: string; titulo: string}> = ({f, corte, num, titulo}) => {
  const p = cl((f - (corte - 6)) / 12);
  if (p <= 0 || p >= 1) return null;
  const pe = Easing.inOut(Easing.cubic)(p), s = 400, bw = 1.6 * W, lead = pe * (W + bw + s), L = lead - bw;
  const banda = (l: number, r: number) => `polygon(${l + s}px 0, ${r + s}px 0, ${r}px ${H}px, ${l}px ${H}px)`;
  const txt = interpolate(p, [0.25, 0.4, 0.6, 0.75], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <>
    <AbsoluteFill style={{background: C.cel, clipPath: banda(L - 520, lead - 520)}}/>
    <AbsoluteFill style={{background: C.bg, clipPath: banda(L - 300, lead - 300)}}/>
    <AbsoluteFill style={{background: C.amb, clipPath: banda(L, lead)}}/>
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: txt, fontFamily: FT, color: C.bg, letterSpacing: KT > 1 ? 6 : 0, fontWeight: KT > 1 ? 400 : 800, transform: `translateX(${(0.5 - p) * 260}px)`}}>
      <div style={{fontSize: 330 * KT, lineHeight: 0.95}}>{num}</div>
      <div style={{fontSize: 96 * KT}}>{titulo}</div>
    </AbsoluteFill>
  </>;
};

/** Whip pan: A sale por la izquierda y B entra con freno spring (sin rebote) y desenfoque leve. */
const whip = (f: number, corte: number) => {
  const p = spring({frame: f - (corte - TR / 2), fps: FPS_T, config: {damping: 200}, durationInFrames: TR});
  return {x: interpolate(p, [0, 1], [0, -W]), blur: 16 * Math.sin(Math.PI * Math.min(1, p))};
};
const Panel: React.FC<{x: number; blur: number; children: React.ReactNode}> = ({x, blur, children}) => (
  <AbsoluteFill style={{transform: `translateX(${x}px) scaleX(${1 + blur / 250})`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined}}>{children}</AbsoluteFill>
);

/* ---------- Clips sueltos (3,5 s) ---------- */
export const TrMatchCut: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.bg}}>
    {f < CORTE ? <Sequence from={-(DUR - CORTE)}><DocEscala/></Sequence> : <Sequence from={CORTE}><DocTiempo/></Sequence>}
    <MatchSolANodo f={f} corte={CORTE} fA={f + DUR - CORTE}/>
    <Etiqueta t="1 · MATCH CUT"/>
  </AbsoluteFill>;
};
export const TrWhipPan: React.FC = () => {
  const f = useCurrentFrame(), {x, blur} = whip(f, CORTE);
  return <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
    <Panel x={x} blur={blur}><Sequence from={-30}><DocGancho/></Sequence></Panel>
    <Panel x={x + W} blur={blur}><Sequence from={CORTE - TR / 2}><DocMapa/></Sequence></Panel>
    <Etiqueta t="2 · WHIP PAN"/>
  </AbsoluteFill>;
};
export const TrCortina: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.bg}}>
    {f < CORTE ? <Sequence from={-30}><DocEscala/></Sequence> : <Sequence from={CORTE}><DocTiempo/></Sequence>}
    <Cortina f={f} corte={CORTE} num="02" titulo="LA PENICILINA"/>
    <Etiqueta t="3 · CORTINA DE DATO"/>
  </AbsoluteFill>;
};
export const TrJCut: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.bg}}>
    {f < CORTE ? <Sequence from={-20}><DocGancho/></Sequence> : <Sequence from={CORTE}><DocMapa/></Sequence>}
    <Audio src={jcut}/>
    <Etiqueta t="4 · J-CUT (con sonido)"/>
  </AbsoluteFill>;
};

/* ---------- Clip seguido: Gancho → cortina → Escala → match cut → Tiempo → whip pan → Mapa ---------- */
export const REEL = 4 * DUR;
export const DocReel: React.FC = () => {
  const f = useCurrentFrame(), c1 = DUR, c2 = 2 * DUR, c3 = 3 * DUR, {x, blur} = whip(f, c3);
  return <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
    {f < c1 && <DocGancho/>}
    {f >= c1 && f < c2 && <Sequence from={c1}><DocEscala/></Sequence>}
    {f >= c2 && f < c3 + TR && <Panel x={f >= c3 - TR / 2 ? x : 0} blur={f >= c3 - TR / 2 ? blur : 0}><Sequence from={c2}><DocTiempo/></Sequence></Panel>}
    {f >= c3 - TR / 2 && <Panel x={x + W} blur={blur}><Sequence from={c3 - TR / 2}><DocMapa/></Sequence></Panel>}
    <Cortina f={f} corte={c1} num="02" titulo="ESCALA"/>
    <MatchSolANodo f={f} corte={c2} fA={f - c1}/>
  </AbsoluteFill>;
};
