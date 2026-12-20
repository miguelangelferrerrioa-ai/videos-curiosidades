// Portadas de prueba con las reglas nuevas (pendientes de su sí). 1080x1920; zonas seguras de Shorts/TikTok marcadas en la versión «guia».
import React from 'react';
import {AbsoluteFill, Img} from 'remotion';
import {C, F} from './lib/doc';
import ryu from './portadas_prueba/ryu.jpg';
import globos from './portadas_prueba/globos.jpg';
import sombra from './portadas_prueba/sombra.jpg';
import bRyu from './portadas_prueba/b_ryu.jpg';
import bGlobos from './portadas_prueba/b_globos.jpg';
import bPov from './portadas_prueba/b_pov.jpg';

const SEG = {top: 260, bottom: 480, right: 160, left: 60}; // lo que tapan la interfaz y los botones
const Guia: React.FC = () => <>
  <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: SEG.top, background: '#ff000033'}}/>
  <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: SEG.bottom, background: '#ff000033'}}/>
  <div style={{position: 'absolute', right: 0, top: SEG.top, bottom: SEG.bottom, width: SEG.right, background: '#ff000033'}}/>
</>;

const Corto: React.FC<{img: string; cifra: string; palabra: string; color: string; filtro?: string; guia?: boolean}> = ({img, cifra, palabra, color, filtro, guia}) => (
  <AbsoluteFill style={{background: C.bg, fontFamily: F}}>
    <Img src={img} style={{width: '100%', height: '100%', objectFit: 'cover', filter: filtro ?? 'brightness(0.8) contrast(1.3) saturate(0.7)'}}/>
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.bg}00 35%, ${C.bg}B0 62%, ${C.bg}F2 100%)`}}/>
    <AbsoluteFill style={{background: `radial-gradient(900px 700px at 45% 62%, ${color}22, transparent 70%)`, mixBlendMode: 'screen'}}/>
    <div style={{position: 'absolute', left: SEG.left + 20, right: SEG.right, top: 880, textAlign: 'left'}}>
      <div style={{fontSize: cifra.length < 3 ? 560 : 300, fontWeight: 800, lineHeight: 0.88, color, textShadow: `0 0 60px ${color}88, 0 8px 30px #000`}}>{cifra}</div>
      <div style={{fontSize: 110, fontWeight: 800, color: C.txt, marginTop: 10, letterSpacing: 2, textShadow: '0 6px 24px #000'}}>{palabra}</div>
    </div>
    {guia && <Guia/>}
  </AbsoluteFill>
);

const Pov: React.FC<{guia?: boolean}> = ({guia}) => (
  <AbsoluteFill style={{background: '#000', fontFamily: F}}>
    <Img src={sombra} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(1.9) contrast(1.15)'}}/>
    <AbsoluteFill style={{background: 'radial-gradient(80% 60% at 50% 40%, transparent 45%, #000000B0 100%)'}}/>
    <div style={{position: 'absolute', left: SEG.left + 20, right: SEG.right, top: 1180, fontSize: 150, fontWeight: 800, lineHeight: 0.95, color: C.txt, textShadow: '0 0 40px #000, 0 6px 20px #000'}}>
      ESTÁ<br/><span style={{color: C.amb}}>DENTRO</span>
    </div>
    {guia && <Guia/>}
  </AbsoluteFill>
);

export const PortadaRyu = () => <Corto img={ryu} cifra="0" palabra="HUÉSPEDES" color={C.amb}/>;
export const PortadaGlobos = () => <Corto img={globos} cifra="1,5 M" palabra="GLOBOS" color={C.cel} filtro="brightness(0.65) contrast(1.2) saturate(1.1)"/>;
export const PortadaPov = () => <Pov/>;
export const PortadaRyuGuia = () => <Corto img={ryu} cifra="0" palabra="HUÉSPEDES" color={C.amb} guia/>;
export const PortadaPovGuia = () => <Pov guia/>;

/* ---------- v2: fondo renderizado en Blender (noche #0B1220, recorte, ojo integrado) + texto según la identidad por categoría ---------- */
const CortoB: React.FC<{img: string; cifra: string; palabra: string; top?: number}> = ({img, cifra, palabra, top = 1080}) => (
  <AbsoluteFill style={{background: C.bg, fontFamily: F}}>
    <Img src={img} style={{width: '100%', height: '100%', objectFit: 'cover'}}/>
    <AbsoluteFill style={{background: top < 900 ? `linear-gradient(180deg, ${C.bg}E0 0%, ${C.bg}99 30%, ${C.bg}00 52%)` : `linear-gradient(180deg, ${C.bg}00 45%, ${C.bg}AA 70%, ${C.bg}E6 100%)`}}/>
    <div style={{position: 'absolute', left: SEG.left + 20, right: SEG.right, top}}>
      <div style={{fontSize: cifra.length < 3 ? 470 : cifra.length < 6 ? 250 : 200, whiteSpace: 'nowrap', fontWeight: 800, lineHeight: 0.88, color: C.cel, textShadow: `0 0 50px ${C.cel}99, 0 8px 30px #000`}}>{cifra}</div>
      <div style={{fontSize: 108, fontWeight: 800, color: C.txt, marginTop: 6, letterSpacing: 2, textShadow: '0 6px 24px #000'}}>{palabra}</div>
    </div>
  </AbsoluteFill>
);
const PovB: React.FC = () => (
  <AbsoluteFill style={{background: '#000', fontFamily: F}}>
    <Img src={bPov} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'contrast(1.15)'}}/>
    <AbsoluteFill style={{background: 'radial-gradient(85% 65% at 50% 45%, transparent 50%, #000000C0 100%)'}}/>
    <div style={{position: 'absolute', left: SEG.left + 20, right: SEG.right, top: 290, textAlign: 'right', fontSize: 150, fontWeight: 800, lineHeight: 0.95, color: C.txt, textShadow: '0 0 40px #000, 0 6px 20px #000'}}>
      ESTÁ<br/><span style={{color: C.amb}}>DENTRO</span>
    </div>
  </AbsoluteFill>
);
export const PortadaRyuB = () => <CortoB img={bRyu} cifra="0" palabra="HUÉSPEDES" top={1060}/>;
export const PortadaGlobosB = () => <CortoB img={bGlobos} cifra="1,5 M" palabra="GLOBOS" top={300}/>;
export const PortadaPovB = () => <PovB/>;

/* ---------- finales: imagen final de Blender (src/portadas_prueba/f_*.jpg) + cifra y palabra en cian (Shorts) ---------- */
import fRyu from './portadas_prueba/f_ryugyong.jpg';
import fGlobos from './portadas_prueba/f_balloonfest.jpg';
import fPov from './portadas_prueba/f_traductor.jpg';
import fKodak from './portadas_prueba/f_kodak.jpg';
import fKongo from './portadas_prueba/f_kongo.jpg';
import fMattoon from './portadas_prueba/f_mattoon.jpg';
import fBitcoin from './portadas_prueba/f_bitcoin.jpg';
import fDif from './portadas_prueba/f_diferencial.jpg';
export const FINALES: Record<string, {img: string; cifra: string; palabra: string; top: number}> = {
  '45_kodak': {img: fKodak, cifra: '1,5 KG', palabra: 'URANIO', top: 1080},
  '46_kongo': {img: fKongo, cifra: '1.428', palabra: 'AÑOS', top: 1080},
  '47_mattoon': {img: fMattoon, cifra: '32 KM', palabra: 'PROHIBIDO', top: 1080},
  '48_bitcoin': {img: fBitcoin, cifra: '8.000', palabra: 'BITCOINS', top: 300},
  '49_ryugyong': {img: fRyu, cifra: '0', palabra: 'HUÉSPEDES', top: 1060},
  '50_balloonfest': {img: fGlobos, cifra: '1,5 M', palabra: 'GLOBOS', top: 300},
  '51_diferencial': {img: fDif, cifra: '0', palabra: 'CURVAS', top: 1020},
};
export const PortadaFinal: React.FC<{id: string}> = ({id}) => {const x = FINALES[id]; return <CortoB img={x.img} cifra={x.cifra} palabra={x.palabra} top={x.top}/>;};
export const PortadaPovFinal: React.FC = () => (
  <AbsoluteFill style={{background: '#000', fontFamily: F}}>
    <Img src={fPov} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'contrast(1.15)'}}/>
    <AbsoluteFill style={{background: 'radial-gradient(85% 65% at 50% 45%, transparent 50%, #000000C0 100%)'}}/>
    <div style={{position: 'absolute', left: SEG.left + 20, right: SEG.right, top: 290, textAlign: 'right', fontSize: 150, fontWeight: 800, lineHeight: 0.95, color: C.txt, textShadow: '0 0 40px #000, 0 6px 20px #000'}}>
      ESTÁ<br/><span style={{color: C.amb}}>DENTRO</span>
    </div>
  </AbsoluteFill>
);
