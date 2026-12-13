// @ts-nocheck
// Portada del vídeo 34 (1920×1080): escena del lago Natron + pájaro «de piedra», titular enorme y 3 miniaturas de otros datos.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {AMAR, SANS, MONO, sombra} from './d20/comun';

export const Portada20: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{transform: 'scale(1.08)', transformOrigin: '70% 50%'}}><Img src={staticFile('datos20/esc/01_a_h.jpg')} style={{width: 1920, height: 1080, objectFit: 'cover'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,0.88) 0%, rgba(0,0,0,0.55) 45%, rgba(0,0,0,0) 70%)'}} />
  <div style={{position: 'absolute', left: 80, top: 120}}>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 330, color: AMAR, lineHeight: 0.85, letterSpacing: -14, textShadow: sombra}}>20</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 132, color: '#fff', lineHeight: 0.95, textShadow: sombra}}>DATOS QUE<br />NO SABÍAS</div>
    <div style={{display: 'inline-block', marginTop: 30, background: '#e8202a', color: '#fff', fontFamily: SANS, fontWeight: 800, fontSize: 48, padding: '10px 22px 6px', borderRadius: 8, transform: 'rotate(-2deg)'}}>EL Nº1 CONVIERTE ANIMALES EN PIEDRA</div>
  </div>
  {['19_a', '16_a', '06_a'].map((s, k) => <div key={k} style={{position: 'absolute', right: 70, top: 90 + k * 300, width: 420, height: 250, border: '6px solid #fff', borderRadius: 10, overflow: 'hidden', boxShadow: '0 16px 40px rgba(0,0,0,0.6)', transform: `rotate(${[2, -2, 1.5][k]}deg)`}}>
    <Img src={staticFile(`datos20/esc/${s}_h.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div>)}
  <Img src={staticFile('datos20/logo.png')} style={{position: 'absolute', left: 80, bottom: 50, width: 90, height: 90}} />
</AbsoluteFill>;
