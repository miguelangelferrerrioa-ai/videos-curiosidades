// @ts-nocheck
// Maquetas del vídeo 34 «20 datos que no sabías» (largo 16:9 + cortes verticales). Imágenes provisionales de vídeos anteriores.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/600.css';
import '@fontsource/jetbrains-mono/800.css';

const AMAR = '#FFD23F', SANS = 'Montserrat', MONO = 'JetBrains Mono';
const sombra = '0 0 30px rgba(0,0,0,0.9), 0 6px 0 rgba(0,0,0,0.6)';
const Fondo: React.FC<{src: string; blur?: number; z?: number; oy?: string}> = ({src, blur = 0, z = 1, oy = '40%'}) =>
  <AbsoluteFill style={{filter: `blur(${blur}px) saturate(1.05)`, transform: `scale(${z})`}}><Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `50% ${oy}`}} /></AbsoluteFill>;
const Barra: React.FC<{n: number; w: number}> = ({n, w}) => <div style={{position: 'absolute', left: 40, right: 40, top: 30, display: 'flex', gap: 6}}>
  {Array.from({length: 20}).map((_, k) => <div key={k} style={{flex: 1, height: w, borderRadius: 4, background: k < 20 - n ? 'rgba(255,255,255,0.35)' : k === 20 - n ? AMAR : 'rgba(255,255,255,0.12)'}} />)}
</div>;
const Sub: React.FC<{palabras: [string, boolean][]; y: number; size: number}> = ({palabras, y, size}) => <div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center'}}>
  <span style={{fontFamily: SANS, fontWeight: 800, fontSize: size, color: '#fff', textShadow: sombra, textTransform: 'uppercase', WebkitTextStroke: '3px #000', paintOrder: 'stroke'}}>
    {palabras.map(([w, c], k) => <span key={k} style={{color: c ? AMAR : '#fff', marginLeft: k ? size * 0.3 : 0}}>{w}</span>)}</span>
</div>;

export const Maqueta20: React.FC<{v: number}> = ({v}) => {
  if (v === 0) return <AbsoluteFill style={{background: '#000'}}>   {/* intro: montaje rápido de los mejores datos */}
    {[['centralia/final.jpg', 0], ['arbol/final.jpg', 1], ['centralia/humo.jpg', 2]].map(([s, k]) =>
      <div key={k} style={{position: 'absolute', top: 0, bottom: 0, left: `${k * 33.3 - 6}%`, width: '45%', clipPath: 'polygon(14% 0, 100% 0, 86% 100%, 0 100%)', overflow: 'hidden'}}>
        <Img src={staticFile(s)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div>)}
    <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0) 55%)'}} />
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 90, textAlign: 'center'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1, color: '#fff', textShadow: sombra}}><span style={{color: AMAR}}>20</span> DATOS QUE</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 150, lineHeight: 1, color: '#fff', textShadow: sombra}}>NO SABÍAS</div>
      <div style={{display: 'inline-block', marginTop: 24, background: AMAR, padding: '10px 30px 4px', fontFamily: SANS, fontWeight: 800, fontSize: 48, color: '#111'}}>EL Nº 1 TE VA A VOLAR LA CABEZA</div>
    </div>
  </AbsoluteFill>;
  if (v === 1) return <AbsoluteFill style={{background: '#000'}}>   {/* tarjeta de número (1 s entre datos) */}
    <Fondo src="arbol/final.jpg" blur={18} z={1.1} />
    <AbsoluteFill style={{background: 'rgba(0,0,0,0.45)'}} />
    <div style={{position: 'absolute', left: -100, right: -100, top: 330, height: 420, background: AMAR, transform: 'rotate(-4deg)'}} />
    <div style={{position: 'absolute', left: 140, top: 300, fontFamily: SANS, fontWeight: 800, fontSize: 420, lineHeight: 1, color: '#111', transform: 'rotate(-4deg)'}}>#15</div>
    <div style={{position: 'absolute', left: 900, top: 420, width: 900, fontFamily: SANS, fontWeight: 800, fontSize: 82, lineHeight: 1.05, color: '#111', transform: 'rotate(-4deg)'}}>EL BOSQUE QUE ES UN SOLO SER VIVO</div>
    <Barra n={15} w={10} />
  </AbsoluteFill>;
  if (v === 2) return <AbsoluteFill style={{background: '#000'}}>   {/* el dato en marcha */}
    <Fondo src="arbol/final.jpg" z={1.05} oy="55%" />
    <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.7) 0%, rgba(0,0,0,0) 35%), linear-gradient(90deg, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
    <Barra n={15} w={10} />
    <div style={{position: 'absolute', left: 40, top: 70, display: 'flex', gap: 14, alignItems: 'center'}}>
      <div style={{background: AMAR, padding: '6px 18px 2px', fontFamily: SANS, fontWeight: 800, fontSize: 44, color: '#111'}}>#15</div>
      <div style={{background: 'rgba(0,0,0,0.75)', padding: '8px 18px 4px', fontFamily: MONO, fontWeight: 800, fontSize: 34, color: '#fff'}}>📍 UTAH, EE. UU.</div>
    </div>
    <div style={{position: 'absolute', right: 70, top: 300, textAlign: 'right'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 170, lineHeight: 1, color: AMAR, textShadow: sombra}}>6.000 t</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 50, color: '#fff', textShadow: sombra}}>UN SOLO SER VIVO</div>
    </div>
    {/* minimapa */}
    <div style={{position: 'absolute', right: 70, top: 600, width: 330, height: 210, borderRadius: 18, background: '#16324a', border: '4px solid #fff', overflow: 'hidden'}}>
      <svg width="330" height="210"><path d="M30 60 L120 40 L230 50 L300 80 L290 150 L200 175 L90 165 L40 120 Z" fill="#c9b98f" /><circle cx="120" cy="95" r="12" fill="#ff3b30" stroke="#fff" strokeWidth="4" /></svg>
    </div>
    <Sub palabras={[['unos', false], ['40.000', true], ['álamos', false]]} y={880} size={84} />
  </AbsoluteFill>;
  // v === 3: corte vertical para TikTok/Shorts
  return <AbsoluteFill style={{background: '#000'}}>
    <Fondo src="arbol/final.jpg" z={1.05} />
    <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,0.8) 0%, rgba(0,0,0,0) 40%), linear-gradient(180deg, rgba(0,0,0,0.6) 0%, rgba(0,0,0,0) 25%)'}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 120, textAlign: 'center'}}>
      <div style={{display: 'inline-block', background: AMAR, padding: '8px 26px 2px', fontFamily: MONO, fontWeight: 800, fontSize: 44, color: '#111'}}>DATOS QUE NO SABÍAS · 3/7</div>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 110, lineHeight: 1.02, color: '#fff', textShadow: sombra, marginTop: 20}}>ESTE BOSQUE ES<br /><span style={{color: AMAR}}>UN SOLO SER VIVO</span></div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1180, textAlign: 'center'}}>
      <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 190, lineHeight: 1, color: AMAR, textShadow: sombra}}>6.000 t</div>
    </div>
    <Sub palabras={[['unos', false], ['40.000', true], ['álamos', false]]} y={1460} size={78} />
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 150, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 40, color: '#fff', textShadow: '0 0 12px #000'}}>▶ LOS 20 DATOS, EN EL VÍDEO COMPLETO DEL CANAL</div>
  </AbsoluteFill>;
};
