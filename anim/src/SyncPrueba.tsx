// @ts-nocheck
// Prueba de lib/sync.tsx con los datos de Centralia (skill elevenlabs-remotion-sync).
import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/800.css';
import D from './centralia.json';
import {planosVoz, PlanoSync, Subs2L} from './lib/sync';
const PL = planosVoz(D, {gancho: [0, 1], pueblo: [2, 2], corte: [3, 3], arder: [4, 4], humo: [5, 5], socavon: [6, 8], derribo: [9, 9], hoy: [10, 10], final: [11, 11]});
const FIJA = {humo: 1, final: 1};
export const SyncPrueba: React.FC = () => {
  const t = useCurrentFrame() / 30;
  return <AbsoluteFill style={{background: '#000'}}>
    {PL.map(q => <Sequence key={q.p} from={Math.round(q.a * 30)} durationInFrames={Math.max(1, Math.round((q.b - q.a) * 30))}><PlanoSync q={q} carpeta="centralia" fija={!!FIJA[q.p]} /></Sequence>)}
    <Subs2L D={D} t={t} />
  </AbsoluteFill>;
};
