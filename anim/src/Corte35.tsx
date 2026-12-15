// @ts-nocheck
// Vídeo 35 · cortes verticales (Shorts/TikTok, 1080×1920, ~40 s). Generado con motor/d35/hacer_corte.py. 1 invento del largo con su voz (sin «Número X»),
// escenas verticales de Blender, subtítulos palabra a palabra arriba, fotos reales, cifras y llamada al vídeo largo.
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, interpolate, Easing, Loop} from 'remotion';
import {FPS, AMAR, SANS, MONO, cl, OUT, sombra} from './d20/comun';
import {DATOS} from './Inventos35';
import T from './datos35.json';

export const CORTES = [
  {id: 'Corte35a', ids: ['5'], titulo: 'LA CHOCOLATINA QUE INVENTÓ EL MICROONDAS'},
  {id: 'Corte35b', ids: ['2'], titulo: 'LA PENICILINA NACIÓ DE UN DESCUIDO'},
  {id: 'Corte35c', ids: ['4'], titulo: 'LOS RAYOS X SE DESCUBRIERON POR ERROR'},
  {id: 'Corte35d', ids: ['9'], titulo: 'EL SUPER GLUE ERA UN FRACASO'},
  {id: 'Corte35e', ids: ['1'], titulo: 'UNAS PALOMAS Y EL ECO DEL BIG BANG'},
  {id: 'Corte35f', ids: ['8'], titulo: 'UN PERRO Y UNOS CARDOS INVENTARON EL VELCRO'},
  {id: 'Corte35g', ids: ['6'], titulo: 'EL PÓSIT ERA UN PEGAMENTO FALLIDO'},
];
const CTA = 3.5, HUECO = 0.5;
const id2 = (id: string) => id.padStart(2, '0');
const limpio = (w: string) => w.replace(/[.,:;…?!¿¡«»"]/g, '');
// tramo de cada dato: desde la 3.ª palabra (se salta «Número X.») hasta el final
const tramos = (ids: string[]) => {let t = 0; return ids.map(id => {const p = T.partes.find(q => q.id === id); const s0 = p.words[2].a - 0.12; const kT = p.words.findIndex((w, k) => k > p.words.length - 25 && limpio(w.w) === 'Y' && /[.…]$/.test(p.words[k - 1].w) && p.words.slice(k, k + 3).some(x => /atenci|siguiente/i.test(x.w))); const s1 = kT > 0 ? p.words[kT - 1].b + 0.35 : p.fin;   // sin el avance del siguiente invento
  const r = {p, s0, s1, ini: t, d: s1 - s0}; t += r.d + HUECO; return r;});};
export const durCorte35 = (ids: string[]) => {const tr = tramos(ids); const u = tr[tr.length - 1]; return u.ini + u.d + CTA;};

const SubV: React.FC<{ws: any[]; t: number}> = ({ws, t}) => {
  // grupos de 1–3 palabras, arriba; la que suena, más grande
  const g = []; let cur = [];
  ws.forEach((w, k) => {cur.push(w); if (cur.length >= 3 || (cur.length >= 2 && w.w.length > 9) || /[.,:;…?!]$/.test(w.w) || k === ws.length - 1) {g.push(cur); cur = [];}});
  const k = g.findIndex((x, i) => t >= x[0].a - 0.05 && t < (g[i + 1] ? g[i + 1][0].a - 0.05 : x[x.length - 1].b + 0.5)); if (k < 0) return null;
  const x = g[k]; const e = interpolate(t - x[0].a, [-0.05, 0.12], [0.85, 1], {...cl, easing: OUT});
  return <div style={{position: 'absolute', left: 50, right: 50, top: 590, textAlign: 'center', transform: `scale(${e})`}}>
    {x.map((w, j) => <span key={j} style={{fontFamily: SANS, fontWeight: 800, fontSize: 88, lineHeight: 1.1, color: /\d/.test(w.w) || (t >= w.a - 0.05 && t < w.b + 0.05) ? AMAR : '#fff', display: 'inline-block',
      textShadow: '0 6px 0 rgba(0,0,0,0.55), 0 0 30px rgba(0,0,0,0.7)', WebkitTextStroke: '3px rgba(0,0,0,0.35)', marginLeft: j ? 22 : 0, textTransform: 'uppercase'}}>{w.w.replace(/[,:;…?!¿¡«»"]|\.$/g, '') || w.w}</span>)}
  </div>;
};

const Bloque: React.FC<{r: any; t: number; n: number}> = ({r, t, n}) => {
  const D = DATOS[id2(r.p.id)]; const u = t - r.ini; if (u < -0.5 || u > r.d + 0.5) return null;
  const off = r.s0 - r.ini; const ws = r.p.words.slice(2).map(w => ({...w, a: w.a - r.p.ini - (r.s0 - r.p.ini) + r.ini, b: w.b - r.p.ini - (r.s0 - r.p.ini) + r.ini}));
  const nP = Math.max(D.esc.length, Math.round(r.d / 6)); const esc = Array.from({length: nP}, (_, k) => D.esc[k % D.esc.length]); const dd = r.d / nP;
  const ENC = [['50% 50%', 1.0, 1.1], ['30% 40%', 1.35, 1.22], ['70% 60%', 1.25, 1.4], ['50% 30%', 1.5, 1.35], ['40% 70%', 1.15, 1.3]];
  const cifras = D.cifras.map(c => ({...c, at: ((ws.find(w => limpio(w.w) === limpio(c.w)) || {a: r.ini + r.d / 2}).a)}));
  return <AbsoluteFill style={{opacity: interpolate(u, [r.d, r.d + 0.3], [1, 0], cl)}}>
    {esc.map((s, k) => {const a = k * dd, v = u - a; if (v < -0.4 || v > dd + 0.4) return null;
      const o = k === 0 ? interpolate(v, [dd, dd + 0.25], [1, 0], cl) : interpolate(v, [-0.25, 0, dd, dd + 0.25], [0, 1, 1, 0], cl); const en = ENC[k % ENC.length]; const z = interpolate(v, [0, dd], [en[1], en[2]], cl);
      return <AbsoluteFill key={k} style={{opacity: o, transform: `scale(${z})`, transformOrigin: en[0]}}><Img src={staticFile(`datos20/v35/esc/${id2(r.p.id)}_${s}_v.jpg`)} style={{width: 1080, height: 1920, objectFit: 'cover'}} /></AbsoluteFill>;})}
    <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.6) 100%)'}} />
    {/* etiqueta del dato */}
    <div style={{position: 'absolute', left: 60, top: 150, display: 'flex', gap: 16, alignItems: 'center', opacity: interpolate(u, [0.2, 0.6], [0, 1], cl)}}>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 34, color: '#111', background: AMAR, padding: '6px 14px 2px', borderRadius: 4}}>INVENTO POR ERROR</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: '#fff', textShadow: sombra, letterSpacing: 2}}>{D.zona}</div>
    </div>
    {/* foto real a mitad */}
    {D.fotos.slice(0, 2).map((f, k) => {const a = r.d * (k ? 0.7 : 0.4), v = u - a, du = 4.5; if (v < 0 || v > du) return null;
      const e = interpolate(v, [0, 0.5], [0, 1], {...cl, easing: OUT}), s = interpolate(v, [du - 0.35, du], [1, 0], cl);
      return <div key={k} style={{position: 'absolute', left: 140, top: 800, width: 800, opacity: Math.min(e * 2, s), transform: `translateY(${(1 - e) * 120}px) rotate(${-2 + (1 - e) * 4}deg)`}}>
        <div style={{background: '#fff', padding: 12, borderRadius: 6, boxShadow: '0 24px 60px rgba(0,0,0,0.6)'}}>
          <Img src={staticFile('datos20/' + f.src)} style={{width: 776, height: 560, objectFit: 'cover'}} />
          <div style={{display: 'flex', justifyContent: 'space-between', padding: '10px 4px 0'}}><span style={{fontFamily: SANS, fontWeight: 800, fontSize: 30, color: '#111'}}>{f.pie}</span></div>
          <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 18, color: '#888', padding: '2px 4px'}}>{f.cred}</div>
        </div></div>;})}
    {/* cifras abajo */}
    {cifras.map((c, k) => {const v = t - c.at + 0.15; if (v < 0 || v > 3.8) return null;
      const e = interpolate(v, [0, 0.4], [0, 1], {...cl, easing: OUT}), s = interpolate(v, [3.4, 3.8], [1, 0], cl);
      const txt = c.num ? (c.pre || '') + Math.round(c.num * interpolate(v, [0.05, 1.1], [0, 1], {...cl, easing: Easing.out(Easing.quad)})).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.') : c.txt;
      return <div key={k} style={{position: 'absolute', left: 0, right: 0, top: 1380, textAlign: 'center', opacity: s}}>
        <div style={{overflow: 'hidden'}}><div style={{transform: `translateY(${(1 - e) * 110}%)`, fontFamily: SANS, fontWeight: 800, fontSize: 190, color: '#fff', textShadow: sombra, letterSpacing: -5, lineHeight: 1}}>{txt}</div></div>
        <div style={{height: 8, width: 500 * e, background: AMAR, margin: '10px auto 14px'}} />
        <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 46, color: AMAR, textShadow: sombra, letterSpacing: 2}}>{c.sub}</div>
      </div>;})}
    <SubV ws={ws} t={t} />
  </AbsoluteFill>;
};

export const Corte35: React.FC<{ids: string[]; titulo: string}> = ({ids, titulo}) => {
  const f = useCurrentFrame(), t = f / FPS; const tr = tramos(ids); const fin = tr[tr.length - 1].ini + tr[tr.length - 1].d; const voz = T.audios.length > 0;
  const tit = interpolate(t, [0, 2.8, 3.2], [1, 1, 0], cl);
  const c = interpolate(t - fin, [0, 0.5], [0, 1], {...cl, easing: OUT});
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.08)'}}>{tr.map((r, k) => <Bloque key={k} r={r} t={t} n={k + 1} />)}</AbsoluteFill>
    {/* titular del principio (fotograma 0 lleno: escena + titular) */}
    {tit > 0 && <div style={{position: 'absolute', left: 50, right: 50, top: 330, textAlign: 'center', opacity: tit}}>
      <div style={{display: 'inline-block', background: AMAR, color: '#111', fontFamily: SANS, fontWeight: 800, fontSize: 70, lineHeight: 1.08, padding: '14px 26px 10px', borderRadius: 10, boxShadow: '0 20px 50px rgba(0,0,0,0.5)'}}>{titulo}</div>
    </div>}
    {/* llamada al vídeo largo */}
    {t >= fin && <AbsoluteFill style={{background: `rgba(4,6,10,${0.85 * c})`, alignItems: 'center', justifyContent: 'center'}}>
      <Img src={staticFile('datos20/logo.png')} style={{width: 220, height: 220, opacity: c, transform: `scale(${0.8 + 0.2 * c})`}} />
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 78, color: '#fff', textAlign: 'center', marginTop: 40, lineHeight: 1.1, opacity: c, padding: '0 60px', textShadow: sombra}}>LOS <span style={{color: AMAR}}>16 INVENTOS</span><br />EN EL VÍDEO COMPLETO</div>
      <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 34, color: AMAR, marginTop: 30, letterSpacing: 4, opacity: interpolate(t - fin, [0.8, 1.3], [0, 1], cl)}}>¿CUÁL TE HA SORPRENDIDO MÁS?</div>
    </AbsoluteFill>}
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, opacity: 0.05, mixBlendMode: 'overlay'}}><filter id="gv"><feTurbulence type="fractalNoise" baseFrequency="0.9" seed={f % 50} /></filter><rect width="1080" height="1920" filter="url(#gv)" /></svg>
    {voz && tr.filter(r => r.p.real).map((r, k) => <Sequence key={'v' + k} from={Math.round(r.ini * FPS)} durationInFrames={Math.round(r.d * FPS)}>
      <Audio src={staticFile(`datos20/v35/voz_b${r.p.bloque}.wav`)} startFrom={Math.round((r.p.a0 + (r.s0 - r.p.ini)) * FPS)} volume={(fr) => {const n = Math.round(r.d * FPS); return interpolate(fr, [0, 2, n - 2, n], [0, 1, 1, 0], cl);}} /></Sequence>)}
    <Audio src={staticFile('datos20/v35/musica.wav')} startFrom={Math.round(Math.max(0, tr[0].p.ini - 1) * FPS)} volume={(fr) => interpolate(fr, [0, 15], [0, voz ? 0.07 : 0.4], cl)} />   {/* música de Pixabay del bloque de ese dato */}
    {[[0, 'boom-hit-soft', 0.5], [0.05, 'px_subboom', 0.35], ...tr.slice(1).flatMap(r => [[r.ini - 0.25, 'px_whoosh1', 0.5], [r.ini - 0.2, 'whoosh-fast-medium', 0.4], [r.ini + 0.1, 'px_impact1', 0.35]]), [fin, 'sting-bold-long', 0.5], [fin + 0.05, 'px_braam', 0.25],
      ...tr.flatMap(r => DATOS[id2(r.p.id)].cifras.map(c => {const w = r.p.words.find(w => limpio(w.w) === limpio(c.w)); return w ? [[w.a - r.s0 + r.ini - 0.15, 'boom-hit-soft', 0.45], [w.a - r.s0 + r.ini - 0.12, 'px_subdrop', 0.3]] : null;}).filter(Boolean).flat())].map(([a, n, v], k) =>
      <Sequence key={k} from={Math.max(0, Math.round(a * FPS))} durationInFrames={Math.round(4 * FPS)}><Audio src={staticFile(`datos20/sfx/${n}.wav`)} volume={v} /></Sequence>)}
  </AbsoluteFill>;
};
