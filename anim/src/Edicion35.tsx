// @ts-nocheck
// VÍDEO 35 COMPLETO con la edición nueva (línea de tiempo en largo35.json, motor/d35/largo.py). Nació de la PRUEBA de 2 min del vídeo 35 con edición de «grandes canales de curiosidades» (línea de tiempo en prueba35.json, motor/d35/prueba.py):
// gancho en frío, bucle abierto, corte cada ~3 s (escenas con encuadres distintos, fotos, mapa, escala, comparativa),
// notas de humor con «boing», silencio antes de cada revelación, música distinta por dato y minigancho al final de cada uno.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {FPS, AMAR, SANS, MONO, cl, OUT, BACK, IO, sombra, Globo} from './d20/comun';
import {Comparativa} from './d20/variantes';
import P from './largo35.json';

export const DUR_EDICION35 = P.total;
// duración máxima de cada efecto (con fundido): ninguno puede tapar la frase siguiente
const MAXSFX: Record<string, number> = {px_braam: 2.2, px_subdrop: 1.6, px_glitch: 1.2, px_impact1: 1.2, px_riser: 0.5, px_whoosh1: 1.0, boom_hit: 1.0, 'boom-hit-soft': 1.0, px_camara: 0.9, px_clic: 0.5, px_whoosh2: 0.5, syn_boing: 0.6};
const img = (s: string) => staticFile('datos20/' + s);

const VidPlano: React.FC<{s: any}> = ({s}) => {   // vídeo real (Pexels, licencia libre) con zoom lento
  const u = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{transform: `scale(${interpolate(u, [0, s.d], s.z, cl)})`, transformOrigin: s.o}}>
    <OffthreadVideo src={img(s.src)} startFrom={Math.round(s.from * FPS)} playbackRate={s.rate || 1} muted style={{width: 1920, height: 1080}} /></AbsoluteFill>;
};

const Plano: React.FC<{s: any; t: number}> = ({s, t}) => {
  const u = t - s.t; if (u < 0 || u >= s.d) return null;
  if (s.k === 'esc') return <AbsoluteFill style={{transform: `scale(${interpolate(u, [0, s.d], s.z, cl)})`, transformOrigin: s.o}}><Img src={img(s.src)} style={{width: 1920, height: 1080}} /></AbsoluteFill>;
  if (s.k === 'foto') {   // foto a pantalla completa (fondo desenfocado + imagen entera) con zoom lento y etiqueta tipo píldora
    const e = interpolate(u, [0, 0.4], [0, 1], {...cl, easing: OUT});
    return <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{filter: 'blur(40px) brightness(0.5)', transform: 'scale(1.25)'}}><Img src={img(s.src)} style={{width: 1920, height: 1080, objectFit: 'cover'}} /></AbsoluteFill>
      <AbsoluteFill style={{transform: `scale(${1.02 + u * 0.025})`}}><Img src={img(s.src)} style={{width: 1920, height: 1080, objectFit: 'contain'}} /></AbsoluteFill>
      <div style={{position: 'absolute', left: 90, bottom: 90, transform: `translateX(${(1 - e) * -40}px)`, opacity: e, background: AMAR, color: '#111', fontFamily: SANS, fontWeight: 800, fontSize: 36, padding: '10px 26px 6px', borderRadius: 40, letterSpacing: 1}}>{s.pie}</div>
      {s.cred ? <div style={{position: 'absolute', right: 40, bottom: 28, fontFamily: MONO, fontSize: 20, color: 'rgba(255,255,255,0.75)', textShadow: '0 2px 6px #000'}}>FOTO: {s.cred}</div> : null}
    </AbsoluteFill>;
  }
  if (s.k === 'mapa') return <AbsoluteFill style={{background: '#0b1626'}}><Globo t={u} d={s.d + 0.2} lon={s.lon} lat={s.lat} nombre={s.nombre} pinAntes={Math.min(1.6, s.d * 0.45)} /></AbsoluteFill>;
  if (s.k === 'comp') return <AbsoluteFill style={{background: '#000'}}><Comparativa t={u} d={s.d} a={s.a} b={s.b} /></AbsoluteFill>;
  if (s.k === 'escala') {   // escala visual: los 400 se llenan uno a uno
    const k = Math.round(s.n * interpolate(u, [0.1, 2.2], [0, 1], {...cl, easing: Easing.out(Easing.quad)}));
    return <AbsoluteFill style={{background: '#0d0f14', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{display: 'grid', gridTemplateColumns: 'repeat(40, 30px)', gap: 8}}>
        {Array.from({length: s.n}).map((_, i) => <div key={i} style={{width: 30, height: 30, borderRadius: 15, border: '5px solid ' + (i < k ? AMAR : 'rgba(255,255,255,0.12)'), transform: `scale(${i < k ? 1 : 0.7})`}} />)}
      </div>
      <div style={{position: 'absolute', top: 70, fontFamily: SANS, fontWeight: 800, fontSize: 110, color: '#fff', textShadow: sombra}}>{k} <span style={{color: AMAR, fontSize: 60}}>{s.txt.replace(/^\d+ /, '')}</span></div>
      <div style={{position: 'absolute', bottom: 150, fontFamily: SANS, fontWeight: 800, fontSize: 48, color: AMAR, letterSpacing: 3}}>{s.sub}</div>
    </AbsoluteFill>;
  }
  return null;
};

const Subs: React.FC<{t: number}> = ({t}) => {
  const ws = P.words; const i = ws.findIndex(w => t >= w.a - 0.04 && t < w.b + 0.25); if (i < 0) return null;
  const g0 = Math.floor(i / 4) * 4; const g = ws.slice(g0, g0 + 4).filter(w => w.a - ws[g0].a < 2.2);
  return <div style={{position: 'absolute', left: 0, right: 0, bottom: 90, textAlign: 'center'}}>
    {g.map((w, k) => <span key={k} style={{fontFamily: SANS, fontWeight: 800, fontSize: 64, marginLeft: k ? 18 : 0, color: t >= w.a - 0.04 && t < w.b + 0.05 ? AMAR : '#fff', opacity: t >= w.a - 0.04 ? 1 : 0.35,
      textShadow: '0 5px 0 rgba(0,0,0,0.6), 0 0 26px rgba(0,0,0,0.8)', textTransform: 'uppercase'}}>{w.w.replace(/[,:;…]|\.$/g, '')}</span>)}
  </div>;
};

const Pop: React.FC<{x: any; t: number}> = ({x, t}) => {   // palabra clave grande (estilo Supercurioso): blanco + clave en amarillo
  const D = x.d || 2.4; const u = t - x.t; if (u < 0 || u > D) return null;
  const e = interpolate(u, [0, 0.22], [0, 1], {...cl, easing: BACK}), o = interpolate(u, [D - 0.25, D], [1, 0], cl);
  return <div style={{position: 'absolute', left: 0, right: 0, bottom: 150, textAlign: 'center', opacity: o, transform: `scale(${0.7 + 0.3 * e})`, fontFamily: SANS, fontWeight: 800, lineHeight: 1, textShadow: '0 6px 0 rgba(0,0,0,0.55), 0 0 40px rgba(0,0,0,0.85)'}}>
    <div style={{fontSize: 70, color: '#fff'}}>{x.l1}</div>
    <div style={{fontSize: 120, color: AMAR, letterSpacing: -1, opacity: interpolate(u, [0.25, 0.4], [0, 1], cl)}}>{x.cl}</div>
  </div>;
};

const Etiqueta: React.FC<{x: any; t: number}> = ({x, t}) => {   // rótulo de persona/lugar (estilo XpressTV)
  const D = x.d || 3.2; const u = t - x.t; if (u < 0 || u > D) return null;
  const e = interpolate(u, [0, 0.3], [0, 1], {...cl, easing: OUT}), o = interpolate(u, [D - 0.25, D], [1, 0], cl);
  return <div style={{position: 'absolute', left: 90, top: 140, opacity: o, clipPath: `inset(0 ${(1 - e) * 100}% 0 0)`, background: '#fff', color: '#111', fontFamily: SANS, fontWeight: 800, fontSize: 40, padding: '12px 28px 8px', borderLeft: '14px solid ' + AMAR}}>{x.txt}</div>;
};

const Badge: React.FC<{x: any; t: number}> = ({x, t}) => {   // número del invento: entra grande en el centro y se queda en la esquina (estilo Memorias de Pez)
  const u = t - x.t; if (u < 0 || u > x.d) return null;
  const k = interpolate(u, [0, 0.15, 0.9, 1.3], [0, 1, 1, 0], {...cl, easing: OUT}), o = interpolate(u, [x.d - 0.3, x.d], [1, 0], cl);
  const S = 0.32 + 0.68 * k;
  return <><AbsoluteFill style={{background: `rgba(5,6,10,${0.75 * k})`}} />
  <div style={{position: 'absolute', left: 60 + (960 - 60 - 170) * k, top: 40 + (330 - 40) * k, transform: `scale(${S})`, transformOrigin: '0 0', opacity: o * interpolate(u, [0, 0.12], [0, 1], cl)}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 300, color: AMAR, lineHeight: 0.9, textShadow: '0 10px 40px rgba(0,0,0,0.8)'}}>#{x.n}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 52, color: '#fff', opacity: k, whiteSpace: 'nowrap', textShadow: sombra, marginLeft: -300}}>{x.tema}</div>
  </div></>;
};

const Nota: React.FC<{n: any; t: number}> = ({n, t}) => {   // comentario irónico tipo pegatina
  const D = n.d || 2.8; const u = t - n.t; if (u < 0 || u > D) return null;
  const e = interpolate(u, [0, 0.25], [0, 1], {...cl, easing: BACK}), s = interpolate(u, [D - 0.25, D], [1, 0], cl);
  return <div style={{position: 'absolute', right: 110, top: 190, transform: `rotate(4deg) scale(${e})`, opacity: s, background: '#fff', color: '#111', fontFamily: SANS, fontWeight: 800, fontSize: 40,
    padding: '16px 26px 12px', borderRadius: 8, boxShadow: '0 14px 40px rgba(0,0,0,0.6)', maxWidth: 720, borderLeft: '12px solid ' + AMAR}}>{n.txt}</div>;
};

const Texto: React.FC<{x: any; t: number}> = ({x, t}) => {   // revelación grande en el centro
  const u = t - x.t; if (u < 0 || u > x.d) return null;
  const e = interpolate(u, [0, 0.3], [1.6, 1], {...cl, easing: OUT}), o = interpolate(u, [0, 0.12, x.d - 0.3, x.d], [0, 1, 1, 0], cl);
  return <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', background: `rgba(0,0,0,${0.35 * o})`}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 150, color: AMAR, letterSpacing: -2, textShadow: '0 10px 40px rgba(0,0,0,0.9)', transform: `scale(${e})`, opacity: o, textAlign: 'center', lineHeight: 1}}>{x.txt}</div>
  </AbsoluteFill>;
};

const Cifra: React.FC<{c: any; t: number}> = ({c, t}) => {
  const D = c.d || 3; const u = t - c.t; if (u < 0 || u > D) return null;
  const e = interpolate(u, [0, 0.35], [0, 1], {...cl, easing: OUT}), s = interpolate(u, [D - 0.4, D], [1, 0], cl);
  return <div style={{position: 'absolute', left: 80, top: 280, opacity: s, background: 'rgba(5,6,10,0.6)', padding: '22px 34px 26px', borderRadius: 14}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 170, color: '#fff', textShadow: sombra, transform: `translateY(${(1 - e) * 60}px)`, lineHeight: 1}}>{c.txt}</div>
    <div style={{height: 8, width: 380 * e, background: AMAR, margin: '12px 0'}} />
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 40, color: AMAR, letterSpacing: 3}}>{c.sub}</div>
  </div>;
};

const Carta: React.FC<{c: any; t: number}> = ({c, t}) => {
  const u = t - c.t; if (u < 0 || u > c.d) return null;
  const e = interpolate(u, [0, 0.3], [0, 1], {...cl, easing: OUT}), o = interpolate(u, [c.d - 0.2, c.d], [1, 0], cl);
  if (c.tipo === 'titulo') return <AbsoluteFill style={{background: '#07090d', alignItems: 'center', justifyContent: 'center', opacity: o}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 200, color: AMAR, lineHeight: 0.95, transform: `scale(${1.3 - 0.3 * e})`}}>{c.l1}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 130, color: '#fff', lineHeight: 1}}>{c.l2}</div>
    <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 36, color: '#fff', marginTop: 50, letterSpacing: 2, opacity: interpolate(u, [1.0, 1.4], [0, 1], cl), background: '#c81e1e', padding: '10px 22px 6px'}}>{c.loop}</div>
  </AbsoluteFill>;
  if (c.tipo === 'cort') return <AbsoluteFill style={{background: AMAR, alignItems: 'center', justifyContent: 'center', clipPath: `inset(0 ${(1 - e) * 100}% 0 0)`, opacity: o}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 300, color: '#111', lineHeight: 0.9}}>#{c.n}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#111', letterSpacing: 2}}>{c.tema}</div>
  </AbsoluteFill>;
  if (c.tipo === 'final') return <AbsoluteFill style={{background: '#07090d', alignItems: 'center', justifyContent: 'flex-start', paddingTop: 170, opacity: interpolate(u, [0, 0.4], [0, 1], cl)}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 84, color: AMAR, textAlign: 'center', lineHeight: 1.05, transform: `translateY(${(1 - e) * 30}px)`}}>{c.l1}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 44, color: '#fff', marginTop: 24, letterSpacing: 2}}>{c.l2}</div>
  </AbsoluteFill>;
  if (c.tipo === 'mini') return <AbsoluteFill style={{background: '#07090d', alignItems: 'center', justifyContent: 'center', opacity: o}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 78, color: '#fff', textAlign: 'center', maxWidth: 1500, lineHeight: 1.1, transform: `translateY(${(1 - e) * 40}px)`, textShadow: sombra}}>{c.txt}</div>
  </AbsoluteFill>;
  return null;
};

// Props para los Shorts (Short35.tsx): fondo = solo imagen (copia desenfocada, sin audio ni rótulos); sinBadge; vozHasta / musHasta (s) = silenciar voz y efectos / música a partir de ahí.
export const Edicion35: React.FC<{fondo?: boolean; sinBadge?: boolean; vozHasta?: number; musHasta?: number; desde?: number; sfxVol?: number}> = ({fondo = false, sinBadge = false, vozHasta = 1e9, musHasta = 1e9, desde = -1, sfxVol = 1}) => {
  const f = useCurrentFrame(), t = f / FPS;
  const corta = (x: number, h: number, fade = 0.08) => interpolate(x, [h, h + fade], [1, 0], cl);   // h = fin medido de la voz: el fundido empieza ahí, no antes
  const entra = (x: number, fade = 0.35) => desde < 0 ? 1 : interpolate(x, [desde, desde + fade], [0, 1], cl);
  const enSilencio = (x: number) => P.silencios.some(s => x >= s.t && x < s.t + s.d);
  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{filter: 'contrast(1.06) saturate(1.06)'}}>{P.shots.map((s, k) => s.k === 'vid' ? <Sequence key={k} from={Math.round(s.t * FPS)} durationInFrames={Math.max(1, Math.round(s.d * FPS))}><VidPlano s={s} /></Sequence> : <Plano key={k} s={s} t={t} />)}</AbsoluteFill>
    {!fondo && <>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
    {P.cifras.map((c, k) => <Cifra key={k} c={c} t={t} />)}
    {P.textos.map((x, k) => <Texto key={k} x={x} t={t} />)}
    {P.notas.map((n, k) => <Nota key={k} n={n} t={t} />)}
    {P.pops.map((x, k) => <Pop key={k} x={x} t={t} />)}
    {P.etiquetas.map((x, k) => <Etiqueta key={k} x={x} t={t} />)}
    {!sinBadge && P.badges.map((x, k) => <Badge key={k} x={x} t={t} />)}
    {P.cartas.map((c, k) => <Carta key={k} c={c} t={t} />)}
    {/* voz */}
    {/* En un Short (desde > 0) cada pista que empezaba antes se recorta para que empiece en «desde»: si la Sequence empieza
        antes del fotograma 0, Remotion cuenta el «fr» del volumen desde que suena, no desde la Sequence, y los fundidos y
        el corte de la voz caían 1–2 s tarde (se colaba «Y el siguiente…»). */}
    {P.clips.map((c0, k) => {const o = Math.max(0, desde - c0.t); const c = {...c0, t: c0.t + o, src: c0.src + o, d: c0.d - o}; if (c.d <= 0.05) return null;
      return <Sequence key={'v' + k} from={Math.round(c.t * FPS)} durationInFrames={Math.round(c.d * FPS)}>
      <Audio src={staticFile(`datos20/v35/voz_b${c.b}.wav`)} startFrom={Math.round(c.src * FPS)} volume={(fr) => interpolate(fr, [0, 2, Math.round(c.d * FPS) - 2, Math.round(c.d * FPS)], [0, 1, 1, 0], cl) * corta(c.t + fr / FPS, vozHasta)} /></Sequence>;})}
    {/* música: una pista por tramo, según el tono; baja con la voz y se calla antes de cada revelación */}
    {/* sin silencios muertos: cada pista sigue (más baja) bajo el cartel del minigancho y se funde con la siguiente;
        la última llega hasta el final; la pausa antes de una revelación es solo de voz (música y un efecto suave siguen) */}
    {P.musica.map((m, k) => {const sig = P.musica[k + 1]; const fin = sig ? sig.t + 0.6 : P.total; const L = fin - (m.t - 0.3);
      const t0 = Math.max(m.t - 0.3, desde, 0), o = t0 - (m.t - 0.3); if (L - o <= 0.05) return null;
      return <Sequence key={'m' + k} from={Math.round(t0 * FPS)} durationInFrames={Math.round((L - o) * FPS)}>
      <Audio src={staticFile(`datos20/v35/mus/${m.n}.wav`)} startFrom={Math.round((m.from + o) * FPS)} volume={(fr) => {const x = t0 + fr / FPS;
        const sube = (a: number[]) => a.map((v, i) => i ? Math.max(v, a[i - 1] + 0.01 * i) : v);   // si la siguiente entra pronto, los puntos no se cruzan
        const env = sig ? interpolate(x, sube([m.t - 0.3, m.t + 0.2, Math.min(m.t + m.d, sig.t - 1.0), Math.min(m.t + m.d + 0.4, sig.t - 0.8), Math.min(m.t + m.d + 1.2, sig.t - 0.4), sig.t - 0.3, fin]), [0, 1, 1, 2.6, 2.6, 1.6, 0], cl)
                        : interpolate(x, sube([m.t - 0.3, m.t + 0.2, m.t + m.d, m.t + m.d + 0.8, fin - 2.5, fin]), [0, 1, 1, 2.2, 2.2, 0], cl);
        return m.v * env * corta(x, musHasta - 1.2, 1.2) * entra(x);}} /></Sequence>;})}
    {/* efectos */}
    {P.sfx.map((s, k) => <Sequence key={'s' + k} from={Math.max(0, Math.round(s.t * FPS))} durationInFrames={Math.round((MAXSFX[s.n] || 1.5) * FPS)}>
      <Audio src={staticFile(`datos20/sfx/${s.n}.wav`)} volume={(fr) => (s.t < desde - 0.02 ? 0 : 1) * (sfxVol === 1 ? 1 : sfxVol * (s.vs ?? 1)) * s.v * interpolate(fr / FPS, [(MAXSFX[s.n] || 1.5) - 0.4, MAXSFX[s.n] || 1.5], [1, 0], cl) * corta(s.t + fr / FPS, vozHasta)} /></Sequence>)}
    </>}
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: 0.04, mixBlendMode: 'overlay'}}><filter id="gp"><feTurbulence type="fractalNoise" baseFrequency="0.9" seed={f % 50} /></filter><rect width="1920" height="1080" filter="url(#gp)" /></svg>
  </AbsoluteFill>;
};
