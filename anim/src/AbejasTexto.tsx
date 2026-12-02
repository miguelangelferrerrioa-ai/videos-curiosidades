// Vídeo 12 — ESTILO TIPOGRAFÍA CINÉTICA (prueba sin voz ni música): solo texto animado al ritmo de las palabras.
// Cada frase tiene su color de fondo; las palabras entran con animaciones distintas; la palabra clave, gigante y en color.
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame} from 'remotion';
import D from './abejas.json';
import {useMs, EASE, W, H} from './lib/motion';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const FONT = '"Inter Display", Inter, sans-serif';
const FONDOS = ['#14163A', '#FFD23F', '#3F5BD9', '#FF5F8F', '#1F1B2E', '#35C48A', '#FF8A3D', '#5B3A9E', '#F4F1FF', '#14163A', '#FFD23F', '#3F5BD9', '#FF5F8F'];
const claro = (c: string) => ['#FFD23F', '#F4F1FF', '#35C48A', '#FF8A3D'].includes(c);
const ACENTO: Record<string, string> = {amarillo: '#FFD23F', rosa: '#FF5F8F', verde: '#35C48A', naranja: '#FF8A3D'};

// líneas de 1–3 palabras; la clave va sola en su línea
const lineas = (ws: {w: string}[], claves: string[]) => {
  const out: number[][] = []; let cur: number[] = [];
  ws.forEach((w, i) => {const k = claves.some(c => nz(w.w).includes(c));
    if (k) {if (cur.length) out.push(cur); out.push([i]); cur = []; return;}
    cur.push(i); const len = cur.reduce((n, j) => n + ws[j].w.length, 0); if (cur.length >= 3 || len > 13 || /[.,:?…!]$/.test(w.w)) {out.push(cur); cur = [];}});
  if (cur.length) out.push(cur);
  return out;
};

const Frase: React.FC<{i: number}> = ({i}) => {
  const f = useCurrentFrame(), ms = useMs(), fr = F[i], fondo = FONDOS[i % FONDOS.length], tinta = claro(fondo) ? '#1F1B2E' : '#FFFFFF';
  const claves = (fr.clave || '').split('|').map(nz).filter(Boolean), acento = ACENTO[fr.color] ?? '#FFD23F';
  const emph = acento === fondo ? (claro(fondo) ? '#1F1B2E' : '#FFFFFF') : acento;
  const L = lineas(fr.words, claves);
  // se ven las últimas 4 líneas; las viejas suben y se van
  const dichas = L.filter((l, n) => (i === 0 && n === 0) || ms >= fr.words[l[0]].a * 1000 - 60);
  const vis = dichas.slice(-4), base = 1920 / 2 - vis.length * 95;
  const modo = i % 4; // 0 sube, 1 pop, 2 desde el lado, 3 giro
  return <AbsoluteFill style={{background: fondo}}>
    {/* formas de fondo que flotan */}
    <svg width={W} height={H} style={{position: 'absolute'}}>{[0, 1, 2].map(k => <circle key={k} cx={200 + k * 340 + Math.sin(ms / 1800 + k + i) * 60} cy={300 + ((k * 640 + i * 200) % 1400) + Math.cos(ms / 2100 + k) * 50}
      r={120 + k * 60} fill={tinta} opacity={0.06} />)}</svg>
    {vis.map((l, li) => {
      const t0 = fr.words[l[0]].a * 1000, isKey = l.length === 1 && claves.some(c => nz(fr.words[l[0]].w).includes(c));
      const chars = l.reduce((n, j) => n + fr.words[j].w.length + 1, 0), size = Math.min(isKey ? 230 : 120, (isKey ? 1500 : 1650) / chars), y = base + li * 190 + (isKey ? 40 : 0);
      return <div key={l[0]} style={{position: 'absolute', top: y, left: 50, right: 50, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, lineHeight: 1, whiteSpace: 'nowrap', letterSpacing: isKey ? -4 : -2}}>
        {l.map((wi, k) => {
          const w = fr.words[wi], a = (i === 0 && li === 0 ? -1000 : w.a * 1000) + (modo === 1 ? 0 : k * 30);
          const p = spring({frame: f - (a / 1000) * 30, fps: 30, config: isKey ? {damping: 9, stiffness: 160} : {damping: 14, stiffness: 200}});
          const tr = modo === 0 ? `translateY(${(1 - p) * 120}px)` : modo === 1 ? `scale(${p})` : modo === 2 ? `translateX(${(1 - p) * (k % 2 ? 600 : -600)}px)` : `rotate(${(1 - p) * -25}deg) scale(${0.6 + 0.4 * p})`;
          const pulso = isKey ? 1 + 0.04 * Math.sin(ms / 180) : 1;
          return <span key={wi} style={{display: 'inline-block', margin: '0 .14em', color: isKey ? emph : tinta, opacity: Math.min(1, p * 1.6),
            transform: `${tr} scale(${pulso})`, textShadow: isKey ? `0 10px 40px ${emph}55` : 'none'}}>{isKey ? w.w.replace(/[.,:?…]$/, '').toUpperCase() : w.w}</span>;})}
      </div>;})}
  </AbsoluteFill>;
};

export const AbejasTexto: React.FC = () => {
  const ms = useMs(), s = ms / 1000;
  let i = F.findIndex((fr, k) => s < (F[k + 1]?.a ?? 1e9) - 0.1); if (i < 0) i = F.length - 1;
  // transición: el fondo nuevo entra como una cortina diagonal en 300 ms
  const a = (F[i].a - 0.1) * 1000, k = i === 0 ? 1 : interpolate(ms, [a, a + 300], [0, 1], {...cl, easing: EASE.out});
  return <AbsoluteFill style={{background: FONDOS[0]}}>
    {i > 0 && <Frase i={i - 1} />}
    <AbsoluteFill style={{clipPath: `polygon(0 ${100 - k * 130}%, 100% ${130 - k * 130}%, 100% 100%, 0 100%)`}}><Frase i={i} /></AbsoluteFill>
  </AbsoluteFill>;
};
