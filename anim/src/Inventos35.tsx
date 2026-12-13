// @ts-nocheck
// Vídeo 35 «16 inventos descubiertos por error» — formato largo 16:9 (~10:00). Generado con motor/d35/hacer_tsx.py a partir de Datos20.tsx. Tiempos en datos35.json (motor/d35/tiempos.py:
// provisionales sin voz; con videos/34-20-datos/voz_eleven/bloqueN.mp3, reales con whisper). Escenas: fijas de Blender
// (motor/d20, copiadas a public/datos20/esc) con empuje lento; fotos reales en tarjetas; globo; cifras; cortinillas.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing, Loop} from 'remotion';
import {FPS, AMAR, AZUL, SANS, MONO, cl, IO, OUT, sombra, Escena, Tarjeta, Globo, Cifra, Hud, Cortinilla} from './d20/comun';
import {Intro20} from './Intro20';
import T from './datos35.json';

// ---------- contenido de cada dato ----------
type Foto = {src: string; pie: string; cred: string};
type Cf = {w: string; sub: string; num?: number; pre?: string; txt?: string};
export const DATOS: Record<string, {tema: string; zona: string; lugar?: [number, number, string]; esc: string[]; fotos: Foto[]; cifras: Cf[]}> = {
  '16': {tema: 'El muelle que bajaba escaleras', zona: 'FILADELFIA · 1943', lugar: [-75.16, 39.95, 'FILADELFIA'], esc: ['a', 'b'],
    fotos: [{src: 'v35/16_0.jpg', pie: 'EL SLINKY', cred: 'R. McLassus · CC BY-SA 3.0'}, {src: 'v35/16_1.jpg', pie: 'UN SLINKY DE COLORES', cred: 'Fitrah 9131 · CC BY 4.0'}], cifras: [{w: '400', sub: 'VENDIDOS EN 90 MINUTOS', num: 400}]},
  '15': {tema: 'Los copos que salieron de un descuido', zona: 'BATTLE CREEK · MICHIGAN', lugar: [-85.18, 42.32, 'BATTLE CREEK · MICHIGAN'], esc: ['a', 'b'],
    fotos: [{src: 'v35/15_1.jpg', pie: 'EL BALNEARIO DE BATTLE CREEK', cred: 'Gage Printing Co. · dominio público'}, {src: 'v35/15_0.jpg', pie: 'EL EDIFICIO, HOY', cred: 'Battle Creek CVB · CC BY 2.0'}], cifras: []},
  '14': {tema: 'El limpiador que acabó en juguete', zona: 'CINCINNATI · OHIO', lugar: [-84.51, 39.10, 'CINCINNATI'], esc: ['a', 'b'],
    fotos: [{src: 'v35/14_0.jpg', pie: 'PLAY-DOH', cred: 'L. D. Moore · CC BY 4.0'}, {src: 'v35/14_1.jpg', pie: 'UN BOTE DE PLAY-DOH', cred: 'OliviaRigby · CC BY 4.0'}], cifras: [{w: '1956', sub: 'SALE A LA VENTA', txt: '1956'}]},
  '13': {tema: 'El cristal que no se deshace', zona: 'PARÍS · 1903', lugar: [2.35, 48.86, 'PARÍS'], esc: ['a', 'b'],
    fotos: [{src: 'v35/13_0.jpg', pie: 'VIDRIO LAMINADO ROTO', cred: 'Wolfmann · CC BY-SA 4.0'}], cifras: [{w: '1903', sub: 'EL MATRAZ QUE NO SE ROMPIÓ', txt: '1903'}]},
  '12': {tema: 'Las manos sin lavar más dulces', zona: 'BALTIMORE · EE. UU.', lugar: [-76.62, 39.29, 'BALTIMORE'], esc: ['a', 'b'],
    fotos: [{src: 'v35/12_1.jpg', pie: 'SACARINA DE LOS AÑOS 50', cred: 'R. H. Nilsson · CC BY 4.0'}], cifras: [{w: '300', sub: 'VECES MÁS DULCE QUE EL AZÚCAR', num: 300, pre: '×'}]},
  '11': {tema: 'El gas que se volvió sartén', zona: 'DELAWARE · EE. UU.', lugar: [-75.55, 39.74, 'DELAWARE'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '1938', sub: 'NACE EL TEFLÓN', txt: '1938'}]},
  '10': {tema: 'El color que buscaba una medicina', zona: 'LONDRES · 1856', lugar: [-0.13, 51.5, 'LONDRES'], esc: ['a', 'b'],
    fotos: [{src: 'v35/10_0.jpg', pie: 'WILLIAM HENRY PERKIN', cred: 'autor desconocido · dominio público'}, {src: 'v35/10_1.jpg', pie: 'PERKIN, AÑOS DESPUÉS', cred: 'Elliot & Fry · dominio público'}], cifras: [{w: '18', sub: 'AÑOS TENÍA PERKIN', txt: '18'}]},
  '09': {tema: 'El pegamento que nadie quería', zona: 'KODAK · 1942', esc: ['a', 'b'],
    fotos: [{src: 'v35/09_1.jpg', pie: 'CIANOACRILATO', cred: 'A. V. Schekinov · CC BY-SA 4.0'}], cifras: []},
  '08': {tema: 'Los cardos que inventaron el velcro', zona: 'SUIZA · 1941', lugar: [6.63, 46.52, 'SUIZA'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '10', sub: 'AÑOS PARA COPIARLO', txt: '10'}]},
  '07': {tema: 'La estufa que hizo los neumáticos', zona: 'MASSACHUSETTS · 1839', lugar: [-71.15, 42.48, 'WOBURN · MASSACHUSETTS'], esc: ['a', 'b'],
    fotos: [{src: 'v35/07_0.jpg', pie: 'CHARLES GOODYEAR', cred: 'M. B. Brady · dominio público'}], cifras: [{w: '1839', sub: 'NACE LA VULCANIZACIÓN', txt: '1839'}]},
  '06': {tema: 'El pegamento que no pegaba', zona: '3M · MINNESOTA', lugar: [-93.09, 44.95, 'SAINT PAUL · MINNESOTA'], esc: ['a', 'b'],
    fotos: [{src: 'v35/06_0.jpg', pie: 'UN PÓSIT', cred: 'Bladner32 · CC BY-SA 4.0'}], cifras: [{w: '1980', sub: 'SALEN A LA VENTA', txt: '1980'}]},
  '05': {tema: 'La chocolatina derretida', zona: 'RAYTHEON · 1945', esc: ['a', 'b'],
    fotos: [{src: 'v35/05_0.jpg', pie: 'UN RADARANGE DE LOS AÑOS 50', cred: 'Acroterion · CC BY-SA 4.0'}, {src: 'v35/05_1.jpg', pie: 'EN LA COCINA DE UN BARCO', cred: 'Acroterion · CC BY-SA 4.0'}], cifras: [{w: '1945', sub: 'PIDEN LA PATENTE', txt: '1945'}]},
  '04': {tema: 'La luz que atravesaba la piel', zona: 'WURZBURGO · ALEMANIA', lugar: [9.93, 49.79, 'WURZBURGO'], esc: ['a', 'b'],
    fotos: [{src: 'v35/04_0.jpg', pie: 'LA MANO DE ANNA BERTHA, 1895', cred: 'W. Röntgen · dominio público'}, {src: 'v35/04_1.jpg', pie: 'WILHELM RÖNTGEN', cred: 'E. Hanfstaengl · dominio público'}], cifras: [{w: '1895', sub: 'LOS RAYOS X', txt: '1895'}, {w: '1901', sub: 'PRIMER NOBEL DE FÍSICA', txt: '1901'}]},
  '03': {tema: 'La pieza equivocada que salva vidas', zona: 'BUFFALO · NUEVA YORK', lugar: [-78.88, 42.89, 'BUFFALO'], esc: ['a', 'b'],
    fotos: [], cifras: [{w: '1956', sub: 'LA RESISTENCIA EQUIVOCADA', txt: '1956'}]},
  '02': {tema: 'El moho de las vacaciones', zona: 'LONDRES · 1928', lugar: [-0.17, 51.52, 'LONDRES'], esc: ['a', 'b'],
    fotos: [{src: 'v35/02_0.jpg', pie: 'ALEXANDER FLEMING EN SU LABORATORIO', cred: 'fotógrafo oficial · dominio público'}], cifras: [{w: '1928', sub: 'NACE LA PENICILINA', txt: '1928'}]},
  '01': {tema: 'Las palomas y el Big Bang', zona: 'HOLMDEL · NUEVA JERSEY', lugar: [-74.18, 40.39, 'HOLMDEL · NUEVA JERSEY'], esc: ['a', 'b'],
    fotos: [{src: 'v35/01_1.jpg', pie: 'LA ANTENA DE HOLMDEL', cred: 'NASA · dominio público'}], cifras: [{w: '1964', sub: 'EL ECO DEL BIG BANG', txt: '1964'}]},
};
const GANCHO = ['05_b', '15_b', '02_a', '01_a'];

const P = T.partes; const PRE = 0.3;   // la cortinilla empieza 1,0 s antes de la voz del dato
const id2 = (id: string) => id.padStart(2, '0');
const limpio = (w: string) => w.replace(/[.,:;…?!¿¡«»"]/g, '');

// subtítulos: grupos de hasta 6 palabras (cortes en la puntuación); palabras con cifras en amarillo
const grupos = (ws) => {const g = []; let cur = [];
  ws.forEach((w, k) => {cur.push(w); if (cur.length >= 6 || /[.,:;…?!]$/.test(w.w) || k === ws.length - 1) {g.push(cur); cur = [];}}); return g;};
const Subs: React.FC<{p: any; t: number}> = ({p, t}) => {
  const gs = grupos(p.words); const g = gs.find((g, k) => t >= g[0].a - 0.05 && t < (gs[k + 1] ? gs[k + 1][0].a - 0.05 : g[g.length - 1].b + 0.6));
  if (!g) return null;
  return <div style={{position: 'absolute', left: 0, right: 0, bottom: 70, textAlign: 'center'}}>
    <span style={{background: 'rgba(8,10,16,0.66)', padding: '10px 26px 8px', borderRadius: 10, boxDecorationBreak: 'clone'}}>
      {g.filter(w => t >= w.a - 0.04).map((w, k) => <span key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 46, color: /\d/.test(w.w) ? AMAR : '#fff', marginLeft: k ? 12 : 0}}>{w.w}</span>)}
    </span></div>;
};

// una escena de Blender: fundido de 0,4 s; empuje alterno
const Plano: React.FC<{src: string; t: number; d: number; k: number}> = ({src, t, d, k}) => {
  if (t < -0.4 || t > d + 0.4) return null;
  const o = interpolate(t, [-0.4, 0, d, d + 0.4], [0, 1, 1, 0], cl);
  const z = k % 2 ? [1.1, 1.0] : [1.0, 1.08];
  return <AbsoluteFill style={{opacity: o}}><Escena src={src} t={t + 0.4} d={d + 0.8} z0={z[0]} z1={z[1]} ox={k % 3 === 2 ? 35 : 55} /></AbsoluteFill>;
};

const Dato: React.FC<{p: any; t: number}> = ({p, t}) => {
  const D = DATOS[id2(p.id)]; const n = parseInt(p.id); const d = p.fin - p.ini + 0.45; const u = t - p.ini;
  const g0 = D.lugar ? 2.4 : 0; const ini = 0.15 + g0, dd = (d - ini) / D.esc.length;
  const cifras = D.cifras.map(c => ({...c, at: (p.words.find(w => limpio(w.w) === limpio(c.w)) || {a: p.ini + d * 0.5}).a - p.ini}));
  const lado = n % 2 ? 1 : -1;
  return <AbsoluteFill>
    {D.esc.map((s, k) => <Plano key={k} src={`v35/esc/${id2(p.id)}_${s}_h.jpg`} t={u - ini - k * dd} d={dd} k={k + n} />)}
    <AbsoluteFill style={{background: `linear-gradient(${lado > 0 ? 90 : 270}deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 45%)`}} />
    {D.lugar && <Globo t={u - 0.1} d={g0 + 0.3} lon={D.lugar[0]} lat={D.lugar[1]} nombre={D.lugar[2]} desde={[D.lugar[0] - 60, D.lugar[1] * 0.3 + 10]} />}
    {u > g0 && <Hud n={n} tema={D.tema.toUpperCase()} />}
    {D.fotos.map((f, k) => {const a = d * (k ? 0.64 : 0.32), du = Math.min(5.5, d * 0.27);
      return <Tarjeta key={k} src={f.src} t={u - a} d={du} x={(k % 2 ? -lado : lado) > 0 ? 1160 : 150} y={170} w={600} h={400} pie={f.pie} cred={f.cred} lado={(k % 2 ? -lado : lado) as 1 | -1} rot={k % 2 ? 2 : -2} />;})}
    {cifras.map((c, k) => <Cifra key={k} t={u - c.at + 0.2} d={4.2} txt={c.txt || ''} num={c.num} pre={c.pre} sub={c.sub} x={110} y={330} align={lado > 0 ? 'left' : 'right'} />)}
  </AbsoluteFill>;
};

// gancho inicial: cortes rápidos + título
const Gancho: React.FC<{p: any; t: number}> = ({p, t}) => {
  const frases = []; let cur = [];
  p.words.forEach(w => {cur.push(w); if (/[.…]$/.test(w.w)) {frases.push(cur); cur = [];}}); if (cur.length) frases.push(cur);
  const k = Math.max(0, frases.findIndex((f, i) => t < (frases[i + 1] ? frases[i + 1][0].a : 1e9)));
  const a = k ? frases[k][0].a : 0, b = frases[k + 1] ? frases[k + 1][0].a : p.fin + 0.45;
  const tit = interpolate(t, [frases[frases.length - 1][0].a, frases[frases.length - 1][0].a + 0.5], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill>
    <Escena src={`v35/esc/${GANCHO[Math.min(k, GANCHO.length - 1)]}_h.jpg`} t={t - a} d={b - a} z0={1.12} z1={1.0} />
    <AbsoluteFill style={{background: `rgba(0,0,0,${0.15 + 0.4 * tit})`}} />
    {tit > 0 && <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', transform: `scale(${0.92 + 0.08 * tit})`, opacity: tit}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 210, color: AMAR, lineHeight: 0.9, textShadow: sombra, letterSpacing: -6}}>16 INVENTOS</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 84, color: '#fff', textShadow: sombra, marginTop: 10}}>DESCUBIERTOS POR ERROR</div></AbsoluteFill>}
  </AbsoluteFill>;
};

// frase de retención: fondo desenfocado del dato siguiente + texto grande
const Reten: React.FC<{p: any; t: number; sig: string}> = ({p, t, sig}) => {
  const u = interpolate(t - p.ini, [0, 0.5], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill>
    <AbsoluteFill style={{filter: 'blur(14px) brightness(0.45)', transform: 'scale(1.1)'}}><Img src={staticFile(`datos20/v35/esc/${sig}_h.jpg`)} style={{width: 1920, height: 1080}} /></AbsoluteFill>
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', padding: 160}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 78, lineHeight: 1.15, color: '#fff', textAlign: 'center', textShadow: sombra, opacity: u, transform: `translateY(${(1 - u) * 30}px)`}}>
        {p.words.map((w, k) => <span key={k} style={{opacity: t >= w.a - 0.05 ? 1 : 0.15, color: /pero|error|nadie/i.test(w.w) ? AMAR : '#fff'}}>{w.w} </span>)}
      </div></AbsoluteFill>
  </AbsoluteFill>;
};

const Cierre: React.FC<{p: any; t: number}> = ({p, t}) => {
  const u = interpolate(t - p.ini, [0, 0.8], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #172238 0%, #04060a 70%)', alignItems: 'center', justifyContent: 'center'}}>
    <Img src={staticFile('datos20/logo.png')} style={{width: 260, height: 260, opacity: u, transform: `scale(${0.85 + 0.15 * u}) rotate(${(1 - u) * -40}deg)`, filter: 'drop-shadow(0 0 40px rgba(255,210,63,0.35))'}} />
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 92, color: '#fff', marginTop: 40, opacity: u, textShadow: sombra}}>¿CUÁL TE HA SORPRENDIDO MÁS?</div>
    <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 34, color: AMAR, marginTop: 18, letterSpacing: 6, opacity: interpolate(t - p.ini, [1.2, 1.8], [0, 1], cl)}}>TE LEO EN LOS COMENTARIOS</div>
  </AbsoluteFill>;
};

export const DUR35 = T.total;
export const Inventos35: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS;
  const g = P[0]; const iI = g.fin + 0.45, iF = iI + T.intro;
  const datos = P.filter(p => /^\d+$/.test(p.id));
  const actual = P.find((p, k) => t >= (/^\d+$/.test(p.id) ? p.ini - PRE - 0.7 : p.ini) && t < (P[k + 1] ? (/^\d+$/.test(P[k + 1].id) ? P[k + 1].ini - PRE - 0.7 : P[k + 1].ini) : 1e9));
  const sigDe = (p) => {const k = P.indexOf(p); const n = P.slice(k + 1).find(q => /^\d+$/.test(q.id)); return n ? `${id2(n.id)}_${DATOS[id2(n.id)].esc[0]}` : '01_a';};
  const voz = T.audios.length > 0;
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.08)'}}>
      {actual && actual.id === 'gancho' && t < iI && <Gancho p={actual} t={t} />}
      {actual && /^\d+$/.test(actual.id) && <Dato p={actual} t={t} />}
      {actual && actual.id === 'gancho_ret' && <Reten p={actual} t={t} sig={sigDe(actual)} />}
      {actual && actual.id === 'cierre' && <Cierre p={actual} t={t} />}
      {datos.map((p, k) => {const c0 = p.ini - PRE - 1.0; const prev = k ? parseInt(datos[k - 1].id) : 17;
        return t >= c0 && t < c0 + 1.3 ? <Cortinilla key={p.id} t={t - c0} de={prev} a={parseInt(p.id)} titulo={DATOS[id2(p.id)].tema} zona={DATOS[id2(p.id)].zona} v={k % 2} /> : null;})}
      {actual && actual.id !== 'cierre' && actual.id !== 'gancho_ret' && !(t >= iI && t < iF) && <Subs p={actual} t={t} />}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.35) 100%)'}} />
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: 0.05, mixBlendMode: 'overlay'}}><filter id="gg"><feTurbulence type="fractalNoise" baseFrequency="0.9" seed={f % 50} /></filter><rect width="1920" height="1080" filter="url(#gg)" /></svg>
    {/* barra de progreso fina abajo */}
    <div style={{position: 'absolute', left: 0, bottom: 0, height: 5, width: `${(t / T.total) * 100}%`, background: AMAR, opacity: 0.85}} />
    {/* intro del canal tras el gancho */}
    <Sequence from={Math.round(iI * FPS)} durationInFrames={Math.round(T.intro * FPS)}><Intro20 /></Sequence>
    {/* voz (bloques de ElevenLabs, recortados por partes) */}
    {voz && P.filter(p => p.real).map((p, k) => <Sequence key={'v' + k} from={Math.round(p.ini * FPS)} durationInFrames={Math.round((p.a1 - p.a0) * FPS)}>
      <Audio src={staticFile(`datos20/v35/voz_b${p.bloque}.wav`)} startFrom={Math.round(p.a0 * FPS)} volume={(fr) => {const n = Math.round((p.a1 - p.a0) * FPS); return interpolate(fr, [0, 2, n - 2, n], [0, 1, 1, 0], cl);}} /></Sequence>)}
    {/* música: baja con la voz, sube en cortinillas; se calla en la intro */}
    <Loop durationInFrames={210 * FPS}><Audio src={staticFile('datos20/musica.wav')} startFrom={15 * FPS} volume={(fr) => {const tt = f / FPS; const LM = 210 * FPS; const sm = interpolate(fr % LM, [0, 12, LM - 12, LM], [0, 1, 1, 0], cl);
      if (tt >= iI - 0.3 && tt < iF) return 0; const en = P.some(p => tt >= p.ini && tt < p.fin); return sm * (voz ? (en ? 0.16 : 0.4) : 0.4);}} /></Loop>
    {datos.map((p, k) => {const c0 = p.ini - PRE - 1.0; const D = DATOS[id2(p.id)]; const fx = [[c0 - 0.05, 'whoosh-fast-medium', 0.6], [c0 + 0.25, k % 2 ? 'cinematic-metal-big' : 'cinematic-drum-big', 0.45], [c0 + 1.0, 'whoosh-medium-medium', 0.4]];
      if (D.lugar) fx.push([p.ini + 0.0, 'reverse-whoosh-medium-soft', 0.4], [p.ini + 1.75, 'impact-deep-hard', 0.4]);
      const d = p.fin - p.ini + 0.45; D.fotos.forEach((_, j) => fx.push([p.ini + d * (j ? 0.64 : 0.32), 'swipe-fast-soft', 0.35]));
      D.cifras.forEach(c => {const w = p.words.find(w => limpio(w.w) === limpio(c.w)); if (w) fx.push([w.a - 0.15, 'boom-hit-soft', 0.45]);});
      return fx.map(([a, n, v], j) => <Sequence key={p.id + '_' + j} from={Math.max(0, Math.round(a * FPS))} durationInFrames={Math.round(4 * FPS)}><Audio src={staticFile(`datos20/sfx/${n}.wav`)} volume={v} /></Sequence>);})}
  </AbsoluteFill>;
};
