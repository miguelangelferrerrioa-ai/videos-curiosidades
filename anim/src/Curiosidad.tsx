// @ts-nocheck
// Montaje común de las curiosidades en Blender cine (vídeos 36–39): planos de Blender sincronizados con la voz
// (lib/sync: planosVoz + PlanoSync, 24 fps), titular grande en el primer segundo, cifras grandes abajo, subtítulos de
// 2 líneas arriba con la clave en amarillo, viñeta y mezcla. Cada vídeo es un objeto CFG (abajo) y dos composiciones.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/jetbrains-mono/800.css';
import {planosVoz, PlanoSync, Subs2L} from './lib/sync';
import {CamVirtual, Whip, Destello, Particulas, Rotulo, Progreso, Leyenda, Barras, TiempoV, CurvaDiagrama, Patente, Etiquetas, Radar, Siglos, Alturas, CifraDoc, FotoDoc, Veredicto, C as DC} from './lib/corto';
import ETQ_DIF from './etq/diferencial.json';
import MO from './monowi.json'; import GA from './garbo.json'; import LU from './luna.json'; import WO from './wojtek.json';
import PMO from '../../videos/36-monowi/plan.json'; import PGA from '../../videos/37-garbo/plan.json';
import PLU from '../../videos/38-basura-luna/plan.json'; import PWO from '../../videos/39-wojtek/plan.json';
import MMO from '../public/monowi/planos.json'; import MGA from '../public/garbo/planos.json';
import MLU from '../public/luna/planos.json'; import MWO from '../public/wojtek/planos.json';

// Shorts 45–51 (2026-12-20)
import J_kodak from './kodak.json'; import P_kodak from '../../videos/45-reactor-kodak/plan.json'; import M_kodak from '../public/kodak/planos.json';
import J_kongo from './kongo.json'; import P_kongo from '../../videos/46-kongo-gumi/plan.json'; import M_kongo from '../public/kongo/planos.json';
import J_mattoon from './mattoon.json'; import P_mattoon from '../../videos/47-burger-king-mattoon/plan.json'; import M_mattoon from '../public/mattoon/planos.json';
import J_bitcoin from './bitcoin.json'; import P_bitcoin from '../../videos/48-bitcoin-vertedero/plan.json'; import M_bitcoin from '../public/bitcoin/planos.json';
import J_ryugyong from './ryugyong.json'; import P_ryugyong from '../../videos/49-hotel-ryugyong/plan.json'; import M_ryugyong from '../public/ryugyong/planos.json';
import J_balloonfest from './balloonfest.json'; import P_balloonfest from '../../videos/50-balloonfest/plan.json'; import M_balloonfest from '../public/balloonfest/planos.json';
import J_diferencial from './diferencial.json'; import P_diferencial from '../../videos/51-diferencial/plan.json'; import M_diferencial from '../public/diferencial/planos.json';

export const FPS = 24; const W = 1080, H = 1920, AMAR = '#FFD23F';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.6, 0.64, 1);
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const SANS = 'Montserrat', MONO = 'JetBrains Mono';
const grande = (c = '#fff', s = 130): React.CSSProperties => ({fontFamily: SANS, fontWeight: 800, fontSize: s, lineHeight: 1.02, color: c,
  textShadow: '0 0 40px rgba(0,0,0,0.9), 0 8px 0 rgba(0,0,0,0.6)', letterSpacing: -2});
const sub: React.CSSProperties = {fontFamily: MONO, fontWeight: 800, fontSize: 48, color: '#fff', marginTop: 14, textShadow: '0 0 16px #000, 3px 3px 0 #000'};

const fn = (D) => {
  const F = D.frases, T = (i: number) => (i < F.length ? F[i].words[0].a : D.total), S = (i: number) => (i === 0 ? 0 : i >= F.length ? D.total : T(i) - 0.3);
  const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].words[0].a;
  return {T, S, kw};
};
// cifra: [frase, palabra donde aparece, texto grande, texto pequeño]
export const CFG = {
  monowi: {D: MO, P: PMO, M: MMO, tit: ['ESTE PUEBLO TIENE', 'UNA SOLA', 'VECINA'], pie: 'MONOWI · NEBRASKA', sepia: [2, 2],
    cifras: [[2, '150', '150', 'VECINOS HACIA 1930'], [4, '2000', '2', 'QUEDABAN EN EL AÑO 2000'], [9, '5.000', '5.000', 'LIBROS DE RUDY'], [10, 'segundo', 'POP. 2', 'EN EL CENSO DE 2020']]},
  garbo: {D: GA, P: PGA, M: MGA, tit: ['ENGAÑÓ A HITLER', 'CON 27 ESPÍAS', 'INVENTADOS'], pie: 'JUAN PUJOL · «GARBO»', sepia: [1, 2],
    cifras: [[5, '27', '27', 'ESPÍAS QUE NO EXISTÍAN'], [7, 'Calais', 'CALAIS', 'LOS NAZIS ESPERANDO'], [8, 'Hierro', '2 MEDALLAS', 'UNA DE CADA BANDO']]},
  luna: {D: LU, P: PLU, M: MLU, tit: ['EN LA LUNA HAY', '96 BOLSAS', 'DE CACA'], pie: 'MISIONES APOLO · 1969–1972', sepia: null,
    cifras: [[0, '96', '96', 'BOLSAS DE RESIDUOS'], [4, '50', '+50 AÑOS', 'ALLÍ SIGUEN'], [7, 'millones', '3 MILLONES $', 'PARA RECICLARLAS']]},
  wojtek: {D: WO, P: PWO, M: MWO, tit: ['ESTE OSO FUE', 'CABO DEL', 'EJÉRCITO'], pie: 'WOJTEK · 1942–1963', sepia: [1, 6],
    cifras: [[5, '45', '45 KG', 'CAJAS DE PROYECTILES'], [7, 'Edimburgo', '1963', 'MUERE EN EDIMBURGO']]},
  kodak: {D: J_kodak, P: P_kodak, M: M_kodak, tit: ['KODAK TENÍA UN', 'REACTOR', 'NUCLEAR'], pie: 'KODAK PARK · ROCHESTER', sepia: null,
    v2: {rot: {rochester: 'ROCHESTER · NUEVA YORK', uranio: 'EL NÚCLEO', bunker: 'EDIFICIO 82', laboratorio: 'PARA QUÉ', fabrica: 'EN SECRETO', desmontaje: '2007', periodico: '2012', puerta: 'LA VERSIÓN DE KODAK', final: 'KODAK PARK'},
      doc: {puerta: (f) => <Veredicto f={f} titulo="LA VERSIÓN DE KODAK" lados={[['SEGÚN LA EMPRESA', 'SIEMPRE FUE LEGAL', DC.amb], ['LO VIGILABA', 'EL REGULADOR NUCLEAR', DC.cel]]} />, rochester: (f, d) => <FotoDoc f={f} dur={d} src="kodak/fotos/0.jpg" pie="KODAK · ROCHESTER, HACIA 1900" cred="Detroit Publishing Co. · dominio público" lado={1} />, fabrica: (f, d) => <Siglos f={f} desde={1975} hasta={2007} dur={d} titulo="FUNCIONÓ EN SECRETO" hitos={[[1975, 'lo instalan'], [2007, 'lo desmontan']]} />}},
    cifras: [[2, 'kilo', '1,6 KG', 'DE URANIO ENRIQUECIDO'], [3, '1975', '1975', 'LO INSTALAN'], [6, '2007', '2007', 'LO DESMONTAN'], [7, '2012', '2012', 'SE DESCUBRE']]},
  kongo: {D: J_kongo, P: P_kongo, M: M_kongo, tit: ['ESTA EMPRESA DURÓ', '1.428', 'AÑOS'], pie: 'KONGŌ GUMI · JAPÓN', sepia: null,
    v2: {rot: {japon: 'OSAKA · JAPÓN', templo: 'SHITENNŌ-JI', familia: 'UNA SOLA FAMILIA', ataudes: '1939–1945', burbuja: 'LOS AÑOS 80', cierre: '2006', hoy: 'HOY', final: 'KONGŌ GUMI'},
      doc: {final: (f, d) => <FotoDoc f={f} dur={d} src="kongo/fotos/0.jpg" pie="SHITENNŌ-JI, HOY" cred="Laitche · CC BY-SA 4.0" lado={-1} />, japon: (f, d) => <FotoDoc f={f} dur={d} src="kongo/fotos/1.jpg" pie="SHITENNŌ-JI · OSAKA" cred="Pufacz · CC0" lado={1} />, familia: (f, d) => <Siglos f={f} desde={578} hasta={2006} dur={d} titulo="LA MISMA FAMILIA" hitos={[[578, 'fundación'], [1945, 'ataúdes'], [2006, 'fin']]} />}},
    cifras: [[1, '578', '578', 'AÑO DE FUNDACIÓN'], [6, '2006', '2006', 'PIERDE SU INDEPENDENCIA']]},
  mattoon: {D: J_mattoon, P: P_mattoon, M: M_mattoon, tit: ['BURGER KING TIENE', 'PROHIBIDO', 'ABRIR AQUÍ'], pie: 'MATTOON · ILLINOIS', sepia: null,
    v2: {rot: {mattoon: 'MATTOON · ILLINOIS', registro: 'LA MARCA', llegada: '1968', juicio: 'EL JUICIO', mapa: 'LA FRONTERA', oferta: 'LA OFERTA', hoy: 'HOY', final: 'BURGER KING'},
      doc: {juicio: (f) => <Veredicto f={f} titulo="SENTENCIA · 1968" lados={[['LA CADENA', 'TODO EL PAÍS', DC.amb], ['EL MATRIMONIO HOOTS', '32 KM ALREDEDOR', DC.cel]]} />,
        oferta: (f) => <CifraDoc f={f} cifra="10.000 $" frase={'PARA ABRIR AQUÍ.\nDIJERON QUE NO.'} />, mattoon: (f, d) => <FotoDoc f={f} dur={d} src="mattoon/fotos/0.jpg" pie="MATTOON · ILLINOIS" cred="Steve Shook · CC BY 2.0" lado={1} />, hoy: (f, d) => <FotoDoc f={f} dur={d} src="mattoon/fotos/1.jpg" pie="EL LOCAL ORIGINAL, HOY" cred="Photofudge · CC BY-SA 3.0" lado={-1} pos="8% 50%" />, mapa: (f) => <Radar f={f} centro="MATTOON" km={32} puntos={[['CHARLESTON', 16, 1.25], ['BURGER KING MÁS CERCANO', 40, -1.75, DC.amb]]} nota="Dentro del círculo, la cadena no puede abrir" />}},
    cifras: [[3, '1968', '1968', 'EL JUICIO']]},
  bitcoin: {D: J_bitcoin, P: P_bitcoin, M: M_bitcoin, tit: ['TIRÓ A LA BASURA', '8.000', 'BITCOINS'], pie: 'JAMES HOWELLS · NEWPORT (GALES)', sepia: null,
    v2: {rot: {casa: 'NEWPORT · GALES', ordenador: '2009', cifra: 'HOY', vertedero: 'EL VERTEDERO', excavadora: 'LA OFERTA', juicio: '2025', solar: 'EL PLAN', final: 'EL DISCO'},
      doc: {juicio: (f) => <Veredicto f={f} titulo="TRIBUNAL · 2025" lados={[['EL JUEZ', 'CASO CERRADO', DC.amb], ['EL MOTIVO', 'TARDÓ DEMASIADO EN RECLAMAR', DC.cel]]} />, ordenador: (f, d) => <FotoDoc f={f} dur={d} src="bitcoin/fotos/5.jpg" pie="UN DISCO DURO POR DENTRO" cred="Jacek Halicki · CC BY-SA 4.0" lado={1} />, cifra: (f) => <CifraDoc f={f} cifra="8.000 ₿" frase={'CIENTOS DE\nMILLONES DE €'} sub="minados en 2009, cuando no valían casi nada" />}},
    cifras: []},
  ryugyong: {D: J_ryugyong, P: P_ryugyong, M: M_ryugyong, tit: ['105 PLANTAS', 'NINGÚN', 'HUÉSPED'], pie: 'HOTEL RYUGYONG · PIONYANG', sepia: null,
    v2: {rot: {pionyang: 'PIONYANG · COREA DEL NORTE', obra: '1987', esqueleto: 'LA OBRA PARADA', revista: 'ESQUIRE', cristal: '2008', luces: 'DE NOCHE', pasillo: 'POR DENTRO', final: 'HOTEL RYUGYONG'},
      doc: {esqueleto: (f, d) => <FotoDoc f={f} dur={d} src="ryugyong/fotos/3.jpg" pie="AÑOS DE OBRA PARADA" cred="Mark Scott Johnson · CC BY 2.0" lado={1} />, cristal: (f, d) => <FotoDoc f={f} dur={d} src="ryugyong/fotos/0.jpg" pie="CUBIERTO DE CRISTAL" cred="Martin Cígler · CC BY-SA 3.0" lado={-1} />, pionyang: (f) => <Alturas f={f} items={[['RYUGYONG', 330, DC.amb], ['TORRE EIFFEL', 330, DC.cel], ['ESTATUA DE LA LIBERTAD', 93, '#94A3B8']]} />}},
    cifras: [[2, '1987', '1987', 'EMPIEZA LA OBRA'], [7, 'vacío', '0', 'HUÉSPEDES']]},
  balloonfest: {D: J_balloonfest, P: P_balloonfest, M: M_balloonfest, tit: ['SOLTARON', '1,5 MILLONES', 'DE GLOBOS'], pie: "BALLOONFEST '86 · CLEVELAND", sepia: null,
    v2: {rot: {cleveland: 'CLEVELAND · 1986', red: 'LA RED', suelta: 'LA SUELTA', tormenta: 'LA TORMENTA', aeropuerto: 'EL AEROPUERTO', lago: 'LAGO ERIE', costa: 'LA BÚSQUEDA', final: 'EL RÉCORD'},
      doc: {cleveland: (f, d) => <FotoDoc f={f} dur={d} src="balloonfest/fotos/0.jpg" pie="PUBLIC SQUARE · CLEVELAND" cred="Erik Drost · CC BY 2.0" lado={1} />, red: (f) => <CifraDoc f={f} cifra="1.500.000" frase={'GLOBOS'} sub="2.500 voluntarios, horas inflando bajo una red" />}},
    cifras: [[4, 'Erie', 'LAGO ERIE', 'GLOBOS EN EL AGUA']]},
  diferencial: {D: J_diferencial, P: P_diferencial, M: M_diferencial, tit: ['SIN ESTA PIEZA', 'TU COCHE', 'NO GIRA'], pie: 'EL DIFERENCIAL', sepia: null,
    v2: {portada: ['engranajes', 150], rot: {gancho: 'EL DIFERENCIAL', curva: 'EN UNA CURVA', eje: 'EL EJE TRASERO', engranajes: 'POR DENTRO', relojero: 'LA PATENTE', hielo: 'EL PUNTO DÉBIL', bloqueo: 'LA SOLUCIÓN', final: 'TU COCHE'},
      foco: {eje: [0.5, 0.55], relojero: [0.5, 0.6], final: [0.45, 0.6]},
      doc: {curva: (f, d) => <CurvaDiagrama f={f} dur={d} />, relojero: (f) => <Patente f={f} />},
      sobre: {
        engranajes: (f) => <Etiquetas f={f} datos={ETQ_DIF.engranajes || {}} items={[['CORONA', DC.amb, 0.75, 2.05], ['SATÉLITES', DC.amb, 1.55, 2.85], ['PLANETARIOS', DC.amb, 2.35, 3.65], ['PIÑÓN', DC.amb, 3.15, 4.7]]} />,
        bloqueo: (f) => <Etiquetas f={f} datos={ETQ_DIF.bloqueo || {}} items={[['BLOQUEO', DC.amb, 0.9, 9]]} />,
      },
      extra: {
        hielo: (f) => <Barras f={f} d={40} items={[['RUEDA EN EL HIELO', 1, DC.amb, 'GIRA EN VACÍO'], ['RUEDA CON AGARRE', 0.03, DC.cel, 'PARADA']]} />,
        bloqueo: (f) => <Barras f={f} d={14} items={[['RUEDA IZQUIERDA', 0.5, DC.amb, '50 %'], ['RUEDA DERECHA', 0.5, DC.amb, '50 %']]} />,
      }},
    cifras: []},
};
export const durCur = (n: string) => Math.ceil(CFG[n].D.total * FPS);

const Bloque: React.FC<{t: number; a: number; b: number; top: number; children: React.ReactNode}> = ({t, a, b, top, children}) => {
  if (t < a || t > b) return null;
  const p = interpolate(t, [a, a + 0.25], [1.5, 1], {...cl, easing: BACK}), o = interpolate(t, [a, a + 0.06, b - 0.25, b], [0, 1, 1, 0], cl);
  return <div style={{position: 'absolute', left: 30, right: 30, top, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>{children}</div>;
};

const contar = (big: string, dt: number) => {
  const m = big.match(/^([\d.,]+)(.*)$/); if (!m) return big;
  const v = parseFloat(m[1].replace(/\./g, '').replace(',', '.')); if (v >= 1000 && v <= 2100 && !m[1].includes('.')) return big;   // años: no cuentan
  const k = Easing.out(Easing.cubic)(Math.min(1, Math.max(0, dt / 0.8))), dec = m[1].includes(',') ? 1 : 0;
  return (v * k).toLocaleString('es-ES', {minimumFractionDigits: dec, maximumFractionDigits: dec}) + m[2];
};
const Local: React.FC<{r: (f: number) => React.ReactNode}> = ({r}) => <>{r(useCurrentFrame())}</>;
const PlanoV2: React.FC<{q: any; n: string; M: any; i: number; foco?: [number, number]; doc?: any; sobre?: any}> = ({q, n, M, i, foco, doc, sobre}) => {
  const f = useCurrentFrame(), anim = M[q.p]?.tipo === 'anim';
  if (doc) return <Whip f={f} lado={i % 2 ? -1 : 1}>{doc(f, q.b - q.a)}</Whip>;
  return <Whip f={f} lado={i % 2 ? -1 : 1}><CamVirtual f={f} dur={q.b - q.a} anim={anim} foco={foco} semilla={i}>
    <PlanoSync q={{...q, zoom: false}} carpeta={n} clip={anim ? M[q.p].fotogramas * (M[q.p].paso || 2) / FPS : undefined} />{sobre && sobre(f)}</CamVirtual></Whip>;
};
export const Curiosidad: React.FC<{n: string; audio?: boolean}> = ({n, audio = true}) => {
  const {D, P, M, tit, pie, cifras, sepia, v2} = CFG[n]; const {T, S, kw} = fn(D);
  const PL = planosVoz(D, P.planos, M);
  const f = useCurrentFrame(), t = f / FPS;
  const sep = sepia && t >= S(sepia[0]) && t < S(sepia[1] + 1);
  const CIF = cifras.map(([i, w, big, s]) => ({a: kw(i, w) - 0.1, b: S(i + 1) - 0.05, big, s}));
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: sep ? 'sepia(0.7) contrast(1.08) saturate(0.85)' : 'contrast(1.06) saturate(1.05)'}}>
      {PL.map((q, i) => <Sequence key={q.p} from={Math.round(q.a * FPS)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * FPS))}>
        {v2 ? <PlanoV2 q={q} n={n} M={M} i={i} foco={v2.foco?.[q.p]} doc={v2.doc?.[q.p]} sobre={v2.sobre?.[q.p]} />
          : <PlanoSync q={q} carpeta={n} clip={M[q.p]?.tipo === 'anim' ? M[q.p].fotogramas * (M[q.p].paso || 2) / FPS : undefined} />}</Sequence>)}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.5) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 65%, rgba(0,0,0,0.55) 100%)'}} />
    <Bloque t={t} a={0} b={T(1) - 0.1} top={560}>
      <div style={grande('#fff', 96)}>{tit[0]}</div>
      <div style={{...grande(v2 ? DC.amb : AMAR, 120), marginTop: 6}}>{tit[1]}<br />{tit[2]}</div>
    </Bloque>
    {CIF.map((c, k) => <Bloque key={k} t={t} a={c.a} b={c.b} top={1320}>
      <div style={grande(v2 ? DC.cel : AMAR, 140)}>{v2 ? contar(c.big, t - c.a) : c.big}</div>
      <div style={sub}>{c.s}</div>
    </Bloque>)}
    {!v2 && t >= T(1) - 0.1 && t < S(2) && <div style={{position: 'absolute', left: 0, right: 0, top: 1480, textAlign: 'center', ...sub, fontSize: 44,
      opacity: interpolate(t, [T(1) - 0.1, T(1) + 0.2], [0, 1], cl)}}>{pie}</div>}
    {v2 && <Particulas f={f} />}
    {v2 && PL.map((q, i) => <Sequence key={'x' + q.p} from={Math.round(q.a * FPS)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * FPS))}>
      {i > 0 && <Local r={(g) => <Destello f={g} />} />}
      {i > 0 && v2.rot?.[q.p] && <Local r={(g) => <Rotulo f={g} texto={v2.rot[q.p]} />} />}
      {v2.extra?.[q.p] && <Local r={v2.extra[q.p]} />}</Sequence>)}
    {v2 && <Progreso k={t / D.total} />}
    <Subs2L D={D} t={t} top={v2 ? 230 : 200} size={66} {...(v2 ? {color: DC.amb} : {})} />
    {audio && <Audio src={staticFile(`${n}/mezcla.wav`)} />}
  </AbsoluteFill>;
};

export const CuriosidadPortada: React.FC<{n: string}> = ({n}) => {
  const {tit, pie, M, v2} = CFG[n]; const pp = v2?.portada?.[0] || 'gancho', pf = v2?.portada?.[1] ?? 36;
  const g = M[pp]?.tipo === 'fija';
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.1) saturate(1.1) brightness(1.05)'}}>
      {g ? <Img src={staticFile(`${n}/${pp}.jpg`)} style={{width: W, height: H}} />
        : <OffthreadVideo src={staticFile(`${n}/${pp}.mp4`)} muted startFrom={pf} style={{width: W, height: H}} />}
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0) 38%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.6) 100%)'}} />
    <div style={{position: 'absolute', left: 30, right: 30, top: 170, textAlign: 'center'}}>
      <div style={grande('#fff', 100)}>{tit[0]}</div>
      <div style={{...grande(v2 ? DC.amb : AMAR, 124), marginTop: 6}}>{tit[1]}<br />{tit[2]}</div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1560, textAlign: 'center', ...sub, fontSize: 50}}>{pie}</div>
  </AbsoluteFill>;
};
