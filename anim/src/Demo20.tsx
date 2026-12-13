// @ts-nocheck
// Demo de transiciones y fotos reales para el vídeo 34 «20 datos que no sabías» (16:9). Escenas 3D provisionales de vídeos
// anteriores + fotos de Wikimedia Commons (public/datos20/). Cada bloque lleva un rótulo pequeño con el nombre de la transición.
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/jetbrains-mono/800.css';

const FPS = 30, AMAR = '#FFD23F', SANS = 'Montserrat', MONO = 'JetBrains Mono';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const BACK = Easing.bezier(0.34, 1.56, 0.64, 1), OUT = Easing.out(Easing.cubic);
const sombra = '0 0 30px rgba(0,0,0,0.9), 0 6px 0 rgba(0,0,0,0.6)';
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
export const DEMO = {
  escena1: 'arbol/calle.mp4', escena2: 'centralia/pueblo.mp4',
  foto1: 'datos20/06_1.jpg', foto2: 'datos20/04_0.jpg', foto3: 'datos20/07_0.jpg',
  cred1: 'Pando · Wikimedia Commons', cred2: 'Hombre de Tollund · Wikimedia Commons', cred3: 'Boston, 1919 · Wikimedia Commons',
};
const Video: React.FC<{src: string; z?: number}> = ({src, z = 1.05}) => <AbsoluteFill style={{transform: `scale(${z})`}}>
  <OffthreadVideo src={staticFile(src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>;
const Foto: React.FC<{src: string; t: number; d: number; z0?: number; z1?: number}> = ({src, t, d, z0 = 1.05, z1 = 1.18}) =>
  <AbsoluteFill style={{transform: `scale(${interpolate(t, [0, d], [z0, z1], cl)})`}}><Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>;
const Rotulo: React.FC<{txt: string}> = ({txt}) => <div style={{position: 'absolute', right: 30, bottom: 26, background: 'rgba(0,0,0,0.7)', padding: '6px 16px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 26, color: '#9fe'}}>DEMO · {txt}</div>;
const Cred: React.FC<{txt: string}> = ({txt}) => <div style={{position: 'absolute', left: 30, bottom: 26, fontFamily: MONO, fontWeight: 800, fontSize: 24, color: 'rgba(255,255,255,0.85)', textShadow: '0 0 8px #000'}}>FOTO REAL · {txt}</div>;
const Sub: React.FC<{txt: string; clave: string}> = ({txt, clave}) => <div style={{position: 'absolute', left: 0, right: 0, top: 880, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 76, color: '#fff', WebkitTextStroke: '3px #000', paintOrder: 'stroke', textShadow: sombra}}>
  {txt.split(' ').map((w, k) => <span key={k} style={{color: w === clave ? AMAR : '#fff', marginLeft: k ? 22 : 0}}>{w}</span>)}</div>;
const Barra: React.FC<{n: number}> = ({n}) => <div style={{position: 'absolute', left: 40, right: 40, top: 30, display: 'flex', gap: 6}}>
  {Array.from({length: 20}).map((_, k) => <div key={k} style={{flex: 1, height: 10, borderRadius: 4, background: k < 20 - n ? 'rgba(255,255,255,0.35)' : k === 20 - n ? AMAR : 'rgba(255,255,255,0.12)'}} />)}</div>;

// barrido: la imagen sale disparada a un lado con desenfoque de movimiento y entra la siguiente
const Barrido: React.FC<{t: number; a: React.ReactNode; b: React.ReactNode; d?: number}> = ({t, a, b, d = 0.35}) => {
  const u = interpolate(t, [0, d], [0, 1], {...cl, easing: Easing.inOut(Easing.cubic)}), bl = Math.sin(Math.PI * u) * 40;
  return <AbsoluteFill style={{overflow: 'hidden'}}>
    <AbsoluteFill style={{transform: `translateX(${-u * 100}%)`, filter: `blur(${bl}px)`}}>{a}</AbsoluteFill>
    <AbsoluteFill style={{transform: `translateX(${(1 - u) * 100}%)`, filter: `blur(${bl}px)`}}>{b}</AbsoluteFill>
  </AbsoluteFill>;
};

export const Demo20: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS;
  const B = [0, 3.2, 4.6, 8.6, 12.2, 15.8, 19.4];   // escena · tarjeta · polaroid · zoom a la foto · glitch al periódico · flash
  return <AbsoluteFill style={{background: '#000'}}>
    {/* 1. escena 3D del dato */}
    {t < B[1] + 0.4 && <AbsoluteFill><Video src={DEMO.escena1} /><Sub txt="un bosque entero que es UN solo ser vivo" clave="UN" /></AbsoluteFill>}
    {/* 2. barrido + tarjeta de número */}
    {t >= B[1] && t < B[2] + 0.4 && <Barrido t={t - B[1]} a={<Video src={DEMO.escena1} />} b={<AbsoluteFill style={{background: '#111'}}>
      <AbsoluteFill style={{filter: 'blur(18px) brightness(0.6)'}}><Img src={staticFile(DEMO.foto1)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
      <div style={{position: 'absolute', left: -100, right: -100, top: 330, height: 420, background: AMAR, transform: `rotate(-4deg) scaleX(${interpolate(t - B[1], [0.2, 0.5], [0, 1], {...cl, easing: OUT})})`}} />
      <div style={{position: 'absolute', left: 140, top: 300, fontFamily: SANS, fontWeight: 800, fontSize: 420, lineHeight: 1, color: '#111', transform: `rotate(-4deg) scale(${interpolate(t - B[1], [0.3, 0.55], [1.6, 1], {...cl, easing: BACK})})`, opacity: interpolate(t - B[1], [0.3, 0.4], [0, 1], cl)}}>#14</div>
      <div style={{position: 'absolute', left: 900, top: 420, width: 900, fontFamily: SANS, fontWeight: 800, fontSize: 82, lineHeight: 1.05, color: '#111', transform: 'rotate(-4deg)', opacity: interpolate(t - B[1], [0.45, 0.6], [0, 1], cl)}}>EL BOSQUE QUE ES UN SOLO SER VIVO</div>
    </AbsoluteFill>} />}
    {t >= B[1] && t < B[2] && <Rotulo txt="BARRIDO + TARJETA DE NÚMERO" />}
    {/* 3. escena 3D + la foto real entra como polaroid */}
    {t >= B[2] && t < B[3] + 0.3 && (() => {const u = t - B[2]; const z = interpolate(u, [0, 0.35], [1.25, 1], {...cl, easing: OUT});
      return <AbsoluteFill>
        <AbsoluteFill style={{transform: `scale(${z})`, filter: `blur(${interpolate(u, [0, 0.3], [20, 0], cl)}px)`}}><Video src={DEMO.escena2} /></AbsoluteFill>
        <AbsoluteFill style={{background: 'rgba(0,0,0,0.35)', opacity: interpolate(u, [0.6, 0.9], [0, 1], cl)}} />
        <div style={{position: 'absolute', left: 560, top: 150, width: 800, padding: '22px 22px 70px', background: '#f7f5ef', boxShadow: '0 30px 80px rgba(0,0,0,0.7)',
          transform: `translateY(${interpolate(u, [0.6, 1.0], [900, 0], {...cl, easing: BACK})}px) rotate(${interpolate(u, [0.6, 1.0, 4], [12, -4, -2], cl)}deg) scale(${interpolate(u, [1, 4], [1, 1.05], cl)})`}}>
          <Img src={staticFile(DEMO.foto1)} style={{width: '100%', height: 520, objectFit: 'cover'}} />
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 16, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 34, color: '#222'}}>PANDO, UTAH · FOTO REAL</div>
        </div>
        <Sub txt="47.000 troncos con las MISMAS raíces" clave="MISMAS" />
      </AbsoluteFill>;})()}
    {t >= B[2] && t < B[3] && <Rotulo txt="ZOOM DE ENTRADA + FOTO POLAROID" />}
    {/* 4. zoom que atraviesa hacia la foto a pantalla completa */}
    {t >= B[3] && t < B[4] + 0.3 && (() => {const u = t - B[3];
      const zin = interpolate(u, [0, 0.3], [1, 3.5], {...cl, easing: Easing.in(Easing.cubic)}), o = interpolate(u, [0.15, 0.3], [1, 0], cl);
      return <AbsoluteFill>
        <Foto src={DEMO.foto2} t={u} d={3.6} z0={1.4} z1={1.15} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.7) 100%)'}} />
        {u < 0.3 && <AbsoluteFill style={{transform: `scale(${zin})`, opacity: o, filter: `blur(${u * 40}px)`}}><Video src={DEMO.escena2} /></AbsoluteFill>}
        <Cred txt={DEMO.cred2} />
        <div style={{position: 'absolute', right: 70, top: 300, textAlign: 'right', transform: `scale(${interpolate(u, [0.8, 1.05], [1.6, 1], {...cl, easing: BACK})})`, opacity: interpolate(u, [0.8, 0.9], [0, 1], cl)}}>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 170, lineHeight: 1, color: AMAR, textShadow: sombra}}>2.400</div>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#fff', textShadow: sombra}}>AÑOS EN UN PANTANO</div>
        </div>
      </AbsoluteFill>;})()}
    {t >= B[3] && t < B[4] && <Rotulo txt="ZOOM QUE ATRAVIESA + FOTO A PANTALLA COMPLETA" />}
    {/* 5. glitch al titular de periódico (recreación) sobre la foto de archivo */}
    {t >= B[4] && t < B[5] + 0.3 && (() => {const u = t - B[4]; const g = interpolate(u, [0, 0.25], [1, 0], cl);
      return <AbsoluteFill style={{background: '#000'}}>
        <AbsoluteFill style={{filter: 'grayscale(1) contrast(1.2)'}}><Foto src={DEMO.foto3} t={u} d={3.6} z0={1.08} z1={1.2} /></AbsoluteFill>
        {g > 0 && Array.from({length: 8}).map((_, k) => <div key={k} style={{position: 'absolute', left: 0, right: 0, top: hash(f, k) * 1080, height: 20 + hash(k, f) * 80, background: `rgba(${k % 2 ? 255 : 0},${k % 3 ? 210 : 255},${k % 2 ? 60 : 255},${0.5 * g})`, transform: `translateX(${(hash(k, f + 1) - 0.5) * 300 * g}px)`}} />)}
        <div style={{position: 'absolute', left: 200, top: 120, width: 760, padding: '30px 36px', background: '#efe8d6', boxShadow: '0 30px 80px rgba(0,0,0,0.75)',
          transform: `rotate(-3deg) scale(${interpolate(u, [0.4, 0.7], [0.6, 1], {...cl, easing: BACK})})`, opacity: interpolate(u, [0.4, 0.5], [0, 1], cl)}}>
          <div style={{fontFamily: 'Georgia, serif', fontWeight: 700, fontSize: 40, color: '#222', textAlign: 'center', borderBottom: '3px solid #222', paddingBottom: 8}}>BOSTON · 16 DE ENERO DE 1919</div>
          <div style={{fontFamily: 'Georgia, serif', fontWeight: 900, fontSize: 74, lineHeight: 1.02, color: '#111', marginTop: 16}}>OLA DE MELAZA ARRASA EL NORTH END</div>
          <div style={{fontFamily: MONO, fontWeight: 800, fontSize: 22, color: '#a33', marginTop: 14}}>RECREACIÓN DEL TITULAR</div>
        </div>
        <Cred txt={DEMO.cred3} />
      </AbsoluteFill>;})()}
    {t >= B[4] && t < B[5] && <Rotulo txt="GLITCH + RECORTE DE PERIÓDICO" />}
    {/* 6. flash blanco a la siguiente escena */}
    {t >= B[5] && (() => {const u = t - B[5];
      return <AbsoluteFill>
        <Video src={DEMO.escena2} z={interpolate(u, [0, 3.6], [1.15, 1.05], cl)} />
        <AbsoluteFill style={{background: '#fff', opacity: interpolate(u, [0, 0.07, 0.35], [1, 1, 0], cl)}} />
        <Sub txt="y el siguiente es todavía MÁS raro" clave="MÁS" />
        <Rotulo txt="FLASH BLANCO" />
      </AbsoluteFill>;})()}
    {[['whoosh-fast-medium', 3.1, 0.7], ['cinematic-drum-big', 3.55, 0.6], ['whoosh-fast-medium', 4.6, 0.5], ['impact-deep-hard', 5.4, 0.5], ['whoosh-medium-hard', 8.5, 0.8],
      ['impact-deep-hard', 9.45, 0.55], ['digital-glitch-clear', 12.2, 0.6], ['cinematic-drum-big', 12.7, 0.5], ['impact-deep-hard', 15.8, 0.7]].map(([n, a, v], k) =>
      <Sequence key={k} from={Math.round((a as number) * FPS)}><Audio src={staticFile(`datos20/sfx/${n}.wav`)} volume={v as number} /></Sequence>)}
    <Barra n={14} />
  </AbsoluteFill>;
};
