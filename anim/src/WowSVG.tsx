// Vídeo 15 "La señal Wow!" — SVG en línea, misterio/ciencia, paleta azul noche + cian + rojo. Fotograma 0 lleno (el papel
// con «Wow!» ya en pantalla) y cierre en bucle: el último plano vuelve a ese mismo papel.
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import '@fontsource/caveat/700.css';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import D from './wow.json';
import {Shot, Grain, Vignette, useMs, useSpring, EASE, SPRING, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {Persona} from './vec/arte';
import {C, DefsWow, Cielo, Fondo, FondoId, Papel, BigEar, Grafica, Dial, Atomo, Espectro, Sagitario, Antena, NubeMagnetar, Tierra, Glow} from './vec/wow';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => 1000 * (F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a);
const ini = (i: number) => (i === 0 ? 0 : (F[i].a - 0.12) * 1000), fin = (i: number) => (i < F.length - 1 ? (F[i + 1].a - 0.12) * 1000 : D.total * 1000);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const FONT = 'Montserrat, sans-serif';

// fondo temático en capa propia con Ken Burns lento (zoom 4→12 % y deriva en diagonal, contrario al primer plano = paralaje)
const Lienzo: React.FC<{a: number; b: number; dir?: number; zoom?: number; fondo: FondoId; children: React.ReactNode}> = ({a, b, dir = 1, zoom = 0.08, fondo, children}) => {
  const ms = useMs(), k = interpolate(ms, [a, b], [0, 1], {...cl, easing: EASE.inOut}), kl = interpolate(ms, [a - 400, b + 400], [0, 1], cl);
  return <>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `scale(${1.04 + 0.08 * kl}) translate(${-dir * 30 * kl}px, ${-20 * kl}px)`}}><DefsWow /><Fondo id={fondo} t={ms} /></svg>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `scale(${1 + zoom * k}) translateX(${dir * 18 * k}px)`}}><DefsWow />{children}</svg>
  </>;
};
const Big: React.FC<{text: string; at: number; y: number; color?: string; size?: number; sub?: string}> = ({text, at, y, color = C.cian, size = 150, sub}) => {
  const p = useSpring(at, SPRING.elastico);
  if (useMs() < at - 50) return null;
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color, letterSpacing: -2,
    transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 1.4), textShadow: `0 0 40px ${color}88, 0 10px 30px rgba(0,0,0,.6)`}}>{text}
    {sub && <div style={{fontSize: 44, fontWeight: 800, color: '#E8F1FF', letterSpacing: 6, textShadow: '0 6px 20px rgba(0,0,0,.7)'}}>{sub}</div>}</div>;
};
const Tag: React.FC<{text: string; x: number; y: number; at: number; color?: string; size?: number}> = ({text, x, y, at, color = C.cian, size = 46}) => {
  const p = useSpring(at, SPRING.elastico);
  if (useMs() < at - 50) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * p})`, opacity: Math.min(1, p * 1.5), background: 'rgba(5,10,26,.6)',
    borderRadius: 999, padding: '10px 28px', fontFamily: FONT, fontWeight: 800, fontSize: size, color, boxShadow: `0 8px 30px rgba(0,0,0,.4), inset 0 0 0 2px ${color}66`, whiteSpace: 'nowrap'}}>{text}</div>;
};
// destello blanco breve en golpes
const Flash: React.FC<{at: number; o?: number}> = ({at, o = 0.5}) => {
  const ms = useMs(), k = interpolate(ms, [at - 40, at, at + 260], [0, o, 0], cl);
  return k > 0 ? <AbsoluteFill style={{background: '#DFFBFF', opacity: k, mixBlendMode: 'screen'}} /> : null;
};

export const WowSVG: React.FC = () => {
  const ms = useMs();
  const s0 = kw(0, 'señal') - 120, s3 = kw(3, 'rodea') - 150, s4 = kw(4, 'hidrogeno') - 150, s6 = kw(6, 'buscaron') - 120, s8 = kw(8, 'porque') - 120;
  return <AbsoluteFill style={{background: C.n0}}>
    {/* 0a gancho: el papel con «Wow!» ya lleno en el fotograma 0 */}
    <Shot startMs={0} endMs={s0} inT="none" outT="zoomThrough">
      <Lienzo a={0} b={s0} zoom={0.12} fondo="escritorio"><Papel x={540} y={1120} s={0.95} k={1} w={1} t={ms} /></Lienzo>
      <Big text="1977" at={kw(0, '1977')} y={1560} color={C.rojo} size={130} />
    </Shot>
    {/* 0b la Tierra recibe la señal */}
    <Shot startMs={s0} endMs={fin(0)} inT="zoomThrough" punchMs={[kw(0, 'nadie')]}>
      <Lienzo a={s0} b={fin(0)} zoom={0.1} fondo="espacio"><Tierra x={540} y={1150} r={300} t={ms} onda={interpolate(ms, [s0, s0 + 400], [0, 1], cl)} /></Lienzo>
      <Big text="?" at={kw(0, 'nadie')} y={1520} color={C.rojo} size={170} />
    </Shot>
    {/* 1 Big Ear, Ohio, 15 de agosto */}
    <Shot startMs={ini(1)} endMs={fin(1)} punchMs={[kw(1, 'gigante')]}>
      <Lienzo a={ini(1)} b={fin(1)} zoom={0.14} fondo="campo"><BigEar t={ms} y={1260} s={interpolate(ms, [ini(1), fin(1)], [0.95, 1.08], cl)} onda={interpolate(ms, [kw(1, 'escucha'), kw(1, 'escucha') + 500], [0, 1], cl)} /></Lienzo>
      <Tag text="15 · AGO · 1977" x={540} y={700} at={kw(1, '15')} color="#E8F1FF" />
      <Tag text="Ohio, EE. UU." x={540} y={790} at={kw(1, 'ohio')} color={C.cian} size={40} />
      <Big text="BIG EAR" at={kw(1, 'big')} y={1600} color={C.cian} size={110} sub="RADIOTELESCOPIO" />
    </Shot>
    {/* 2 72 segundos, 30 veces más fuerte */}
    <Shot startMs={ini(2)} endMs={fin(2)} punchMs={[kw(2, '30')]}>
      <Lienzo a={ini(2)} b={fin(2)} zoom={0.06} dir={-1} fondo="control">
        <Grafica t={ms} k={interpolate(ms, [ini(2) + 200, fin(2) - 300], [0.15, 1], {...cl, easing: EASE.inOut})} />
      </Lienzo>
      <Big text={`${Math.round(interpolate(ms, [kw(2, '72'), kw(2, '72') + 900], [0, 72], cl))} s`} at={kw(2, '72')} y={1440} color="#E8F1FF" size={130} />
      <Big text="×30" at={kw(2, '30')} y={560} color={C.cian} size={190} />
      <Flash at={kw(2, '30')} o={0.35} />
    </Shot>
    {/* 3a Jerry Ehman revisa el papel */}
    <Shot startMs={ini(3)} endMs={s3} outT="fade">
      <Lienzo a={ini(3)} b={s3} zoom={0.1} fondo="pared">
        <Persona x={540} y={1160} s={1.35} gafas sentado ropa="#7A5236" piel={0} peinado={2} pelo="#3A2416" />
        <Papel x={540} y={1650} s={0.6} k={0} w={0} t={ms} />
      </Lienzo>
      <Tag text="Jerry Ehman" x={540} y={760} at={kw(3, 'jerry')} color="#FFD9A0" size={50} />
    </Shot>
    {/* 3b lo rodea en rojo y escribe Wow! */}
    <Shot startMs={s3} endMs={fin(3)} inT="fade" punchMs={[kw(3, 'wow')]}>
      <Lienzo a={s3} b={fin(3)} zoom={0.16} fondo="escritorio">
        <Papel x={540} y={1120} s={1.05} t={ms} k={interpolate(ms, [kw(3, 'rodea'), kw(3, 'rojo') + 500], [0, 1], {...cl, easing: EASE.inOut})}
          w={interpolate(ms, [kw(3, 'wow') - 100, kw(3, 'wow') + 200], [0, 1], cl)} />
      </Lienzo>
      <Flash at={kw(3, 'wow')} o={0.3} />
    </Shot>
    {/* 4a la frecuencia: dial a 1.420 */}
    <Shot startMs={ini(4)} endMs={s4} punchMs={[kw(4, '1.420')]}>
      <Lienzo a={ini(4)} b={s4} zoom={0.1} fondo="radio">
        <Dial t={ms} f={interpolate(ms, [kw(4, 'frecuencia') - 300, kw(4, '1.420')], [1385, 1420], {...cl, easing: EASE.out}) + Math.sin(ms / 90) * interpolate(ms, [kw(4, '1.420') - 200, kw(4, '1.420')], [0.6, 0], cl)} />
      </Lienzo>
      <Big text="1.420 MHz" at={kw(4, '1.420')} y={1240} color={C.rojo} size={140} />
    </Shot>
    {/* 4b el hidrógeno */}
    <Shot startMs={s4} endMs={fin(4)} punchMs={[kw(4, 'universo')]}>
      <Lienzo a={s4} b={fin(4)} zoom={0.12} dir={-1} fondo="particulas"><Atomo x={540} y={1060} t={ms} s={1.2} /></Lienzo>
      <Big text="H" at={kw(4, 'hidrogeno')} y={1500} color={C.cian} size={160} sub="HIDRÓGENO" />
    </Shot>
    {/* 5 frecuencia prohibida */}
    <Shot startMs={ini(5)} endMs={fin(5)} punchMs={[kw(5, 'prohibido')]}>
      <Lienzo a={ini(5)} b={fin(5)} zoom={0.1} fondo="alarma">
        <Espectro t={ms} cierre={interpolate(ms, [kw(5, 'prohibido') - 150, kw(5, 'prohibido') + 250], [0, 1], {...cl, easing: EASE.back})} />
      </Lienzo>
      <Big text="PROHIBIDO EMITIR" at={kw(5, 'prohibido')} y={1460} color={C.rojo} size={80} />
      <Flash at={kw(5, 'prohibido')} o={0.25} />
    </Shot>
    {/* 6a venía de Sagitario */}
    <Shot startMs={ini(6)} endMs={s6}>
      <Lienzo a={ini(6)} b={s6} zoom={0.16} fondo="galaxia"><Sagitario t={ms} k={interpolate(ms, [ini(6), kw(6, 'sagitario') + 600], [0, 1], cl)} punto={interpolate(ms, [kw(6, 'sagitario'), kw(6, 'sagitario') + 300], [0, 1], cl)} /></Lienzo>
      <Tag text="SAGITARIO" x={540} y={1400} at={kw(6, 'sagitario')} color={C.cian} size={54} />
    </Shot>
    {/* 6b la buscaron decenas de veces: nunca regresó */}
    <Shot startMs={s6} endMs={fin(6)} punchMs={[kw(6, 'nunca')]}>
      <Lienzo a={s6} b={fin(6)} zoom={0.08} dir={-1} fondo="alba">
        {[0, 1, 2, 3, 4].map(i => <Antena key={i} x={140 + i * 200} y={1320 + (i % 2) * 70} s={1 + (i % 2) * 0.15} ang={-25 + i * 12 + Math.sin(ms / 700 + i) * 4} />)}
        <rect x={0} y={1500} width={W} height={420} fill="#0B1A33" opacity={0.85} />
      </Lienzo>
      <Big text={`${Math.round(interpolate(ms, [kw(6, 'decenas'), kw(6, 'veces') + 400], [1, 50], cl))}+ búsquedas`} at={kw(6, 'decenas')} y={1580} color="#E8F1FF" size={84} />
      <Big text="NUNCA" at={kw(6, 'nunca')} y={720} color={C.rojo} size={170} />
    </Shot>
    {/* 7 hipótesis 2024: nube de hidrógeno + estrella muerta */}
    <Shot startMs={ini(7)} endMs={fin(7)} punchMs={[kw(7, 'golpe'), kw(7, 'muerta')]}>
      <Lienzo a={ini(7)} b={fin(7)} zoom={0.18} fondo="nebulosa">
        <NubeMagnetar t={ms} on={interpolate(ms, [kw(7, 'encendio') - 100, kw(7, 'golpe') + 200], [0, 1], cl)} pulso={interpolate(ms, [kw(7, 'encendio') - 900, kw(7, 'golpe')], [0, 1], cl)} />
      </Lienzo>
      <Tag text="2024 · Puerto Rico" x={540} y={1450} at={kw(7, '2024')} color="#E8F1FF" size={50} />
      <Tag text="MAGNETAR" x={300} y={1700} at={kw(7, 'estrella')} color={C.cian} size={42} />
      <Flash at={kw(7, 'golpe')} o={0.45} />
    </Shot>
    {/* 8a ¿natural o pista? */}
    <Shot startMs={ini(8)} endMs={s8} outT="zoomThrough">
      <Lienzo a={ini(8)} b={s8} zoom={0.1} dir={-1} fondo="abismo"><Glow x={540} y={1000} r={420} o={0.4} />
        <Sagitario t={ms} k={1} punto={1} />
      </Lienzo>
      <Big text="¿NATURAL?" at={kw(8, 'natural')} y={1420} color="#E8F1FF" size={110} />
      <Big text="¿PISTA?" at={kw(8, 'pista')} y={1580} color={C.rojo} size={110} />
    </Shot>
    {/* 8b bucle: volvemos al papel del fotograma 0 */}
    <Shot startMs={s8} endMs={D.total * 1000 + 500} inT="zoomThrough" outT="none">
      <Lienzo a={s8} b={D.total * 1000} zoom={-0.06} fondo="escritorio"><Papel x={540} y={1120} s={0.95 * 1.08} k={1} w={1} t={ms} /></Lienzo>
    </Shot>
    <Captions frases={F as any} font={FONT} />
    <Vignette /><Grain amount={0.04} />
  </AbsoluteFill>;
};
