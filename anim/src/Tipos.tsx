// Bocetos de tipografía para el canal (paleta común). Cada Still = una propuesta.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import '@fontsource/montserrat/600.css'; import '@fontsource/montserrat/800.css';
import '@fontsource/bebas-neue/400.css'; import '@fontsource/inter/500.css'; import '@fontsource/inter/800.css';
import '@fontsource/space-grotesk/500.css'; import '@fontsource/space-grotesk/700.css'; import '@fontsource/space-mono/700.css';
import '@fontsource/unbounded/500.css'; import '@fontsource/unbounded/800.css';
import '@fontsource/archivo-black/400.css'; import '@fontsource/archivo/600.css';

const C = {bg: '#0B1220', txt: '#F8FAFC', sec: '#94A3B8', amb: '#F59E0B', cel: '#38BDF8'};
type T = {nombre: string; tit: string; titW: number; cuerpo: string; cuerpoW: number; cifra: string; cifraW: number; esc?: number; track?: number; mayus?: boolean};
export const TIPOS: Record<string, T> = {
  Actual: {nombre: 'ACTUAL · Montserrat', tit: 'Montserrat', titW: 800, cuerpo: 'Montserrat', cuerpoW: 600, cifra: 'Montserrat', cifraW: 800},
  Cine: {nombre: 'CINE DOCUMENTAL · Bebas Neue + Inter', tit: 'Bebas Neue', titW: 400, cuerpo: 'Inter', cuerpoW: 800, cifra: 'Bebas Neue', cifraW: 400, esc: 1.3, track: 4, mayus: true},
  Tech: {nombre: 'CIENTÍFICO-TECH · Space Grotesk + Space Mono', tit: 'Space Grotesk', titW: 700, cuerpo: 'Space Grotesk', cuerpoW: 700, cifra: 'Space Mono', cifraW: 700, esc: 0.92},
  Propia: {nombre: 'MODERNA PROPIA · Unbounded', tit: 'Unbounded', titW: 800, cuerpo: 'Unbounded', cuerpoW: 500, cifra: 'Unbounded', cifraW: 800, esc: 0.82},
  Editorial: {nombre: 'EDITORIAL FUERTE · Archivo Black + Archivo', tit: 'Archivo Black', titW: 400, cuerpo: 'Archivo', cuerpoW: 600, cifra: 'Archivo Black', cifraW: 400, esc: 0.8},
};

export const Tipo: React.FC<{id: string}> = ({id}) => {
  const t = TIPOS[id], e = t.esc ?? 1, up = (s: string) => (t.mayus ? s.toUpperCase() : s);
  return (
    <AbsoluteFill style={{background: `radial-gradient(1400px 900px at 70% 30%, #14213D 0%, ${C.bg} 70%)`, color: C.txt, padding: '70px 90px'}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
        <div style={{width: 10, height: 40, background: C.amb, borderRadius: 3}}/>
        <div style={{fontFamily: t.cuerpo, fontWeight: t.cuerpoW, fontSize: 30, letterSpacing: 6, color: C.sec}}>DATO 07 · LONDRES, 1928</div>
      </div>
      <div style={{fontFamily: t.cifra, fontWeight: t.cifraW, fontSize: 250 * e, lineHeight: 1, color: C.amb, marginTop: 40, letterSpacing: t.track}}>1.391.000 km</div>
      <div style={{fontFamily: t.tit, fontWeight: t.titW, fontSize: 120 * e, lineHeight: 1.02, marginTop: 20, letterSpacing: t.track}}>{up('Un moho en una')}<br/>{up('placa olvidada')}</div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 150, textAlign: 'center', fontFamily: t.cuerpo, fontWeight: t.cuerpoW, fontSize: 56}}>
        Un descuido de vacaciones… <span style={{color: C.amb}}>salvó millones de vidas</span>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 40, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 30, color: C.bg, background: C.cel, padding: '10px 0'}}>{t.nombre}</div>
    </AbsoluteFill>
  );
};
export const TipoActual = () => <Tipo id="Actual"/>;
export const TipoCine = () => <Tipo id="Cine"/>;
export const TipoTech = () => <Tipo id="Tech"/>;
export const TipoPropia = () => <Tipo id="Propia"/>;
export const TipoEditorial = () => <Tipo id="Editorial"/>;
