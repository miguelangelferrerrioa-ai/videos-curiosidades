// Ejemplos del estilo documental (usan las piezas de ./lib/doc). Render: npx remotion still src/index.ts DocMapa out.png
import React from 'react';
import {Amb, Gancho, Escala, Mapa, Tiempo} from './lib/doc';

export const DocGancho: React.FC = () => (
  <Gancho kicker="DATO 01 · LONDRES, 1928" cifra="1 moho" frase={<>en una placa<br/>olvidada</>} sub={<>Un descuido de vacaciones… <Amb>salvó millones de vidas</Amb></>}/>
);
export const DocEscala: React.FC = () => (
  <Escala kicker="ESCALA" n={109} grande="Sol · 1.391.000 km" pequeno="Tierra · 12.742 km" sub={<>Para cruzar el Sol harían falta <Amb>109 Tierras</Amb> en fila</>}/>
);
export const DocMapa: React.FC = () => (
  <Mapa kicker="DÓNDE PASÓ" sub={<>Tres sitios, <Amb>un mismo mapa</Amb></>} puntos={[
    {n: 'Surtsey', c: [-20.6, 63.3], y: 1963},
    {n: 'Halifax', c: [-63.6, 44.6], y: 1917, dy: 190},
    {n: 'Monowi', c: [-98.3, 42.8], y: 2020, lado: 'left'},
  ]}/>
);
export const DocTiempo: React.FC = () => (
  <Tiempo kicker="LÍNEA DE TIEMPO" sub={<>Cuatro inventos, <Amb>un mismo error</Amb>: mirar donde nadie miraba</>} eventos={[
    {y: 1895, t: 'Rayos X', d: 'Röntgen ve sus propios huesos'},
    {y: 1928, t: 'Penicilina', d: 'Un moho en una placa olvidada'},
    {y: 1945, t: 'Microondas', d: 'Una chocolatina derretida'},
    {y: 1964, t: 'Big Bang', d: 'Un ruido que no era de las palomas'},
  ]}/>
);
