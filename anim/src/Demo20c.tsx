// @ts-nocheck
// Demo 3 del vídeo 34 (copia de Demo20b + mejoras: música, cortinilla de 1,3 s con 2 variantes, globo que hace zoom al lugar,
// cifras que cuentan, color/grano/viñeta comunes, círculo que señala el detalle de la foto). Antes: demo 2: escenas de Blender nítidas a 1920×1080, fotos reales en tarjetas pequeñas y una cortinilla «pro» entre datos
// (paneles en diagonal, contador que rueda al número siguiente, título que sube con máscara).
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {geoOrthographic, geoPath, geoGraticule10, geoInterpolate} from 'd3-geo';
import {feature, mesh} from 'topojson-client';
import TOPO from 'world-atlas/countries-50m.json';
const TIERRA = feature(TOPO, TOPO.objects.land), FRONT = mesh(TOPO, TOPO.objects.countries, (a, b) => a !== b), RED = geoGraticule10();
import '@fontsource/montserrat/600.css';
import '@fontsource/montserrat/800.css';
import '@fontsource/jetbrains-mono/800.css';

const FPS = 30, AMAR = '#FFD23F', AZUL = '#0c1220', SANS = 'Montserrat', MONO = 'JetBrains Mono';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const IO = Easing.bezier(0.77, 0, 0.18, 1), OUT = Easing.bezier(0.16, 1, 0.3, 1), BACK = Easing.bezier(0.34, 1.4, 0.64, 1);
const sombra = '0 4px 24px rgba(0,0,0,0.75)';
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};

// escena 3D (en el vídeo real la cámara de Blender se mueve; aquí empuje lento sobre el fotograma nítido)
const Escena: React.FC<{src: string; t: number; d: number; z0?: number; z1?: number; ox?: number}> = ({src, t, d, z0 = 1.0, z1 = 1.08, ox = 50}) =>
  <AbsoluteFill style={{transform: `scale(${interpolate(t, [0, d], [z0, z1], cl)})`, transformOrigin: `${ox}% 50%`}}><Img src={staticFile('datos20/' + src)} style={{width: 1920, height: 1080}} /></AbsoluteFill>;
// foto real pequeña: tarjeta con borde fino, sombra y pie de foto; entra girando en 3D desde un lado
const Tarjeta: React.FC<{src: string; t: number; d: number; x: number; y: number; w: number; h: number; pie: string; cred: string; lado?: 1 | -1; rot?: number}> = ({src, t, d, x, y, w, h, pie, cred, lado = 1, rot = -2}) => {
  const u = interpolate(t, [0, 0.55], [0, 1], {...cl, easing: OUT}), s = interpolate(t, [d - 0.35, d], [1, 0], {...cl, easing: Easing.in(Easing.cubic)});
  if (t < 0 || t > d) return null;
  return <div style={{position: 'absolute', left: x, top: y, width: w, perspective: 1400, opacity: Math.min(u * 2, s)}}>
    <div style={{transform: `translateX(${(1 - u) * 260 * lado + s * 0 - (1 - s) * 200 * lado}px) rotateY(${(1 - u) * -35 * lado}deg) rotate(${rot + (1 - u) * 4 * lado}deg) scale(${0.96 + 0.04 * u + 0.02 * interpolate(t, [0.5, d], [0, 1], cl)})`,
      background: '#fff', padding: 10, borderRadius: 6, boxShadow: '0 24px 60px rgba(0,0,0,0.55), 0 4px 12px rgba(0,0,0,0.4)'}}>
      <div style={{width: w - 20, height: h, overflow: 'hidden', borderRadius: 2}}>
        <Img src={staticFile('datos20/' + src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${interpolate(t, [0, d], [1.12, 1.0], cl)})`}} />
      </div>
      <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', padding: '10px 4px 2px'}}>
        <span style={{fontFamily: SANS, fontWeight: 800, fontSize: 24, color: '#111', letterSpacing: 0.5}}>{pie}</span>
        <span style={{fontFamily: MONO, fontWeight: 800, fontSize: 14, color: '#888'}}>{cred}</span>
      </div>
    </div>
  </div>;
};
// círculo dibujado a mano que señala un detalle (coordenadas dentro de la tarjeta)
const Circulo: React.FC<{t: number; x: number; y: number; r: number}> = ({t, x, y, r}) => {
  const u = interpolate(t, [0, 0.6], [0, 1], {...cl, easing: Easing.inOut(Easing.cubic)}); if (t < 0) return null;
  const L = 2 * Math.PI * r * 1.1;
  return <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} width={10} height={10}>
    <ellipse cx={x} cy={y} rx={r * 1.15} ry={r} fill="none" stroke={AMAR} strokeWidth={7} strokeLinecap="round" strokeDasharray={L} strokeDashoffset={L * (1 - u)} transform={`rotate(-12 ${x} ${y})`} style={{filter: 'drop-shadow(0 2px 6px rgba(0,0,0,0.6))'}} />
  </svg>;
};
// globo terráqueo: gira desde lejos hasta el lugar y hace zoom; chincheta con nombre
const Globo: React.FC<{t: number; d: number; lon: number; lat: number; nombre: string; desde?: [number, number]}> = ({t, d, lon, lat, nombre, desde = [-20, 25]}) => {
  if (t < 0 || t > d) return null;
  const u = interpolate(t, [0, d - 0.3], [0, 1], {...cl, easing: Easing.inOut(Easing.cubic)});
  const [cl0, cp0] = geoInterpolate(desde, [lon, lat])(u);
  const esc = interpolate(u, [0, 0.55, 1], [380, 470, 2600], cl);
  const pr = geoOrthographic().translate([960, 560]).scale(esc).rotate([-cl0, -cp0]).clipAngle(90); const p = geoPath(pr);
  const [px, py] = pr([lon, lat]) || [960, 560]; const pin = interpolate(t, [d - 0.9, d - 0.6], [0, 1], {...cl, easing: BACK});
  const o = interpolate(t, [0, 0.2, d - 0.15, d], [0, 1, 1, 0], cl);
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, #142238 0%, #05080f 70%)', opacity: o}}>
    <svg width={1920} height={1080}>
      <path d={p({type: 'Sphere'})} fill="#0f2a44" />
      <path d={p(RED)} fill="none" stroke="rgba(255,255,255,0.08)" strokeWidth={1} />
      <path d={p(TIERRA)} fill="#d9cfb4" stroke="#b9ae92" strokeWidth={0.8} />
      <path d={p(FRONT)} fill="none" stroke="rgba(60,50,40,0.45)" strokeWidth={1} />
      <path d={p({type: 'Sphere'})} fill="none" stroke="rgba(150,200,255,0.35)" strokeWidth={3} />
      {pin > 0 && <g transform={`translate(${px} ${py}) scale(${pin})`}>
        <circle r={38 * (1 + 0.6 * ((t * 1.5) % 1))} fill="none" stroke={AMAR} strokeWidth={4} opacity={1 - ((t * 1.5) % 1)} />
        <circle r={14} fill={AMAR} stroke="#111" strokeWidth={4} />
      </g>}
    </svg>
    {pin > 0 && <div style={{position: 'absolute', left: px + 40, top: py - 36, transform: `scale(${pin})`, transformOrigin: 'left center', background: '#0c1220', border: `3px solid ${AMAR}`, padding: '8px 20px 4px', fontFamily: SANS, fontWeight: 800, fontSize: 38, color: '#fff', whiteSpace: 'nowrap'}}>{nombre}</div>}
  </AbsoluteFill>;
};
// cifra con etiqueta: entra con máscara desde abajo
const Cifra: React.FC<{t: number; d: number; txt: string; sub: string; x: number; y: number; align?: 'left' | 'right'; num?: number; pre?: string}> = ({t, d, txt, sub, x, y, align = 'left', num, pre = ''}) => {
  if (t < 0 || t > d) return null;
  if (num) txt = pre + Math.round(num * interpolate(t, [0.1, 1.3], [0, 1], {...cl, easing: Easing.out(Easing.quad)})).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  const u = interpolate(t, [0, 0.45], [0, 1], {...cl, easing: OUT}), o = interpolate(t, [d - 0.3, d], [1, 0], cl);
  return <div style={{position: 'absolute', left: align === 'left' ? x : undefined, right: align === 'right' ? x : undefined, top: y, textAlign: align, opacity: o}}>
    <div style={{overflow: 'hidden', paddingBottom: 6}}><div style={{transform: `translateY(${(1 - u) * 110}%)`, fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1, color: '#fff', textShadow: sombra, letterSpacing: -3}}>{txt}</div></div>
    <div style={{height: 6, width: `${u * 100}%`, background: AMAR, margin: align === 'left' ? '4px 0 12px' : '4px 0 12px auto'}} />
    <div style={{overflow: 'hidden'}}><div style={{transform: `translateY(${(1 - interpolate(t, [0.15, 0.6], [0, 1], {...cl, easing: OUT})) * 110}%)`, fontFamily: SANS, fontWeight: 800, fontSize: 40, color: AMAR, textShadow: sombra, letterSpacing: 2}}>{sub}</div></div>
  </div>;
};
const Sub: React.FC<{txt: string; clave: string; t: number}> = ({txt, clave, t}) => {
  const ws = txt.split(' ');
  if (t < 0) return null;
  return <div style={{position: 'absolute', left: 0, right: 0, top: 930, textAlign: 'center'}}>
    <span style={{background: 'rgba(8,10,16,0.72)', padding: '10px 26px 8px', borderRadius: 10}}>
      {ws.filter((_, k) => t >= k * 0.22).map((w, k) => <span key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 52, color: w === clave ? AMAR : '#fff', marginLeft: k ? 14 : 0}}>{w}</span>)}
    </span></div>;
};
const Hud: React.FC<{n: number; tema: string}> = ({n, tema}) => <>
  <div style={{position: 'absolute', left: 56, top: 44, display: 'flex', alignItems: 'center', gap: 16}}>
    <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 30, color: '#111', background: AMAR, padding: '6px 14px 2px', borderRadius: 4}}>#{n}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 26, color: '#fff', textShadow: sombra, letterSpacing: 3}}>{tema}</div>
  </div>
  <div style={{position: 'absolute', right: 56, top: 52, display: 'flex', gap: 5}}>
    {Array.from({length: 20}).map((_, k) => <div key={k} style={{width: 18, height: 6, borderRadius: 3, background: k < 20 - n ? 'rgba(255,255,255,0.9)' : k === 20 - n ? AMAR : 'rgba(255,255,255,0.25)'}} />)}
  </div>
</>;

// ---------- cortinilla entre datos (1,7 s) ----------
const Cortinilla: React.FC<{t: number; de: number; a: number; titulo: string; zona: string; v?: number}> = ({t: t0, de, a, titulo, zona, v = 0}) => {
  const t = t0 * 1.7 / 1.3;   // misma animación, comprimida a 1,3 s
  if (t < 0 || t > 1.7) return null;
  const entra = interpolate(t, [0, 0.38], [0, 1], {...cl, easing: IO}), sale = interpolate(t, [1.3, 1.7], [0, 1], {...cl, easing: IO});
  const rueda = interpolate(t, [0.38, 0.75], [0, 1], {...cl, easing: OUT});   // el contador baja de «de» a «a»
  const tit = interpolate(t, [0.6, 0.95], [0, 1], {...cl, easing: OUT}), linea = interpolate(t, [0.5, 0.95], [0, 1], {...cl, easing: OUT});
  const D = (n: number) => String(n).padStart(2, '0');
  return <AbsoluteFill style={{pointerEvents: 'none'}}>
    {/* paneles en diagonal: acento amarillo fino delante, azul noche detrás */}
    {v === 1 && Array.from({length: 6}).map((_, k) => {   // variante B: barras verticales que caen escalonadas
      const e = interpolate(t, [k * 0.04, k * 0.04 + 0.34], [0, 1], {...cl, easing: IO}), s = interpolate(t, [1.3 + k * 0.03, 1.62 + k * 0.016], [0, 1], {...cl, easing: IO});
      return <div key={'b' + k} style={{position: 'absolute', left: k * 320, width: 322, top: 0, height: 1080, background: AZUL, borderBottom: `10px solid ${AMAR}`, boxShadow: '0 10px 40px rgba(0,0,0,0.5)', transform: `translateY(${(-100 + 100 * e - 100 * s)}%)`}} />;
    })}
    {v === 0 && [[AMAR, 0, 0.06], [AZUL, 0.05, 0]].map(([c, retraso], k) => {
      const e = interpolate(t, [retraso as number, (retraso as number) + 0.38], [0, 1], {...cl, easing: IO}), s = interpolate(t, [1.3 + (k ? 0 : 0.05), 1.7], [0, 1], {...cl, easing: IO});
      return <div key={k} style={{position: 'absolute', top: -300, bottom: -300, left: '-30%', width: '160%', background: c as string, transform: `translateX(${(-110 + 110 * e + 110 * s)}%) skewX(-14deg)`,
        boxShadow: k ? '0 0 80px rgba(0,0,0,0.6)' : 'none'}} />;
    })}
    {/* contenido sobre el panel */}
    <AbsoluteFill style={{transform: `translateX(${sale * 70}%)`, opacity: interpolate(t, [0.3, 0.4], [0, 1], cl)}}>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 30% 50%, rgba(255,210,63,0.10) 0%, rgba(0,0,0,0) 55%)'}} />
      <div style={{position: 'absolute', left: 210, top: 300, display: 'flex', alignItems: 'flex-end', gap: 50}}>
        <div>
          <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 30, color: AMAR, letterSpacing: 10, marginBottom: 6}}>DATO</div>
          <div style={{height: 330, overflow: 'hidden', display: 'flex'}}>
            {[0, 1].map(p => {const d1 = D(de)[p], d2 = D(a)[p]; const mueve = d1 !== d2;
              return <div key={p} style={{transform: `translateY(${mueve ? -rueda * 330 : 0}px)`}}>
                <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 330, lineHeight: '330px', color: '#fff', letterSpacing: -12, height: 330}}>{d1}</div>
                <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 330, lineHeight: '330px', color: '#fff', letterSpacing: -12, height: 330}}>{d2}</div>
              </div>;})}
          </div>
        </div>
        <div style={{paddingBottom: 46}}>
          <div style={{height: 6, width: 620 * linea, background: AMAR, marginBottom: 22}} />
          <div style={{overflow: 'hidden', width: 900}}><div style={{transform: `translateY(${(1 - tit) * 105}%)`, fontFamily: SANS, fontWeight: 800, fontSize: 72, lineHeight: 1.05, color: '#fff'}}>{titulo}</div></div>
          <div style={{overflow: 'hidden', marginTop: 14}}><div style={{transform: `translateY(${(1 - interpolate(t, [0.75, 1.05], [0, 1], {...cl, easing: OUT})) * 105}%)`, fontFamily: MONO, fontWeight: 800, fontSize: 28, color: 'rgba(255,255,255,0.65)', letterSpacing: 4}}>{zona}</div></div>
        </div>
      </div>
      {/* grano fino */}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: 0.08, mixBlendMode: 'screen'}}><filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.85" seed={Math.floor(t * 30)} /></filter><rect width="1920" height="1080" filter="url(#g)" /></svg>
    </AbsoluteFill>
  </AbsoluteFill>;
};

export const Demo20c: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS;
  const C1 = 3.0, G1 = C1 + 1.1, E1 = G1 + 2.2, C2 = 17.0, G2 = C2 + 1.1, E2 = G2 + 2.2, FIN = 26;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.08)'}}>
    {t < C1 + 0.5 && <AbsoluteFill><Escena src="hq_arbol.jpg" t={t} d={C1 + 0.5} z0={1.0} z1={1.06} /><Hud n={15} tema="EL ÁRBOL DUEÑO DE SÍ MISMO" /><Sub t={t - 0.3} txt="y desde entonces nadie puede talarlo" clave="nadie" /></AbsoluteFill>}
    <Globo t={t - G1} d={2.3} lon={-111.75} lat={38.52} nombre="PANDO · UTAH" desde={[-30, 30]} />
    {t >= E1 - 0.05 && t < C2 + 0.5 && (() => {const u = t - E1; return <AbsoluteFill>
      <Escena src="hq_centralia.jpg" t={u} d={C2 + 0.5 - E1} z0={1.1} z1={1.0} ox={40} />
      <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 45%)'}} />
      <Hud n={14} tema="EL BOSQUE QUE ES UN SOLO SER VIVO" />
      <Cifra t={u - 0.4} d={5.0} txt="" num={47000} sub="TRONCOS · UNA SOLA RAÍZ" x={110} y={330} />
      <Tarjeta src="06_1.jpg" t={u - 0.9} d={4.5} x={1180} y={190} w={600} h={380} pie="PANDO, UTAH (EE. UU.)" cred="L. Oditt · CC BY-SA 4.0" rot={2} />
      <Cifra t={u - 5.6} d={5.2} txt="" num={2400} sub="AÑOS EN UN PANTANO" x={110} y={330} />
      <Tarjeta src="04_0.jpg" t={u - 5.9} d={4.9} x={1200} y={170} w={540} h={420} pie="EL HOMBRE DE TOLLUND" cred="S. Rosborn · dominio público" rot={-2} />
      <div style={{position: 'absolute', left: 1200, top: 170}}><Circulo t={u - 7.0} x={260} y={200} r={95} /></div>
      <Sub t={u - 0.2} txt="un bosque entero que en realidad es UN solo ser vivo" clave="UN" />
    </AbsoluteFill>;})()}
    <Globo t={t - G2} d={2.3} lon={-40} lat={70} nombre="OCÉANO ÁRTICO" desde={[-111, 38]} />
    {t >= E2 - 0.05 && (() => {const u = t - E2; return <AbsoluteFill>
      <Escena src="hq_arbol.jpg" t={u} d={6} z0={1.12} z1={1.04} ox={70} />
      <AbsoluteFill style={{background: 'linear-gradient(270deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 45%)'}} />
      <Hud n={13} tema="EL TIBURÓN DE 400 AÑOS" />
      <Tarjeta src="13_0.jpg" t={u - 0.4} d={5} x={140} y={200} w={620} h={380} pie="TIBURÓN DE GROENLANDIA" cred="NOAA · dominio público" lado={-1} rot={-2} />
      <Cifra t={u - 0.8} d={4.8} txt="" num={400} pre="~" sub="AÑOS DE VIDA" x={110} y={330} align="right" />
    </AbsoluteFill>;})()}
    {t >= C1 && t < C1 + 1.3 && <Cortinilla t={t - C1} de={15} a={14} titulo="El bosque que es un solo ser vivo" zona="UTAH · ESTADOS UNIDOS" />}
    {t >= C2 && t < C2 + 1.3 && <Cortinilla t={t - C2} de={14} a={13} titulo="El tiburón que vive 400 años" zona="OCÉANO ÁRTICO" v={1} />}
    </AbsoluteFill>
    {/* acabado común: viñeta + grano */}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.35) 100%)'}} />
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: 0.06, mixBlendMode: 'overlay'}}><filter id="gg"><feTurbulence type="fractalNoise" baseFrequency="0.9" seed={f % 50} /></filter><rect width="1920" height="1080" filter="url(#gg)" /></svg>
    <div style={{position: 'absolute', right: 30, bottom: 20, fontFamily: MONO, fontWeight: 800, fontSize: 20, color: 'rgba(255,255,255,0.5)'}}>DEMO 3 · capítulos de YouTube: 00:00 Intro · 00:15 #20 …</div>
    {/* música + efectos */}
    <Audio src={staticFile('datos20/musica.wav')} volume={(fr) => interpolate(fr / FPS, [0, 1, FIN - 1.5, FIN], [0, 0.55, 0.55, 0], cl)} />
    {[[C1 - 0.05, 'whoosh-fast-medium', 0.7], [C1 + 0.3, 'cinematic-drum-big', 0.55], [C1 + 0.95, 'whoosh-medium-medium', 0.45], [G1 + 0.1, 'reverse-whoosh-medium-soft', 0.5], [G1 + 1.5, 'impact-deep-hard', 0.5],
      [E1 + 0.9, 'swipe-fast-soft', 0.4], [E1 + 5.9, 'swipe-fast-soft', 0.4], [E1 + 7.0, 'swipe-fast-soft', 0.25],
      [C2 - 0.05, 'whoosh-fast-medium', 0.7], [C2 + 0.3, 'cinematic-metal-big', 0.45], [C2 + 0.95, 'whoosh-medium-medium', 0.45], [G2 + 0.1, 'reverse-whoosh-medium-soft', 0.5], [G2 + 1.5, 'impact-deep-hard', 0.5], [E2 + 0.4, 'swipe-fast-soft', 0.4]].map(([a, n, v], k) =>
      <Sequence key={k} from={Math.max(0, Math.round((a as number) * FPS))}><Audio src={staticFile(`datos20/sfx/${n}.wav`)} volume={v as number} /></Sequence>)}
  </AbsoluteFill>;
};
