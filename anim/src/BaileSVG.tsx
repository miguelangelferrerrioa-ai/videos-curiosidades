// Vídeo 09 "La epidemia de baile de 1518" — SVG en línea. Fotograma 0 lleno (inT none).
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import D from './baile.json';
import {Shot, Motes, Grain, Vignette, useMs, useSpring, EASE, SPRING, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {Defs, PAL, Persona, CabezaPerfil, FondoAbstracto} from './vec/arte';
import {FondoPlaza, Bailarin, Sangre, Escenario, Musico, Santuario, Zapatos, Causas} from './vec/baile';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => 1000 * (F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a);
const ini = (i: number) => (i === 0 ? 0 : (F[i].a - 0.12) * 1000), fin = (i: number) => (i < F.length - 1 ? (F[i + 1].a - 0.12) * 1000 : D.total * 1000);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const FONT = '"Inter Display", Inter, sans-serif';
const ROPAS = [PAL.rosa, PAL.azul0, PAL.verde2, '#FF8A3D', PAL.purp1, '#E53950'];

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
// multitud bailando: n bailarines que van apareciendo hasta 'k' (0..1)
const Multitud: React.FC<{t: number; n: number; k: number; y0?: number; s?: number; cansados?: number}> = ({t, n, k, y0 = 1250, s = 0.55, cansados = 0}) =>
  <g>{Array.from({length: n}, (_, i) => {const on = Math.min(1, Math.max(0, k * n - i)); if (on <= 0) return null;
    const x = 120 + ((i * 263) % 840), y = y0 + ((i * 131) % 380);
    return <g key={i} opacity={on}><Bailarin t={t} x={x} y={y} s={s} fase={i * 0.37} ropa={ROPAS[i % 6]} piel={i % 4} peinado={i % 3} pelo={i % 2 ? '#2A1B4F' : '#5A1E3C'} cansado={i < n * cansados ? 1 : 0} /></g>;})}</g>;

export const BaileSVG: React.FC = () => {
  const ms = useMs();
  return <AbsoluteFill style={{background: PAL.noche0}}>
    {/* 0 gancho: la mujer ya baila en la plaza desde el fotograma 0 */}
    <Shot startMs={0} endMs={fin(0)} inT="none" punchMs={[kw(0, 'dias')]}>
      <Lienzo a={0} b={fin(0)}><FondoPlaza t={ms} />
        <Bailarin t={ms} x={540} y={1250} s={1.25} ropa={PAL.rosa} piel={0} peinado={1} pelo="#5A1E3C" />
      </Lienzo>
      <Big text="1518" at={kw(0, '1518')} y={520} color={PAL.amar} size={170} />
    </Shot>
    {/* 1 Estrasburgo, julio, Frau Troffea */}
    <Shot startMs={ini(1)} endMs={fin(1)} punchMs={[kw(1, 'troffea')]}>
      <Lienzo a={ini(1)} b={fin(1)} zoom={0.12}><FondoPlaza t={ms} /><Bailarin t={ms} x={540} y={1250} s={1.25} pelo="#5A1E3C" /></Lienzo>
      <Tag text="📍 Estrasburgo · julio" x={540} y={620} at={kw(1, 'estrasburgo')} />
      <Tag text="Frau Troffea" x={760} y={980} at={kw(1, 'troffea')} color={PAL.rosa} />
    </Shot>
    {/* 2 sin música, sin sonreír, pies que sangran */}
    <Shot startMs={ini(2)} endMs={fin(2)} punchMs={[kw(2, 'sangraban')]}>
      <Lienzo a={ini(2)} b={fin(2)} dir={-1}><FondoPlaza t={ms} noche={1} />
        <Bailarin t={ms} x={540} y={1200} s={1.35} pelo="#5A1E3C" ritmo={380} />
        <Sangre t={ms} x={540} y={1640} k={interpolate(ms, [kw(2, 'pies') - 200, kw(2, 'sangraban') + 300], [0, 1], cl)} />
      </Lienzo>
      <Tag text="🔇 sin música" x={540} y={620} at={kw(2, 'musica')} color="#E3DEFF" />
    </Shot>
    {/* 3 en una semana, 30 personas */}
    <Shot startMs={ini(3)} endMs={fin(3)} punchMs={[kw(3, '30')]}>
      <Lienzo a={ini(3)} b={fin(3)}><FondoPlaza t={ms} /><Multitud t={ms} n={8} k={interpolate(ms, [kw(3, 'semana'), fin(3)], [0.1, 1], cl)} /></Lienzo>
      <Big text={`${Math.round(interpolate(ms, [kw(3, '30'), kw(3, 'personas') + 300], [1, 30], {...cl, easing: EASE.out}))}`} at={kw(3, '30')} y={560} color={PAL.amar} size={180} />
    </Shot>
    {/* 4 en agosto, cientos */}
    <Shot startMs={ini(4)} endMs={fin(4)} punchMs={[kw(4, 'cientos')]}>
      <Lienzo a={ini(4)} b={fin(4)} dir={-1} zoom={-0.05}><FondoPlaza t={ms} /><Multitud t={ms} n={22} k={interpolate(ms, [ini(4), kw(4, 'cientos') + 400], [0.35, 1], cl)} s={0.42} y0={1180} /></Lienzo>
      <Tag text="📅 agosto" x={540} y={600} at={kw(4, 'agosto')} color="#FF8A3D" />
    </Shot>
    {/* 5 médicos: sangre caliente → más baile */}
    <Shot startMs={ini(5)} endMs={fin(5)} punchMs={[kw(5, 'baile')]}>
      <Lienzo a={ini(5)} b={fin(5)}><FondoAbstracto t={ms} acento="#E53950" />
        <Pop at={ini(5)} x={300} y={1400} from="left"><Persona x={300} y={1200} s={1.1} sentado={false} ropa="#24184A" piel={3} peinado={2} pelo="#E3DEFF" gafas /></Pop>
        <Pop at={kw(5, 'caliente')} x={780} y={1100}><CabezaPerfil x={780} y={1100} s={0.75} xray={1} t={ms} /></Pop>
      </Lienzo>
      <Tag text="🩸 ¿sangre caliente?" x={760} y={760} at={kw(5, 'caliente')} color="#E53950" />
      <Big text="¿MÁS BAILE?" at={kw(5, 'baile')} y={1600} color={PAL.amar} size={110} />
    </Shot>
    {/* 6 escenario y músicos */}
    <Shot startMs={ini(6)} endMs={fin(6)} punchMs={[kw(6, 'musicos')]}>
      <Lienzo a={ini(6)} b={fin(6)}><FondoPlaza t={ms} />
        <Pop at={kw(6, 'escenario') - 200} x={540} y={1500} from="up" heavy><Escenario t={ms} /></Pop>
        <Pop at={kw(6, 'musicos') - 200} x={540} y={1300}><Musico t={ms} x={330} y={1120} s={0.8} tambor ropa={PAL.azul0} /><Musico t={ms} x={760} y={1120} s={0.8} ropa={PAL.verde2} /></Pop>
      </Lienzo>
    </Shot>
    {/* 7 al revés: cada vez más gente */}
    <Shot startMs={ini(7)} endMs={fin(7)} punchMs={[kw(7, 'reves')]}>
      <Lienzo a={ini(7)} b={fin(7)} zoom={-0.06}><FondoPlaza t={ms} /><Multitud t={ms} n={30} k={interpolate(ms, [ini(7), fin(7)], [0.5, 1], cl)} s={0.38} y0={1150} /></Lienzo>
    </Shot>
    {/* 8 agotados y muertos */}
    <Shot startMs={ini(8)} endMs={fin(8)} punchMs={[kw(8, 'muertos')]}>
      <Lienzo a={ini(8)} b={fin(8)}><FondoPlaza t={ms} noche={1} /><Multitud t={ms} n={12} k={1} s={0.5} cansados={interpolate(ms, [kw(8, 'agotados'), kw(8, 'agotados') + 600], [0, 0.5], cl)} /></Lienzo>
      <Tag text="⚰️ ¿muertos?" x={540} y={640} at={kw(8, 'muertos')} color="#E3DEFF" />
    </Shot>
    {/* 9 prohíben la música, santuario en la montaña */}
    <Shot startMs={ini(9)} endMs={fin(9)} punchMs={[kw(9, 'santuario')]}>
      <Lienzo a={ini(9)} b={fin(9)} dir={-1}><Santuario t={ms} /></Lienzo>
      <Tag text="🚫🎵 música prohibida" x={540} y={640} at={kw(9, 'prohibieron')} color="#E53950" />
      <Tag text="⛪ santuario de San Vito" x={540} y={1650} at={kw(9, 'santuario')} color={PAL.amar} />
    </Shot>
    {/* 10 zapatos rojos, septiembre */}
    <Shot startMs={ini(10)} endMs={fin(10)} punchMs={[kw(10, 'rojos')]}>
      <Lienzo a={ini(10)} b={fin(10)}><FondoAbstracto t={ms} acento="#E53950" />
        <Pop at={kw(10, 'zapatos') - 200} x={540} y={1150} heavy><Zapatos t={ms} x={540} y={1150} s={1.5} /></Pop>
      </Lienzo>
      <Tag text="📅 septiembre: se acaba" x={540} y={1620} at={kw(10, 'septiembre')} color={PAL.verde} />
    </Shot>
    {/* 11 enfermedad psicogénica masiva */}
    <Shot startMs={ini(11)} endMs={fin(11)} punchMs={[kw(11, 'psicogenica')]}>
      <Lienzo a={ini(11)} b={fin(11)}><FondoAbstracto t={ms} acento={PAL.verde} />
        <Pop at={ini(11)} x={540} y={1150} heavy><CabezaPerfil x={540} y={1150} s={1.3} xray={1} t={ms} /></Pop>
      </Lienzo><Motes color={PAL.verde} seed={3} />
      <Tag text="🧠 psicogénica masiva" x={540} y={1700} at={kw(11, 'psicogenica')} color={PAL.verde} />
    </Shot>
    {/* 12 hambre, frío, epidemias → estrés contagioso */}
    <Shot startMs={ini(12)} endMs={fin(12)} punchMs={[kw(12, 'contagiaron')]}>
      <Lienzo a={ini(12)} b={fin(12)}><FondoAbstracto t={ms} acento={PAL.amar} />
        <Causas t={ms} k={[kw(12, 'hambre'), kw(12, 'frio'), kw(12, 'epidemias')].map(a => interpolate(ms, [a - 100, a + 250], [0, 1], {...cl, easing: EASE.back}))} />
        <g opacity={interpolate(ms, [kw(12, 'contagiaron') - 300, kw(12, 'contagiaron')], [0, 1], cl)}><Multitud t={ms} n={6} k={1} s={0.4} y0={1450} /></g>
      </Lienzo>
    </Shot>
    {/* 13 cierre en bucle con el gancho */}
    <Shot startMs={ini(13)} endMs={D.total * 1000 + 500} inT="fade" punchMs={[kw(13, 'bailado')]}>
      <Lienzo a={ini(13)} b={D.total * 1000}><FondoPlaza t={ms} /><Bailarin t={ms} x={540} y={1250} s={1.25} pelo="#5A1E3C" /></Lienzo>
      <Tag text="Dímelo abajo 👇" x={540} y={1720} at={kw(13, 'dimelo')} />
    </Shot>
    <Vignette />
    <Captions frases={F as any} />
    <Grain amount={0.05} />
  </AbsoluteFill>;
};
