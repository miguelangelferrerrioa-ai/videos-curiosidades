// @ts-nocheck
// Vídeo 34 «20 datos que no sabías» — formato largo 16:9 (~9:40). Tiempos en datos20.json (motor/d20/tiempos.py:
// provisionales sin voz; con videos/34-20-datos/voz_eleven/bloqueN.mp3, reales con whisper). Escenas: fijas de Blender
// (motor/d20, copiadas a public/datos20/esc) con empuje lento; fotos reales en tarjetas; globo; cifras; cortinillas.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing, Loop} from 'remotion';
import {FPS, AMAR, AZUL, SANS, MONO, cl, IO, OUT, sombra, Escena, Tarjeta, Globo, Cifra, Hud, Cortinilla} from './d20/comun';
import {Intro20} from './Intro20';
import T from './datos20.json';

// ---------- contenido de cada dato ----------
type Foto = {src: string; pie: string; cred: string};
type Cf = {w: string; sub: string; num?: number; pre?: string; txt?: string};
export const DATOS: Record<string, {tema: string; zona: string; lugar?: [number, number, string]; esc: string[]; fotos: Foto[]; cifras: Cf[]}> = {
  '20': {tema: 'La tormenta solar de 1859', zona: 'EL SOL · LA TIERRA', lugar: [-71.06, 42.36, 'BOSTON · PORTLAND'], esc: ['a', 'b', 'c'],
    fotos: [{src: '20_0.jpg', pie: 'DIBUJO DE CARRINGTON, 1859', cred: 'R. C. Carrington · dominio público'}], cifras: [{w: '1859', sub: 'LA TORMENTA DE CARRINGTON', txt: '1859'}]},
  '19': {tema: 'El pueblo dentro de un edificio', zona: 'WHITTIER · ALASKA', lugar: [-148.68, 60.77, 'WHITTIER · ALASKA'], esc: ['a', 'b', 'c'],
    fotos: [{src: '19_0.jpg', pie: 'BEGICH TOWERS, WHITTIER', cred: 'sf-dvs · CC BY 2.0'}, {src: '19_1.jpg', pie: 'LA TORRE EN INVIERNO', cred: 'Q. Soloviev · CC BY 4.0'}], cifras: [{w: '14', sub: 'PLANTAS · CASI TODO EL PUEBLO', txt: '14'}]},
  '18': {tema: 'La cucharadita de mil millones de toneladas', zona: 'ESTRELLAS DE NEUTRONES', esc: ['a', 'b', 'c'],
    fotos: [{src: '18_0.jpg', pie: 'ESTRELLA DE NEUTRONES (ILUSTRACIÓN)', cred: 'NASA/CXC/M. Weiss · dominio público'}], cifras: [{w: '20', sub: 'KILÓMETROS DE DIÁMETRO', txt: '20 KM'}, {w: '1.000.000.000', sub: 'TONELADAS · UNA CUCHARADITA', txt: '1.000 MILLONES'}]},
  '17': {tema: 'El animal que sobrevivió al espacio', zona: 'TARDÍGRADOS', esc: ['a', 'b', 'c'],
    fotos: [{src: '17_0.jpg', pie: 'TARDÍGRADO AL MICROSCOPIO', cred: 'DSparrow14 · CC BY-SA 4.0'}, {src: '17_1.jpg', pie: 'MILNESIUM TARDIGRADUM', cred: 'Schokraie et al. · CC BY 2.5'}], cifras: [{w: '10', sub: 'DÍAS AL VACÍO DEL ESPACIO', txt: '10'}]},
  '16': {tema: 'El pollo que vivió sin cabeza', zona: 'FRUITA · COLORADO', lugar: [-108.73, 39.16, 'FRUITA · COLORADO'], esc: ['a', 'c'],
    fotos: [], cifras: [{w: '18', sub: 'MESES SIN CABEZA', txt: '18'}]},
  '15': {tema: 'Los cuervos que no olvidan una cara', zona: 'SEATTLE · EE. UU.', lugar: [-122.31, 47.66, 'SEATTLE'], esc: ['a', 'b'],
    fotos: [{src: '15_0.jpg', pie: 'CUERVO AMERICANO', cred: 'G. Leggett · CC BY-SA 4.0'}, {src: '15_1.jpg', pie: 'CUERVO EN VUELO', cred: 'C. J. Sharp · CC BY-SA 4.0'}], cifras: []},
  '14': {tema: 'El pueblo partido por una frontera', zona: 'BAARLE · BÉLGICA / PAÍSES BAJOS', lugar: [4.93, 51.44, 'BAARLE'], esc: ['a', 'b', 'c'],
    fotos: [{src: '14_1.jpg', pie: 'LA FRONTERA EN EL SUELO', cred: 'Kayfabebaale · CC BY 4.0'}, {src: '14_0.jpg', pie: 'LOS ENCLAVES DE BAARLE', cred: 'Sgef1211 · CC BY-SA 4.0'}], cifras: [{w: '22', sub: 'TROCITOS DE BÉLGICA', txt: '22'}]},
  '13': {tema: 'El tiburón que vive 400 años', zona: 'OCÉANO ÁRTICO', lugar: [-40, 70, 'OCÉANO ÁRTICO'], esc: ['a', 'b'],
    fotos: [{src: '13_0.jpg', pie: 'TIBURÓN DE GROENLANDIA', cred: 'NOAA · dominio público'}, {src: '13_1.jpg', pie: 'SOMNIOSUS MICROCEPHALUS', cred: 'dominio público'}], cifras: [{w: '400', sub: 'AÑOS DE VIDA', num: 400, pre: '~'}]},
  '12': {tema: 'La guerra que ganaron los emús', zona: 'AUSTRALIA OCCIDENTAL', lugar: [118.5, -31.0, 'AUSTRALIA OCCIDENTAL'], esc: ['c', 'a', 'b'],
    fotos: [{src: '12_1.jpg', pie: 'LA «GUERRA DEL EMÚ», 1932', cred: 'autor desconocido · dominio público'}, {src: '12_0.jpg', pie: 'LA PRENSA DE LA ÉPOCA', cred: 'dominio público'}], cifras: [{w: '20.000', sub: 'EMÚS', num: 20000}, {w: '10.000', sub: 'BALAS DISPARADAS', num: 10000}]},
  '11': {tema: 'Las abejas reconocen caras', zona: 'ABEJAS', esc: ['b', 'c'],
    fotos: [{src: '11_0.jpg', pie: 'LA CARA DE UNA ABEJA', cred: 'USGS · dominio público'}], cifras: []},
  '10': {tema: 'El pueblo donde está prohibido morir', zona: 'LONGYEARBYEN · NORUEGA', lugar: [15.63, 78.22, 'LONGYEARBYEN · SVALBARD'], esc: ['a', 'b'],
    fotos: [{src: '10_0.jpg', pie: 'LONGYEARBYEN', cred: 'B. C. Tørrissen · CC BY-SA 4.0'}, {src: '10_1.jpg', pie: 'EL PUEBLO DESDE LA MONTAÑA', cred: 'B. C. Tørrissen · CC BY-SA 4.0'}], cifras: [{w: '70', sub: 'AÑOS SIN DESCOMPONERSE', txt: '70'}]},
  '09': {tema: 'El sonido más misterioso del océano', zona: 'PACÍFICO SUR', lugar: [-95, -50, 'PACÍFICO SUR'], esc: ['a', 'b', 'c'],
    fotos: [], cifras: [{w: '5.000', sub: 'KILÓMETROS DE DISTANCIA', num: 5000}]},
  '08': {tema: 'El animal nacional es un unicornio', zona: 'ESCOCIA', lugar: [-3.19, 55.95, 'ESCOCIA'], esc: ['b', 'a', 'c'],
    fotos: [{src: '08_0.jpg', pie: 'EL UNICORNIO DE EDIMBURGO', cred: 'P. A. Leclercq · CC BY-SA 4.0'}, {src: '08_1.jpg', pie: 'ESCUDO REAL DE ESCOCIA', cred: 'S. Stierch · CC BY 2.0'}], cifras: []},
  '07': {tema: 'La ola de melaza de Boston', zona: 'BOSTON · 1919', lugar: [-71.055, 42.368, 'BOSTON'], esc: ['c', 'a', 'b'],
    fotos: [{src: '07_0.jpg', pie: 'BOSTON, ENERO DE 1919', cred: 'Boston Public Library · dominio público'}, {src: '07_1.jpg', pie: 'LOS RESTOS DEL TANQUE', cred: 'Volzja54501 · CC BY-SA 4.0'}], cifras: [{w: '55', sub: 'KM/H', txt: '55'}, {w: '21', sub: 'MUERTOS', txt: '21'}]},
  '06': {tema: 'El bosque que es un solo ser vivo', zona: 'UTAH · EE. UU.', lugar: [-111.75, 38.52, 'PANDO · UTAH'], esc: ['a', 'b', 'c'],
    fotos: [{src: '06_0.jpg', pie: 'DENTRO DE PANDO', cred: 'US Forest Service · dominio público'}, {src: '06_1.jpg', pie: 'PANDO, UTAH', cred: 'L. Oditt · CC BY-SA 4.0'}], cifras: [{w: '47.000', sub: 'TRONCOS · UNA SOLA RAÍZ', num: 47000}, {w: '6.000', sub: 'TONELADAS', num: 6000}]},
  '05': {tema: 'Las huellas del koala', zona: 'AUSTRALIA', lugar: [153, -27.5, 'AUSTRALIA'], esc: ['b', 'c'],
    fotos: [{src: '05_0.jpg', pie: 'KOALA', cred: 'T. Niermann · CC BY 3.0'}, {src: '05_1.jpg', pie: 'KOALA TREPANDO', cred: 'Diliff · CC BY-SA 3.0'}], cifras: []},
  '04': {tema: 'El hombre de 2.400 años', zona: 'SILKEBORG · DINAMARCA', lugar: [9.4, 56.2, 'TOLLUND · DINAMARCA'], esc: ['a', 'c'],
    fotos: [{src: '04_0.jpg', pie: 'EL HOMBRE DE TOLLUND', cred: 'S. Rosborn · dominio público'}, {src: '04_1.jpg', pie: 'TAL COMO APARECIÓ', cred: 'Nationalmuseet · CC BY-SA 3.0'}], cifras: [{w: '2.400', sub: 'AÑOS EN EL PANTANO', num: 2400}]},
  '03': {tema: 'La estación para una sola pasajera', zona: 'HOKKAIDO · JAPÓN', lugar: [143.17, 43.88, 'HOKKAIDO · JAPÓN'], esc: ['a', 'c'],
    fotos: [{src: '03_0.jpg', pie: 'ESTACIÓN DE KYŪ-SHIRATAKI', cred: '221.20 · dominio público'}, {src: '03_1.jpg', pie: 'EL ANDÉN', cred: '221.20 · dominio público'}], cifras: []},
  '02': {tema: 'La isla más aislada del mundo', zona: 'ATLÁNTICO SUR', lugar: [3.35, -54.42, 'ISLA BOUVET'], esc: ['a', 'b'],
    fotos: [{src: '02_1.jpg', pie: 'BOUVET DESDE LA ESTACIÓN ESPACIAL', cred: 'NASA · dominio público'}, {src: '02_0.jpg', pie: 'LA ISLA EN 1898', cred: 'C. Chun · dominio público'}], cifras: [{w: '1.600', sub: 'KM HASTA LA TIERRA MÁS CERCANA', num: 1600, pre: '+'}]},
  '01': {tema: 'El lago que convierte en piedra', zona: 'TANZANIA', lugar: [36.0, -2.4, 'LAGO NATRON · TANZANIA'], esc: ['a', 'c', 'b'],
    fotos: [{src: '01_0.jpg', pie: 'EL LAGO NATRON DESDE EL ESPACIO', cred: 'NASA · dominio público'}, {src: '01_1.jpg', pie: 'EL LAGO Y EL VOLCÁN', cred: 'NASA/METI/AIST · dominio público'}], cifras: [{w: '60', sub: 'AGUA QUE QUEMA', txt: '60 °C'}]},
};
const GANCHO = ['19_a', '06_a', '16_a', '01_c', '01_b'];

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
    {D.esc.map((s, k) => <Plano key={k} src={`esc/${id2(p.id)}_${s}_h.jpg`} t={u - ini - k * dd} d={dd} k={k + n} />)}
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
    <Escena src={`esc/${GANCHO[Math.min(k, GANCHO.length - 1)]}_h.jpg`} t={t - a} d={b - a} z0={1.12} z1={1.0} />
    <AbsoluteFill style={{background: `rgba(0,0,0,${0.15 + 0.4 * tit})`}} />
    {tit > 0 && <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', transform: `scale(${0.92 + 0.08 * tit})`, opacity: tit}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 210, color: AMAR, lineHeight: 0.9, textShadow: sombra, letterSpacing: -6}}>20 DATOS</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 84, color: '#fff', textShadow: sombra, marginTop: 10}}>QUE NO SABÍAS</div></AbsoluteFill>}
  </AbsoluteFill>;
};

// frase de retención: fondo desenfocado del dato siguiente + texto grande
const Reten: React.FC<{p: any; t: number; sig: string}> = ({p, t, sig}) => {
  const u = interpolate(t - p.ini, [0, 0.5], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill>
    <AbsoluteFill style={{filter: 'blur(14px) brightness(0.45)', transform: 'scale(1.1)'}}><Img src={staticFile(`datos20/esc/${sig}_h.jpg`)} style={{width: 1920, height: 1080}} /></AbsoluteFill>
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', padding: 160}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 78, lineHeight: 1.15, color: '#fff', textAlign: 'center', textShadow: sombra, opacity: u, transform: `translateY(${(1 - u) * 30}px)`}}>
        {p.words.map((w, k) => <span key={k} style={{opacity: t >= w.a - 0.05 ? 1 : 0.15, color: /pero|murieron|perdió|broma|chiste/i.test(w.w) ? AMAR : '#fff'}}>{w.w} </span>)}
      </div></AbsoluteFill>
  </AbsoluteFill>;
};

const Cierre: React.FC<{p: any; t: number}> = ({p, t}) => {
  const u = interpolate(t - p.ini, [0, 0.8], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #172238 0%, #04060a 70%)', alignItems: 'center', justifyContent: 'center'}}>
    <Img src={staticFile('datos20/logo.png')} style={{width: 260, height: 260, opacity: u, transform: `scale(${0.85 + 0.15 * u}) rotate(${(1 - u) * -40}deg)`, filter: 'drop-shadow(0 0 40px rgba(255,210,63,0.35))'}} />
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 92, color: '#fff', marginTop: 40, opacity: u, textShadow: sombra}}>¿CUÁL NO TE HABRÍAS CREÍDO?</div>
    <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 34, color: AMAR, marginTop: 18, letterSpacing: 6, opacity: interpolate(t - p.ini, [1.2, 1.8], [0, 1], cl)}}>TE LEO EN LOS COMENTARIOS</div>
  </AbsoluteFill>;
};

export const DUR20 = T.total;
export const Datos20: React.FC = () => {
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
      {datos.map((p, k) => {const c0 = p.ini - PRE - 1.0; const prev = k ? parseInt(datos[k - 1].id) : 21;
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
      <Audio src={staticFile(`datos20/voz_b${p.bloque}.wav`)} startFrom={Math.round(p.a0 * FPS)} volume={(fr) => {const n = Math.round((p.a1 - p.a0) * FPS); return interpolate(fr, [0, 2, n - 2, n], [0, 1, 1, 0], cl);}} /></Sequence>)}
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
