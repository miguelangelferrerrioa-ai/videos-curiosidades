// Vídeo 16 "La Pata de Elefante de Chernóbil" — SVG en línea según canal/plantilla_guion.md: fondo temático distinto por escena
// (capa propia, Ken Burns lento + desenfoque 2–6 px = profundidad de campo), primer plano nítido, subtítulos en amarillo.
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import D from './pata.json';
import {Shot, Grain, Vignette, useMs, useSpring, EASE, SPRING, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {K, DefsPata, G, Pata, Geiger, Trabajador, Seccion, Central, Taladro, Mira, Cristales, Arco, FondoPata, FondoP} from './vec/pata';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => 1000 * (F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a);
const ini = (i: number) => (i === 0 ? 0 : (F[i].a - 0.12) * 1000), fin = (i: number) => (i < F.length - 1 ? (F[i + 1].a - 0.12) * 1000 : D.total * 1000);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const FONT = 'Montserrat, sans-serif';

const Lienzo: React.FC<{a: number; b: number; dir?: number; zoom?: number; fondo: FondoP; blur?: number; children: React.ReactNode}> = ({a, b, dir = 1, zoom = 0.08, fondo, blur = 4, children}) => {
  const ms = useMs(), k = interpolate(ms, [a, b], [0, 1], {...cl, easing: EASE.inOut}), kl = interpolate(ms, [a - 400, b + 400], [0, 1], cl);
  return <>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', filter: `blur(${blur}px) brightness(.85)`,
      transform: `scale(${1.05 + 0.08 * kl}) translate(${-dir * 30 * kl}px, ${-22 * kl}px)`}}><DefsPata /><FondoPata id={fondo} t={ms} /></svg>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `scale(${1 + zoom * k}) translateX(${dir * 18 * k}px)`}}><DefsPata />{children}</svg>
  </>;
};
const Big: React.FC<{text: string; at: number; y: number; color?: string; size?: number; sub?: string}> = ({text, at, y, color = K.amar, size = 140, sub}) => {
  const p = useSpring(at, SPRING.elastico);
  if (useMs() < at - 50) return null;
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color, letterSpacing: -2,
    transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 1.4), textShadow: `0 0 40px ${color}77, 0 10px 30px rgba(0,0,0,.7)`}}>{text}
    {sub && <div style={{fontSize: 44, fontWeight: 800, color: '#F4F1E8', letterSpacing: 6, textShadow: '0 6px 20px rgba(0,0,0,.8)'}}>{sub}</div>}</div>;
};
const Tag: React.FC<{text: string; x: number; y: number; at: number; color?: string; size?: number}> = ({text, x, y, at, color = K.amar, size = 46}) => {
  const p = useSpring(at, SPRING.elastico);
  if (useMs() < at - 50) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.9 + 0.1 * p})`, opacity: Math.min(1, p * 1.5), background: 'rgba(8,10,9,.65)',
    borderRadius: 999, padding: '10px 28px', fontFamily: FONT, fontWeight: 800, fontSize: size, color, boxShadow: `0 8px 30px rgba(0,0,0,.5), inset 0 0 0 2px ${color}66`, whiteSpace: 'nowrap'}}>{text}</div>;
};
const Flash: React.FC<{at: number; o?: number; c?: string}> = ({at, o = 0.5, c = '#FFF1D0'}) => {
  const ms = useMs(), k = interpolate(ms, [at - 40, at, at + 280], [0, o, 0], cl);
  return k > 0 ? <AbsoluteFill style={{background: c, opacity: k, mixBlendMode: 'screen'}} /> : null;
};
// silueta de pata de elefante (para la comparación de la escena 5)
const PataElef: React.FC<{o: number}> = ({o}) => <g opacity={o}>
  <path d="M640 520 C760 520 820 600 820 760 L840 1300 C845 1360 800 1390 740 1390 L560 1390 C500 1390 470 1350 480 1290 L500 760 C500 610 540 520 640 520 Z" fill="#8E8A86" />
  {Array.from({length: 8}, (_, i) => <path key={i} d={`M505 ${800 + i * 60} q160 ${-20 + (i % 2) * 30} 320 0`} stroke="#6E6A66" strokeWidth={6} fill="none" />)}
  {[540, 620, 700, 780].map(x => <ellipse key={x} cx={x} cy={1385} rx={34} ry={18} fill="#D8D2C8" />)}
</g>;

export const PataSVG: React.FC = () => {
  const ms = useMs();
  const s6 = kw(6, 'para') - 120, s8 = kw(8, 'agrietandose') - 600, s9 = kw(9, 'lo') - 120;
  return <AbsoluteFill style={{background: K.n0}}>
    {/* 1 gancho: la Pata ya en pantalla, linterna y Geiger disparado */}
    <Shot startMs={0} endMs={fin(0)} inT="none" punchMs={[kw(0, 'matarte')]}>
      <Lienzo a={0} b={fin(0)} zoom={0.12} fondo="pasillo"><Pata x={540} y={1180} s={1.05} t={ms} luz={1} brillo={0.8} /><Geiger x={860} y={1560} s={0.8} t={ms} v={0.9} /></Lienzo>
      <Big text="5 MIN" at={kw(0, '5')} y={560} size={130} />
    </Shot>
    {/* 2 26 de abril de 1986: el reactor 4 explota */}
    <Shot startMs={ini(1)} endMs={fin(1)} punchMs={[kw(1, 'explota')]}>
      <Lienzo a={ini(1)} b={fin(1)} zoom={0.1} fondo="incendio" blur={3}><Central t={ms} e={interpolate(ms, [kw(1, 'explota') - 100, kw(1, 'explota') + 500], [0, 1], {...cl, easing: EASE.out})} /></Lienzo>
      <Tag text="26 · ABR · 1986" x={540} y={620} at={kw(1, '26')} color="#F4F1E8" size={54} />
      <Big text="REACTOR 4" at={kw(1, 'reactor')} y={1520} size={100} />
      <Flash at={kw(1, 'explota')} o={0.7} />
    </Shot>
    {/* 3 el núcleo se funde y baja */}
    <Shot startMs={ini(2)} endMs={fin(2)} punchMs={[kw(2, 'funde')]}>
      <Lienzo a={ini(2)} b={fin(2)} zoom={0.08} dir={-1} fondo="magma" blur={5}><Seccion t={ms} k={interpolate(ms, [kw(2, 'empieza') - 300, fin(2)], [0.02, 0.92], {...cl, easing: EASE.inOut})} /></Lienzo>
      <Big text="+1.000 °C" at={kw(2, '1.000')} y={1680} color={K.nar} size={120} />
    </Shot>
    {/* 4 ocho meses después, los trabajadores bajan */}
    <Shot startMs={ini(3)} endMs={fin(3)} punchMs={[kw(3, 'encuentran')]}>
      <Lienzo a={ini(3)} b={fin(3)} zoom={0.06} fondo="goteras"><rect x={0} y={1400} width={W} height={520} fill="#0C100E" />
        <Trabajador x={interpolate(ms, [ini(3), fin(3)], [120, 420], cl)} y={1150} s={1.15} paso={ms / 160} />
        <Trabajador x={interpolate(ms, [ini(3), fin(3)], [-120, 180], cl)} y={1190} s={1.05} paso={ms / 160 + 1.5} luz={false} />
        <g opacity={interpolate(ms, [kw(3, 'encuentran') - 200, kw(3, 'encuentran') + 200], [0, 1], cl)}><Pata x={900} y={1260} s={0.55} t={ms} brillo={1} /></g>
      </Lienzo>
      <Tag text="DIC · 1986 · +8 MESES" x={540} y={620} at={kw(3, '8')} color="#F4F1E8" size={46} />
      <Flash at={kw(3, 'encuentran')} o={0.3} />
    </Shot>
    {/* 5 lava negra con pliegues de elefante */}
    <Shot startMs={ini(4)} endMs={fin(4)} punchMs={[kw(4, 'pata')]}>
      <Lienzo a={ini(4)} b={fin(4)} zoom={0.14} fondo="basalto" blur={3}>
        <g opacity={1 - 0.5 * interpolate(ms, [kw(4, 'elefante') - 200, kw(4, 'elefante') + 300], [0, 1], cl) * interpolate(ms, [kw(4, 'llamaron'), kw(4, 'llamaron') + 300], [1, 0], cl)}>
          <Pata x={interpolate(ms, [kw(4, 'elefante'), kw(4, 'elefante') + 400], [540, 330], {...cl, easing: EASE.inOut})} y={1150} s={0.95} t={ms} brillo={0.5} /></g>
        <PataElef o={interpolate(ms, [kw(4, 'elefante') - 200, kw(4, 'elefante') + 300, kw(4, 'llamaron'), kw(4, 'llamaron') + 300], [0, 0.85, 0.85, 0], cl)} />
      </Lienzo>
      <Big text="PATA DE ELEFANTE" at={kw(4, 'pata')} y={1580} size={78} />
    </Shot>
    {/* 6 10.000 roentgens por hora: dosis mortal en < 5 min */}
    <Shot startMs={ini(5)} endMs={fin(5)} punchMs={[kw(5, 'mortal')]}>
      <Lienzo a={ini(5)} b={fin(5)} zoom={0.1} fondo="radiacion" blur={5}>
        <Geiger x={540} y={820} s={1.6} t={ms} v={interpolate(ms, [ini(5), kw(5, 'roentgens')], [0.2, 1], cl)} />
        {(() => {const k = interpolate(ms, [kw(5, 'dosis'), fin(5) - 200], [0, 1], cl); const r = 170;
          return <g transform="translate(540 1390)"><circle r={r} fill="#0A140C" opacity={0.8} /><circle r={r} fill="none" stroke="#2A3A2C" strokeWidth={24} />
            <circle r={r} fill="none" stroke="#FF3B1E" strokeWidth={24} strokeDasharray={2 * Math.PI * r} strokeDashoffset={2 * Math.PI * r * (1 - k)} transform="rotate(-90)" strokeLinecap="round" />
            <text y={30} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={90} fill="#F4F1E8">{`${Math.floor(k * 4.9)}:${String(Math.floor((k * 4.9 % 1) * 60)).padStart(2, '0')}`}</text></g>;})()}
      </Lienzo>
      <Big text={`${Math.round(interpolate(ms, [kw(5, '10.000') - 100, kw(5, '10.000') + 900], [0, 10000], cl)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.')} R/h`} at={kw(5, '10.000')} y={1680} size={96} />
      <Flash at={kw(5, 'mortal')} o={0.35} c="#FF5A3A" />
    </Shot>
    {/* 7a tan dura que el taladro no entra */}
    <Shot startMs={ini(6)} endMs={s6} outT="whip">
      <Lienzo a={ini(6)} b={s6} zoom={0.1} fondo="acero" blur={3}><Pata x={760} y={1150} s={0.8} t={ms} /><Taladro x={540} y={1050} t={ms} /></Lienzo>
      <Big text="DEMASIADO DURA" at={kw(6, 'dura')} y={1560} size={90} />
    </Shot>
    {/* 7b le disparan con un rifle */}
    <Shot startMs={s6} endMs={fin(6)} punchMs={[kw(6, 'rifle')]}>
      <Lienzo a={s6} b={fin(6)} zoom={0.12} dir={-1} fondo="acero" blur={6}><Pata x={540} y={1050} s={0.9} t={ms} /><Mira t={ms} d={interpolate(ms, [kw(6, 'rifle'), kw(6, 'rifle') + 600], [0, 1], cl)} /></Lienzo>
      <Flash at={kw(6, 'rifle')} o={0.6} />
    </Shot>
    {/* 8 chernobilita */}
    <Shot startMs={ini(7)} endMs={fin(7)} punchMs={[kw(7, 'chernobilita')]}>
      <Lienzo a={ini(7)} b={fin(7)} zoom={0.18} fondo="micro" blur={6}><Cristales t={ms} k={interpolate(ms, [kw(7, 'cristales') - 200, kw(7, 'naturaleza')], [0, 1], cl)} /></Lienzo>
      <Big text="CHERNOBILITA" at={kw(7, 'chernobilita')} y={1520} color={K.verde} size={104} sub="UN MINERAL NUEVO" />
    </Shot>
    {/* 9a el sarcófago */}
    <Shot startMs={ini(8)} endMs={s8}>
      <Lienzo a={ini(8)} b={s8} zoom={0.08} fondo="niebla" blur={4}><Arco t={ms} /></Lienzo>
      <Tag text="NUEVO CONFINAMIENTO SEGURO" x={540} y={1520} at={kw(8, 'sigue')} color="#F4F1E8" size={36} />
    </Shot>
    {/* 9b sigue ahí abajo, agrietándose */}
    <Shot startMs={s8} endMs={fin(8)} punchMs={[kw(8, 'peligrosa')]}>
      <Lienzo a={s8} b={fin(8)} zoom={0.14} fondo="interior" blur={4}><Pata x={540} y={1150} s={1} t={ms} grietas={interpolate(ms, [kw(8, 'agrietandose'), kw(8, 'sarcofago') + 400], [0, 1], cl)} brillo={0.6} /></Lienzo>
      <Big text="PELIGROSA" at={kw(8, 'peligrosa')} y={1600} color={K.amar} size={110} />
    </Shot>
    {/* 10a ¿tú bajarías a verla? la linterna se apaga */}
    <Shot startMs={ini(9)} endMs={s9} outT="fade">
      <Lienzo a={ini(9)} b={s9} zoom={0.1} fondo="pasilloOsc" blur={5}><Trabajador x={360} y={1150} s={1.2} paso={0} luz={ms < kw(9, 'verla') + 300} />
        <Pata x={860} y={1260} s={0.6} t={ms} luz={interpolate(ms, [kw(9, 'verla'), kw(9, 'verla') + 400], [1, 0.2], cl)} brillo={1} /></Lienzo>
      <Big text="¿BAJARÍAS?" at={kw(9, 'bajarias')} y={1560} size={110} />
    </Shot>
    {/* 10b cierre propio (sin bucle): miles de años */}
    <Shot startMs={s9} endMs={D.total * 1000 + 500} inT="fade" outT="none" punchMs={[kw(9, 'miles')]}>
      <Lienzo a={s9} b={D.total * 1000} zoom={-0.05} fondo="eternidad" blur={5}><Pata x={540} y={1180} s={0.75} t={ms} luz={0.3} brillo={0.9} grietas={0.4} /></Lienzo>
      <Big text={`AÑO ${Math.round(interpolate(ms, [kw(9, 'segundos'), kw(9, 'anos') + 400], [1986, 12000], {...cl, easing: EASE.in})).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.')}`} at={kw(9, 'segundos')} y={1560} size={96} color="#F4F1E8" />
    </Shot>
    {/* fundido final a negro suave (cierre, no bucle) */}
    <AbsoluteFill style={{background: '#000', opacity: interpolate(ms, [D.total * 1000 - 700, D.total * 1000], [0, 0.85], cl)}} />
    <Captions frases={F as any} font={FONT} />
    <Vignette /><Grain amount={0.05} />
  </AbsoluteFill>;
};
