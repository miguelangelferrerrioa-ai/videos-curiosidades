// @ts-nocheck
// Vídeo 35 exportado a 2K exacto (2560x1440): el montaje de 1920x1080 escalado x4/3 (el texto es vectorial y las escenas
// de Blender ya vienen a 2560x1440, así que no pierde nitidez). --scale de Remotion no da números enteros a 4/3.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Inventos35} from './Inventos35';
export const Inventos35_2K: React.FC<{voz?: boolean}> = (p) => <AbsoluteFill style={{background: '#000'}}>
  <div style={{position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transform: 'scale(1.3333333)', transformOrigin: '0 0'}}><Inventos35 {...p} /></div>
</AbsoluteFill>;
