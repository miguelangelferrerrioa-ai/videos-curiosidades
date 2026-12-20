// Prueba del avatar (ojo) en sus 3 usos: pregunta clave (cian), giro (ámbar) y transición a través del iris.
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, Easing} from 'remotion';
import {C, W, H, Marco} from './lib/doc';
import {Ojo, OJO_CYAN, OJO_AMBAR} from './lib/ojo';
import {DocTiempo} from './EstiloDoc';

export const OJO_DUR = 240;
const cl = (v: number) => Math.min(1, Math.max(0, v));

const Pregunta: React.FC = () => {
  const f = useCurrentFrame();
  return <Marco kicker="PREGUNTA CLAVE" sub="¿Y si el error *fuera el descubrimiento?*" progreso={0.3}>
    <div style={{position: 'absolute', left: 120, top: 330, width: 1150, fontSize: 120, fontWeight: 800, lineHeight: 1.05, opacity: cl((f - 6) / 10)}}>¿Casualidad…<br/>o <span style={{color: OJO_CYAN}}>algo más</span>?</div>
    <div style={{position: 'absolute', left: 1420, top: 170}}><Ojo f={f} size={1000} color={OJO_CYAN} entra={4} sale={64} parpadeos={[36]}/></div>
  </Marco>;
};

const Giro: React.FC = () => {
  const f = useCurrentFrame(), flash = Math.max(0, 1 - Math.abs(f - 8) / 5);
  return <Marco kicker="GIRO" sub="Pero lo peor *vino después*" progreso={0.4}>
    <div style={{position: 'absolute', left: W / 2 - 620, top: 70, transform: `scale(${1 + 0.06 * flash})`}}><Ojo f={f} size={1240} color={OJO_AMBAR} entra={2} sale={64} parpadeos={[30]} vel={3.2} brillo={1.4}/></div>
    <AbsoluteFill style={{background: OJO_AMBAR, opacity: flash * 0.25, mixBlendMode: 'screen'}}/>
  </Marco>;
};

const Transicion: React.FC = () => {
  const f = useCurrentFrame();
  const z = Easing.in(Easing.cubic)(cl((f - 26) / 20));           // la cámara entra en el iris
  const S = 1100, sc = interpolate(z, [0, 1], [1, 14]);
  const rev = Easing.out(Easing.cubic)(cl((f - 42) / 12));        // la escena siguiente nace del centro de la espiral
  return <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: W / 2 - S / 2, top: H / 2 - S / 2, transform: `scale(${sc})`, transformOrigin: `${548 / 1092 * 100}% ${545 / 1092 * 100}%`}}>
      <Ojo f={f} size={S} color={OJO_CYAN} entra={3} parpadeos={[18]} vel={2 + 10 * z}/>
    </div>
    {f >= 42 && <AbsoluteFill style={{clipPath: `circle(${rev * 110}% at 50% 50%)`}}><Sequence from={42}><DocTiempo/></Sequence></AbsoluteFill>}
  </AbsoluteFill>;
};

export const OjoReel: React.FC = () => (
  <AbsoluteFill style={{background: C.bg}}>
    <Sequence durationInFrames={72}><Pregunta/></Sequence>
    <Sequence from={72} durationInFrames={72}><Giro/></Sequence>
    <Sequence from={144}><Transicion/></Sequence>
  </AbsoluteFill>
);
