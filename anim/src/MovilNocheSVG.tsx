// Vídeo 11 "¿Qué pasa si miras el móvil antes de dormir?" — SVG en línea. Fotograma 0 lleno (inT none).
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import D from './movilnoche.json';
import {Shot, Motes, Grain, Vignette, useMs, useSpring, EASE, SPRING, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {Defs, PAL, Cerebro, FondoAbstracto} from './vec/arte';
import {Dormitorio, EnCama, Melatonina, Rayos, Hipnograma, Notis, Reloj, MovilNoche} from './vec/noche';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => 1000 * (F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a);
const ini = (i: number) => (i === 0 ? 0 : (F[i].a - 0.12) * 1000), fin = (i: number) => (i < F.length - 1 ? (F[i + 1].a - 0.12) * 1000 : D.total * 1000);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const FONT = '"Inter Display", Inter, sans-serif';

const Pop: React.FC<{at: number; x: number; y: number; heavy?: boolean; from?: 'pop' | 'up' | 'right' | 'left'; children: React.ReactNode}> = ({at, x, y, heavy, from = 'pop', children}) => {
  const p = useSpring(at, heavy ? SPRING.pesado : SPRING.elastico);
  const tr = from === 'up' ? `translate(0 ${(1 - p) * 800})` : from === 'right' ? `translate(${(1 - p) * 900} 0)` : from === 'left' ? `translate(${(p - 1) * 900} 0)` : `translate(${x} ${y}) scale(${p}) translate(${-x} ${-y})`;
  return <g transform={tr} opacity={Math.min(1, p * 1.5)}>{children}</g>;
};
const Lienzo: React.FC<{a: number; b: number; dir?: number; zoom?: number; children: React.ReactNode}> = ({a, b, dir = 1, zoom = 0.07, children}) => {
  const ms = useMs(), k = interpolate(ms, [a, b], [0, 1], {...cl, easing: EASE.inOut});
  return <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `scale(${1 + zoom * k}) translateX(${dir * 20 * k}px)`}}><Defs />{children}</svg>;
};
const Tag: React.FC<{text: string; x: number; y: number; at: number; color?: string; size?: number}> = ({text, x, y, at, color = PAL.amar, size = 50}) => {
  const p = useSpring(at, SPRING.elastico);
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * p})`, opacity: Math.min(1, p * 1.5), background: 'rgba(20,16,58,.55)',
    borderRadius: 999, padding: '10px 28px', fontFamily: FONT, fontWeight: 800, fontSize: size, color, boxShadow: `0 8px 30px rgba(0,0,0,.35), inset 0 0 0 2px ${color}55`, whiteSpace: 'nowrap'}}>{text}</div>;
};
const Big: React.FC<{text: string; at: number; y: number; color?: string; size?: number}> = ({text, at, y, color = PAL.amar, size = 150}) => {
  const p = useSpring(at, SPRING.elastico);
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color, transform: `scale(${0.9 + 0.1 * p})`,
    opacity: Math.min(1, p * 1.4), textShadow: '0 10px 40px rgba(0,0,0,.5)'}}>{text}</div>;
};

export const MovilNocheSVG: React.FC = () => {
  const ms = useMs();
  return <AbsoluteFill style={{background: PAL.noche0}}>
    {/* 0 gancho: alguien en la cama con el móvil, desde el fotograma 0 */}
    <Shot startMs={0} endMs={fin(0)} inT="none" punchMs={[kw(0, 'ahora')]}>
      <Lienzo a={0} b={fin(0)} zoom={0.12}><Dormitorio t={ms} luz={1} /><EnCama t={ms} luz={1} /></Lienzo>
    </Shot>
    {/* 1 melatonina */}
    <Shot startMs={ini(1)} endMs={fin(1)} punchMs={[kw(1, 'melatonina')]}>
      <Lienzo a={ini(1)} b={fin(1)}><FondoAbstracto t={ms} acento="#B9AEE8" />
        <Pop at={ini(1)} x={540} y={1250} heavy><Cerebro x={540} y={1250} s={1.5} brillo={0.4} t={ms} /></Pop>
        <Melatonina t={ms} x={540} y={1050} />
      </Lienzo>
      <Tag text="🌙 melatonina" x={540} y={1650} at={kw(1, 'melatonina')} color="#B9AEE8" />
    </Shot>
    {/* 2 luz azul = es de día */}
    <Shot startMs={ini(2)} endMs={fin(2)} punchMs={[kw(2, 'dia')]}>
      <Lienzo a={ini(2)} b={fin(2)} dir={-1}><FondoAbstracto t={ms} acento="#6C8BFF" />
        <Rayos t={ms} x={540} y={1650} k={interpolate(ms, [kw(2, 'azul') - 200, kw(2, 'azul') + 300], [0, 1], cl)} />
        <Pop at={ini(2)} x={540} y={1700} from="up"><MovilNoche t={ms} x={540} y={1650} brillo={1} luna={0} /></Pop>
        <g opacity={interpolate(ms, [kw(2, 'dia') - 200, kw(2, 'dia') + 200], [0, 1], cl)}><circle cx={540} cy={700} r={150} fill="#FFB534" /><circle cx={540} cy={700} r={210} fill="#FFB534" opacity={0.25} filter="url(#blur18)" /></g>
      </Lienzo>
      <Tag text="☀️ ¿es de día?" x={540} y={950} at={kw(2, 'dia')} />
    </Shot>
    {/* 3 frena la melatonina */}
    <Shot startMs={ini(3)} endMs={fin(3)} punchMs={[kw(3, 'retrasa')]}>
      <Lienzo a={ini(3)} b={fin(3)}><FondoAbstracto t={ms} acento="#6C8BFF" />
        <Cerebro x={540} y={1250} s={1.5} brillo={0.1} t={ms} />
        <Melatonina t={ms} x={540} y={1050} freno={interpolate(ms, [kw(3, 'frena') - 200, kw(3, 'frena') + 500], [0, 1], cl)} />
        <Reloj t={ms} x={860} y={700} r={120} vel={0.3} />
      </Lienzo>
      <Tag text="⏳ sueño retrasado" x={540} y={1650} at={kw(3, 'retrasa')} color={PAL.rosa} />
    </Shot>
    {/* 4 experimento de Harvard: pantalla vs libro */}
    <Shot startMs={ini(4)} endMs={fin(4)} punchMs={[kw(4, 'harvard')]}>
      <Lienzo a={ini(4)} b={fin(4)}><FondoAbstracto t={ms} acento={PAL.amar} />
        <Pop at={kw(4, 'pantalla') - 200} x={540} y={1250}><MovilNoche t={ms} x={540} y={1250} brillo={0.9} luna={0} /></Pop>
        <Reloj t={ms} x={860} y={1650} r={110} vel={2} />
      </Lienzo>
      <Tag text="🎓 Harvard, 2015" x={540} y={620} at={kw(4, 'harvard')} />
      <Tag text="⏱️ +tiempo para dormirse" x={420} y={1680} at={kw(4, 'tardaron')} color={PAL.rosa} size={40} />
    </Shot>
    {/* 5 menos REM, más cansados */}
    <Shot startMs={ini(5)} endMs={fin(5)} punchMs={[kw(5, 'cansados')]}>
      <Lienzo a={ini(5)} b={fin(5)} dir={-1}><FondoAbstracto t={ms} acento={PAL.rosa} />
        <Hipnograma k={interpolate(ms, [ini(5), ini(5) + 1200], [0, 1], cl)} rem={interpolate(ms, [kw(5, 'rem'), kw(5, 'rem') + 800], [1, 0.45], {...cl, easing: EASE.inOut})} />
      </Lienzo>
      <Tag text="😩 más cansados" x={540} y={1650} at={kw(5, 'cansados')} color={PAL.rosa} />
    </Shot>
    {/* 6 lo peor es lo que ves */}
    <Shot startMs={ini(6)} endMs={fin(6)} punchMs={[kw(6, 'ves')]}>
      <Lienzo a={ini(6)} b={fin(6)} zoom={0.2}><Dormitorio t={ms} luz={1} /><EnCama t={ms} luz={1} /></Lienzo>
      <Big text="👀" at={kw(6, 'ves')} y={520} size={200} />
    </Shot>
    {/* 7 notificaciones: alerta */}
    <Shot startMs={ini(7)} endMs={fin(7)} punchMs={[kw(7, 'alerta')]}>
      <Lienzo a={ini(7)} b={fin(7)}><FondoAbstracto t={ms} acento="#FF8A3D" /><Notis t={ms} n={interpolate(ms, [kw(7, 'video'), kw(7, 'alerta')], [0.2, 6], cl)} /></Lienzo>
      <Tag text="🚨 cerebro en alerta" x={540} y={1650} at={kw(7, 'alerta')} color="#FF8A3D" />
    </Shot>
    {/* 8 un vídeo más = una hora más */}
    <Shot startMs={ini(8)} endMs={fin(8)} punchMs={[kw(8, 'hora')]}>
      <Lienzo a={ini(8)} b={fin(8)}><FondoAbstracto t={ms} acento={PAL.rosa} /><Pop at={ini(8)} x={540} y={1150} heavy><Reloj t={ms} x={540} y={1150} r={300} vel={interpolate(ms, [ini(8), fin(8)], [1, 12], cl)} /></Pop></Lienzo>
      <Big text="+1 h" at={kw(8, 'hora')} y={1550} color={PAL.rosa} size={140} />
    </Shot>
    {/* 9 procrastinación de venganza */}
    <Shot startMs={ini(9)} endMs={fin(9)} punchMs={[kw(9, 'venganza')]}>
      <Lienzo a={ini(9)} b={fin(9)} dir={-1}><Dormitorio t={ms} luz={1} /><EnCama t={ms} luz={1} /><Reloj t={ms} x={860} y={700} r={100} vel={3} /></Lienzo>
      <Tag text="😈 venganza a la hora de dormir" x={540} y={620} at={kw(9, 'venganza')} size={40} />
      <Big text="02:47" at={kw(9, 'robas')} y={820} color="#E3DEFF" size={110} />
    </Shot>
    {/* 10 el cerebro se limpia mientras duermes */}
    <Shot startMs={ini(10)} endMs={fin(10)} punchMs={[kw(10, 'limpia')]}>
      <Lienzo a={ini(10)} b={fin(10)}><FondoAbstracto t={ms} acento={PAL.verde} />
        <Pop at={ini(10)} x={540} y={1200} heavy><Cerebro x={540} y={1200} s={1.6} brillo={interpolate(ms, [kw(10, 'limpia'), kw(10, 'aprendido')], [0.2, 1], cl)} t={ms} /></Pop>
        <path d={`M0 ${1700 - interpolate(ms, [kw(10, 'limpia'), kw(10, 'limpia') + 900, kw(10, 'menos') - 200, fin(10)], [0, 420, 420, 120], cl)} Q540 ${1640 - interpolate(ms, [kw(10, 'limpia'), kw(10, 'limpia') + 900], [0, 420], cl) + Math.sin(ms / 300) * 20} 1080 ${1700 - interpolate(ms, [kw(10, 'limpia'), kw(10, 'limpia') + 900, kw(10, 'menos') - 200, fin(10)], [0, 420, 420, 120], cl)} L1080 1920 L0 1920Z`} fill="#6EE7B7" opacity={0.35} />
      </Lienzo><Motes color={PAL.verde} seed={8} />
      <Tag text="🧹 limpia y guarda recuerdos" x={540} y={660} at={kw(10, 'limpia')} color={PAL.verde} size={42} />
    </Shot>
    {/* 11 el truco: media hora antes, brillo bajo, modo noche */}
    <Shot startMs={ini(11)} endMs={fin(11)} punchMs={[kw(11, 'media')]}>
      <Lienzo a={ini(11)} b={fin(11)}><FondoAbstracto t={ms} acento={PAL.verde} />
        <Pop at={ini(11)} x={540} y={1250} from="up" heavy><MovilNoche t={ms} x={540} y={1200} brillo={interpolate(ms, [kw(11, 'brillo') - 200, kw(11, 'brillo') + 700], [1, 0.25], cl)} luna={interpolate(ms, [kw(11, 'noche') - 200, kw(11, 'noche') + 300], [0, 1], cl)} /></Pop>
      </Lienzo>
      <Big text="30 min" at={kw(11, 'media')} y={460} color={PAL.verde} size={130} />
    </Shot>
    {/* 12 si estás en la cama… a dormir */}
    <Shot startMs={ini(12)} endMs={fin(12)} inT="fade" punchMs={[kw(12, 'cama')]}>
      <Lienzo a={ini(12)} b={fin(12)} zoom={0.12}><Dormitorio t={ms} luz={interpolate(ms, [kw(12, 'sabes'), fin(12)], [1, 0], cl)} />
        <EnCama t={ms} luz={interpolate(ms, [kw(12, 'sabes'), fin(12)], [1, 0], cl)} ojos={interpolate(ms, [kw(12, 'toca') - 200, kw(12, 'toca') + 400], [0, 1], cl)} movil={ms < kw(12, 'toca')} />
      </Lienzo>
      <Big text="😴" at={kw(12, 'toca')} y={560} size={200} />
    </Shot>
    {/* 13 cierre en bucle con el gancho */}
    <Shot startMs={ini(13)} endMs={D.total * 1000 + 500} inT="fade" punchMs={[kw(13, 'hora')]}>
      <Lienzo a={ini(13)} b={D.total * 1000} zoom={0.12}><Dormitorio t={ms} luz={1} /><EnCama t={ms} luz={1} /></Lienzo>
      <Tag text="Dímelo abajo 👇" x={540} y={1760} at={kw(13, 'dimelo')} />
    </Shot>
    <Vignette />
    <Captions frases={F as any} />
    <Grain amount={0.05} />
  </AbsoluteFill>;
};
