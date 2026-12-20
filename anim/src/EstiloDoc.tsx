// Ejemplos del estilo documental (piezas animadas de ./lib/doc). Como Still muestran el estado final.
import React from 'react';
import {Gancho, Escala, Mapa, Tiempo} from './lib/doc';

export const DocGancho: React.FC = () => (
  <Gancho kicker="DATO 01 · LONDRES, 1928" cifra="1 moho" frase={'en una placa\nolvidada'} sub="Un descuido de vacaciones… *salvó millones de vidas*" progreso={0.2}/>
);
export const DocEscala: React.FC = () => (
  <Escala kicker="ESCALA" n={109} grande="Sol · 1.391.000 km" pequeno="Tierra · 12.742 km" sub="Para cruzar el Sol harían falta *109 Tierras* en fila" progreso={0.3}/>
);
export const DocMapa: React.FC = () => (
  <Mapa kicker="DÓNDE PASÓ" sub="Tres sitios, *un mismo mapa*" progreso={0.62} puntos={[
    {n: 'Surtsey', c: [-20.6, 63.3], y: 1963},
    {n: 'Halifax', c: [-63.6, 44.6], y: 1917, dy: 190},
    {n: 'Monowi', c: [-98.3, 42.8], y: 2020, lado: 'left'},
  ]}/>
);
export const DocTiempo: React.FC = () => (
  <Tiempo kicker="LÍNEA DE TIEMPO" sub="Cuatro inventos, *un mismo error:* mirar donde nadie miraba" progreso={0.45} eventos={[
    {y: 1895, t: 'Rayos X', d: 'Röntgen ve sus propios huesos'},
    {y: 1928, t: 'Penicilina', d: 'Un moho en una placa olvidada'},
    {y: 1945, t: 'Microondas', d: 'Una chocolatina derretida'},
    {y: 1964, t: 'Big Bang', d: 'Un ruido que no era de las palomas'},
  ]}/>
);
