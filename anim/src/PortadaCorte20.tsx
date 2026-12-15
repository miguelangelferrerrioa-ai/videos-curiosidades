// @ts-nocheck
// Portadas verticales (1080×1920) de los 7 Shorts del vídeo 34: escena de Blender a pantalla completa + gancho en 2 líneas
// en el tercio superior (lejos de los botones de TikTok, que tapan abajo y a la derecha) + logo.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {AMAR, SANS, MONO, sombra} from './d20/comun';

export const PORTADAS_CORTE = [
  {id: 'PortadaCorte20b', n: 1, nombre: 'pollo-sin-cabeza', esc: '16_a', l1: 'ESTE POLLO VIVIÓ', l2: '18 MESES SIN CABEZA'},
  {id: 'PortadaCorte20g', n: 2, nombre: 'lago-que-petrifica', esc: '01_c', l1: 'EL LAGO QUE CONVIERTE', l2: 'ANIMALES EN PIEDRA'},
  {id: 'PortadaCorte20e', n: 3, nombre: 'ola-de-melaza', esc: '07_a', l1: 'UNA OLA DE MELAZA', l2: 'ARRASÓ BOSTON'},
  {id: 'PortadaCorte20a', n: 4, nombre: 'pueblo-en-un-edificio', esc: '19_a', l1: 'UN PUEBLO ENTERO', l2: 'EN UN SOLO EDIFICIO'},
  {id: 'PortadaCorte20c', n: 5, nombre: 'cucharada-de-estrella', esc: '18_c', l1: 'UNA CUCHARADA QUE PESA', l2: '1.000 MILLONES DE T'},
  {id: 'PortadaCorte20d', n: 6, nombre: 'tiburon-de-400-anos', esc: '13_a', l1: 'ESTE TIBURÓN PUEDE', l2: 'TENER 400 AÑOS'},
  {id: 'PortadaCorte20f', n: 7, nombre: 'frontera-dentro-de-casas', esc: '14_a', l1: 'UNA FRONTERA QUE PASA', l2: 'DENTRO DE LAS CASAS'},
];

// vídeo 35: un invento por Short (el nombre del invento en la portada, como en el título)
export const PORTADAS_CORTE35 = [
  {id: 'PortadaCorte35a', n: 1, nombre: 'microondas-chocolatina', esc: 'v35/esc/05_a', l1: 'EL MICROONDAS NACIÓ', l2: 'DE UNA CHOCOLATINA'},
  {id: 'PortadaCorte35b', n: 2, nombre: 'penicilina-por-descuido', esc: 'v35/esc/02_b', l1: 'LA PENICILINA', l2: 'FUE UN DESCUIDO'},
  {id: 'PortadaCorte35c', n: 3, nombre: 'rayos-x-por-error', esc: 'v35/esc/04_a', l1: 'LOS RAYOS X', l2: 'FUERON UN ERROR'},
  {id: 'PortadaCorte35d', n: 4, nombre: 'super-glue-fracaso', esc: 'v35/esc/09_a', l1: 'EL SUPER GLUE', l2: 'ERA UN FRACASO'},
  {id: 'PortadaCorte35e', n: 5, nombre: 'palomas-big-bang', esc: 'v35/esc/01_a', l1: 'UNAS PALOMAS Y', l2: 'EL ECO DEL BIG BANG'},
  {id: 'PortadaCorte35f', n: 6, nombre: 'velcro-perro-cardos', esc: 'v35/esc/08_b', l1: 'EL VELCRO SALIÓ', l2: 'DE UNOS CARDOS'},
  {id: 'PortadaCorte35g', n: 7, nombre: 'posit-pegamento-fallido', esc: 'v35/esc/06_a', l1: 'EL PÓSIT ERA UN', l2: 'PEGAMENTO FALLIDO'},
];

export const PortadaCorte20: React.FC<{esc: string; l1: string; l2: string}> = ({esc, l1, l2}) => <AbsoluteFill style={{background: '#000'}}>
  <AbsoluteFill style={{transform: 'scale(1.06)'}}><Img src={staticFile(esc.includes('/') ? `datos20/${esc}_v.jpg` : `datos20/esc/${esc}_v.jpg`)} style={{width: 1080, height: 1920, objectFit: 'cover'}} /></AbsoluteFill>
  <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0.35) 38%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)'}} />
  <div style={{position: 'absolute', left: 60, right: 60, top: 330, textAlign: 'center'}}>
    <div style={{display: 'inline-block', fontFamily: MONO, fontWeight: 800, fontSize: 30, color: '#111', background: AMAR, padding: '8px 18px 4px', borderRadius: 6, letterSpacing: 4, marginBottom: 30}}>¿SABÍAS QUE…?</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: l1.length > 18 ? 84 : 96, color: '#fff', lineHeight: 1.02, textShadow: sombra}}>{l1}</div>
    <div style={{fontFamily: SANS, fontWeight: 800, fontSize: l2.length > 17 ? 100 : 118, color: AMAR, lineHeight: 1.0, marginTop: 14, textShadow: sombra}}>{l2}</div>
  </div>
  <Img src={staticFile('datos20/logo.png')} style={{position: 'absolute', left: 60, bottom: 260, width: 110, height: 110}} />
</AbsoluteFill>;
