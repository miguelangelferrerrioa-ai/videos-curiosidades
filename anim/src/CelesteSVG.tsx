// Vídeo 10 "El misterio del Mary Celeste" — SVG en línea. Fotograma 0 lleno (inT none).
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import D from './celeste.json';
import {Shot, Motes, Grain, Vignette, useMs, useSpring, EASE, SPRING, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {Defs, PAL, Persona, FondoAbstracto} from './vec/arte';
import {DefsMar, Mar, Barco, Barril, Bodega, Bote, Diario, Mesa, MapaRuta} from './vec/barco';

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
  return <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `scale(${1 + zoom * k}) translateX(${dir * 20 * k}px)`}}><Defs /><DefsMar />{children}</svg>;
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

export const CelesteSVG: React.FC = () => {
  const ms = useMs();
  return <AbsoluteFill style={{background: PAL.noche0}}>
    {/* 0 gancho: el barco ya navega solo, con niebla, desde el fotograma 0 */}
    <Shot startMs={0} endMs={fin(0)} inT="none" punchMs={[kw(0, 'nadie')]}>
      <Lienzo a={0} b={fin(0)} zoom={0.1}><Mar t={ms} niebla={1} /><Barco t={ms} x={540} y={1180} s={1.05} bote={false} /></Lienzo>
      <Big text="1872" at={kw(0, '1872')} y={520} color="#E3DEFF" size={160} />
    </Shot>
    {/* 1 Mary Celeste */}
    <Shot startMs={ini(1)} endMs={fin(1)} punchMs={[kw(1, 'celeste')]}>
      <Lienzo a={ini(1)} b={fin(1)} zoom={0.14}><Mar t={ms} niebla={0.6} /><Barco t={ms} x={540} y={1200} s={1.3} nombre /></Lienzo>
      <Tag text="Mary Celeste" x={540} y={620} at={kw(1, 'mary')} color={PAL.amar} size={60} />
    </Shot>
    {/* 2 ruta Nueva York → Génova, 1.700 barriles */}
    <Shot startMs={ini(2)} endMs={fin(2)} punchMs={[kw(2, 'alcohol')]}>
      <Lienzo a={ini(2)} b={fin(2)}><MapaRuta t={ms} k={interpolate(ms, [kw(2, 'nueva'), kw(2, 'genova') + 600], [0, 0.45], {...cl, easing: EASE.inOut})} />
        <g transform={`translate(0 ${Math.sin(ms / 600) * 6})`}>{Array.from({length: 5}, (_, i) => <Pop key={i} at={kw(2, 'barriles') - 200 + i * 80} x={340 + i * 100} y={1450}><Barril x={340 + i * 100} y={1450} s={0.7} /></Pop>)}</g>
      </Lienzo>
      <Tag text="Nueva York" x={190} y={830} at={kw(2, 'nueva')} color={PAL.rosa} size={40} /><Tag text="Génova" x={900} y={750} at={kw(2, 'genova')} color={PAL.rosa} size={40} />
      <Big text="1.700 🛢️" at={kw(2, '1.700')} y={1580} color="#FF8A3D" size={120} />
    </Shot>
    {/* 3 diez personas a bordo */}
    <Shot startMs={ini(3)} endMs={fin(3)} punchMs={[kw(3, '10')]}>
      <Lienzo a={ini(3)} b={fin(3)} dir={-1}><FondoAbstracto t={ms} acento="#9FE0FF" />
        <Pop at={kw(3, 'capitan') - 150} x={260} y={1350}><Persona x={260} y={1100} s={1} sentado={false} ropa="#24308F" piel={3} peinado={2} pelo="#5A1E3C" /></Pop>
        <Pop at={kw(3, 'mujer') - 150} x={540} y={1350}><Persona x={540} y={1110} s={0.95} sentado={false} ropa={PAL.rosa} piel={3} peinado={1} pelo="#5A1E3C" /></Pop>
        <Pop at={kw(3, 'hija') - 150} x={760} y={1400}><Persona x={760} y={1250} s={0.55} sentado={false} ropa={PAL.amar} piel={3} peinado={1} pelo="#5A1E3C" /></Pop>
        {Array.from({length: 7}, (_, i) => <Pop key={i} at={kw(3, 'marineros') - 300 + i * 70} x={110 + i * 145} y={1700}><Persona x={110 + i * 145} y={1580} s={0.42} sentado={false} ropa="#3B2470" piel={i % 4} peinado={i % 3} /></Pop>)}
      </Lienzo>
      <Big text="10" at={kw(3, '10')} y={540} color="#9FE0FF" size={170} />
    </Shot>
    {/* 4 un mes después, cerca de las Azores, con las velas puestas */}
    <Shot startMs={ini(4)} endMs={fin(4)} punchMs={[kw(4, 'azores')]}>
      <Lienzo a={ini(4)} b={fin(4)} zoom={0.1}><Mar t={ms} niebla={0.4} />
        <Barco t={ms} x={interpolate(ms, [ini(4), fin(4)], [700, 620], cl)} y={1180} s={0.7} bote={false} />
        <Pop at={kw(4, 'barco') - 200} x={200} y={1250} from="left"><Barco t={ms + 400} x={220} y={1260} s={0.5} /></Pop>
      </Lienzo>
      <Tag text="📍 Azores · dic 1872" x={540} y={620} at={kw(4, 'azores')} color={PAL.verde} />
    </Shot>
    {/* 5 todo seguía allí */}
    <Shot startMs={ini(5)} endMs={fin(5)} punchMs={[kw(5, 'alli')]}>
      <Lienzo a={ini(5)} b={fin(5)}><Mesa t={ms} /></Lienzo>
      <Tag text="🍞 comida para 6 meses" x={540} y={760} at={kw(5, 'comida')} />
      <Tag text="👕 ropa y objetos" x={540} y={880} at={kw(5, 'ropa')} color="#E3DEFF" />
    </Shot>
    {/* 6 faltaba el bote salvavidas */}
    <Shot startMs={ini(6)} endMs={fin(6)} punchMs={[kw(6, 'salvavidas')]}>
      <Lienzo a={ini(6)} b={fin(6)} zoom={0.22}><Mar t={ms} /><g transform="translate(-260 0)"><Barco t={ms} x={540} y={1250} s={1.6} bote={false} /></g></Lienzo>
      <Tag text="❌ bote salvavidas" x={720} y={760} at={kw(6, 'salvavidas')} color={PAL.rosa} />
    </Shot>
    {/* 7 última nota del diario */}
    <Shot startMs={ini(7)} endMs={fin(7)} punchMs={[kw(7, 'nunca')]}>
      <Lienzo a={ini(7)} b={fin(7)}><FondoAbstracto t={ms} acento="#E53950" /><Pop at={ini(7)} x={540} y={1150} heavy><Diario t={ms} x={540} y={1150} s={1.3} /></Pop></Lienzo>
      <Tag text="📖 última nota: 10 días antes" x={540} y={1560} at={kw(7, 'ultima')} color="#E3DEFF" size={42} />
    </Shot>
    {/* 8 piratas, motín, monstruos… ni una gota de sangre */}
    <Shot startMs={ini(8)} endMs={fin(8)} punchMs={[kw(8, 'sangre')]}>
      <Lienzo a={ini(8)} b={fin(8)} dir={-1}><FondoAbstracto t={ms} acento={PAL.purp1} /></Lienzo>
      <Tag text="🏴‍☠️ piratas" x={300} y={800} at={kw(8, 'piratas')} color="#E3DEFF" />
      <Tag text="⚔️ motín" x={780} y={1000} at={kw(8, 'motin')} color="#E3DEFF" />
      <Tag text="🐙 monstruos" x={360} y={1200} at={kw(8, 'monstruos')} color="#E3DEFF" />
      <Big text="0 🩸" at={kw(8, 'sangre')} y={1420} color="#E53950" size={150} />
    </Shot>
    {/* 9 bodega: 9 barriles vacíos */}
    <Shot startMs={ini(9)} endMs={fin(9)} punchMs={[kw(9, 'vacios')]}>
      <Lienzo a={ini(9)} b={fin(9)}><Bodega t={ms} vacios={interpolate(ms, [kw(9, '9'), kw(9, 'vacios') + 300], [0, 1], cl)} vapor={0} /></Lienzo>
      <Big text="9" at={kw(9, '9')} y={520} color={PAL.amar} size={180} />
    </Shot>
    {/* 10 vapores → miedo a que explote */}
    <Shot startMs={ini(10)} endMs={fin(10)} punchMs={[kw(10, 'explotara')]}>
      <Lienzo a={ini(10)} b={fin(10)} zoom={0.12}><Bodega t={ms} vacios={1} vapor={interpolate(ms, [kw(10, 'vapores') - 300, kw(10, 'vapores') + 500], [0, 1], cl)} />
        <rect width={1080} height={1920} fill="#FF8A3D" opacity={interpolate(ms, [kw(10, 'explotara'), kw(10, 'explotara') + 120, kw(10, 'explotara') + 500], [0, 0.45, 0], cl)} />
      </Lienzo>
      <Tag text="💨 vapores de alcohol" x={540} y={640} at={kw(10, 'vapores')} color={PAL.verde} />
    </Shot>
    {/* 11 el bote desaparece en el océano */}
    <Shot startMs={ini(11)} endMs={fin(11)} punchMs={[kw(11, 'desaparecio')]}>
      <Lienzo a={ini(11)} b={fin(11)}><Mar t={ms} niebla={interpolate(ms, [ini(11), fin(11)], [0.3, 1.4], cl)} />
        <Barco t={ms} x={260} y={1170} s={0.45} bote={false} />
        <Bote t={ms} x={interpolate(ms, [ini(11), fin(11)], [700, 900], cl)} y={1330} s={1.2} o={interpolate(ms, [kw(11, 'desaparecio') - 400, kw(11, 'desaparecio') + 600], [1, 0], cl)} />
      </Lienzo>
    </Shot>
    {/* 12 un peligro que quizás nunca existió */}
    <Shot startMs={ini(12)} endMs={fin(12)} inT="fade" punchMs={[kw(12, 'existio')]}>
      <Lienzo a={ini(12)} b={fin(12)}><Mar t={ms} niebla={1.2} /><Barco t={ms} x={540} y={1180} s={0.9} bote={false} /></Lienzo><Motes color="#E3DEFF" seed={6} />
    </Shot>
    {/* 13 cierre en bucle con el gancho */}
    <Shot startMs={ini(13)} endMs={D.total * 1000 + 500} inT="fade" punchMs={[kw(13, 'paso')]}>
      <Lienzo a={ini(13)} b={D.total * 1000} zoom={0.1}><Mar t={ms} niebla={1} /><Barco t={ms} x={540} y={1180} s={1.05} bote={false} /></Lienzo>
      <Tag text="Dímelo abajo 👇" x={540} y={1720} at={kw(13, 'dimelo')} />
    </Shot>
    <Vignette />
    <Captions frases={F as any} />
    <Grain amount={0.05} />
  </AbsoluteFill>;
};
