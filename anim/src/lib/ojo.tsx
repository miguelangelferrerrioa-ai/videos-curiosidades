// Avatar del canal: el ojo metálico con iris en espiral (foto de perfil, capas en src/ojo/).
// Uso puntual (2–4 s) en micro-ganchos, preguntas clave y transiciones. Guía: canal/estilo_largos.md
import React from 'react';
import {Img, spring, interpolate} from 'remotion';
import perfil from '../ojo/perfil.png';
import iris from '../ojo/iris.png';
import nucleo from '../ojo/nucleo.png';

export const OJO_CYAN = '#38BDF8', OJO_AMBAR = '#F59E0B';
const FPS = 24;
// Centro del iris en la foto (1092 px): 548,545 · radios 232 (anillo) y 128 (espiral) + 10 de margen.
const IX = 548 / 1092, IY = 545 / 1092, RI = 242 / 1092, RN = 138 / 1092;

/** Ritmo simulado de la voz (sílabas). En un vídeo real se puede cambiar por la envolvente del audio. */
export const ritmoVoz = (f: number) => 0.5 + 0.5 * Math.abs(Math.sin(f * 0.55) * Math.sin(f * 0.13 + 1));
/** Ángulo acumulado: gira más deprisa cuando "habla" más fuerte. */
const angulo = (f: number, vel: number) => {let a = 0; for (let k = 0; k < Math.max(0, f); k++) a += vel * (0.5 + ritmoVoz(k)); return a;};

/**
 * f: frame local · size: ancho en px · color: brillo (cian = dato/ciencia, ámbar = giro/sorpresa)
 * entra/sale: frames en que se abre y se cierra · parpadeos: frames de parpadeo (5 frames cada uno) · vel: grados/frame
 */
export const Ojo: React.FC<{f: number; size: number; color?: string; entra?: number; sale?: number; parpadeos?: number[]; vel?: number; brillo?: number}> = ({f, size: S, color = OJO_CYAN, entra = 0, sale = 1e9, parpadeos = [], vel = 1.6, brillo = 1}) => {
  const abre = spring({frame: f - entra, fps: FPS, config: {damping: 200}, durationInFrames: 8});
  const cierra = f >= sale ? 1 - spring({frame: f - sale, fps: FPS, config: {damping: 200}, durationInFrames: 6}) : 1;
  const pp = parpadeos.reduce((m, b) => {const t = (f - b) / 5; return t >= 0 && t <= 1 ? Math.min(m, Math.abs(1 - 2 * t)) : m;}, 1);
  const o = Math.max(0.02, abre * cierra * pp);
  const L = 0.03 * S, R = 0.97 * S, c = 0.5 * S, h = 0.35 * S;
  const clip = `path("M ${L} ${c} Q ${c} ${c - 2 * o * h} ${R} ${c} Q ${c} ${c + 2 * o * h} ${L} ${c} Z")`;
  const env = ritmoVoz(f), g = brillo * (0.35 + 0.45 * env) * o;
  const ang = angulo(f - entra, vel);
  const di = 2 * RI * S, dn = 2 * RN * S;
  return (
    <div style={{position: 'relative', width: S, height: S}}>
      <div style={{position: 'absolute', inset: 0, clipPath: clip, filter: `drop-shadow(0 0 ${30 + 40 * g}px ${color}88)`}}>
        <Img src={perfil} style={{position: 'absolute', inset: 0, width: S, height: S}}/>
        <Img src={iris} style={{position: 'absolute', left: IX * S - di / 2, top: IY * S - di / 2, width: di, height: di, transform: `rotate(${ang * 0.35}deg)`}}/>
        <Img src={nucleo} style={{position: 'absolute', left: IX * S - dn / 2, top: IY * S - dn / 2, width: dn, height: dn, transform: `rotate(${ang}deg) scale(${1 + 0.04 * env})`}}/>
        <div style={{position: 'absolute', left: IX * S - di / 2, top: IY * S - di / 2, width: di, height: di, borderRadius: '50%', background: `radial-gradient(circle, ${color} 0%, ${color}66 25%, transparent 62%)`, mixBlendMode: 'screen', opacity: g}}/>
      </div>
      {/* línea de luz cuando el ojo está cerrado */}
      <div style={{position: 'absolute', left: L, width: R - L, top: c - 3, height: 6, borderRadius: 3, background: color, boxShadow: `0 0 30px ${color}, 0 0 60px ${color}`, opacity: interpolate(o, [0.02, 0.25], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) * (f >= entra - 4 ? 1 : 0), transform: `scaleX(${interpolate(f, [entra - 4, entra], [0.2, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})})`}}/>
    </div>
  );
};
