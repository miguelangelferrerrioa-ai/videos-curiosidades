// @ts-nocheck  (tipos JSX de R3F)
// PRUEBA F — Matemáticas / escalas con GRÁFICO 3D INTERACTIVO: «Mil millones de segundos son 31 años».
// Técnica única: barras 3D a escala REAL (lineal) en React Three Fiber; nunca hay corte: la cámara 3D se recoloca cada 1,8 s
// (órbita, contrapicado, cenital, travelling) con cubic-bezier y se aleja ×1.000 en cada salto. Acento cian eléctrico.
// Subtítulos en modo «máquina de escribir».
import React, {useMemo, useLayoutEffect} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import D from './millones.json';
import {Subs, tw, FONT, SNAP, IO, cl} from './motor';

const CIAN = '#00E5FF', BLANCO = '#E8F1FF';
// alturas en unidades de 1.000 segundos (escala lineal real)
const H = [1, 1e3, 1e6, 1e9];
const VIDA = 2.52e6;        // 80 años
const HISTORIA = 1.64e8;    // 5.200 años
const ANCHO = (h: number) => Math.max(0.6, h * 0.12);
const X = (() => {let x = 0; return H.map(h => {const c = x + ANCHO(h) / 2; x += ANCHO(h) * 1.6; return c;});})();

// guion de cámara: [ms, barra objetivo (altura), x objetivo, ángulo horizontal, elevación]
const CAM: [number, number, number, number, number][] = [
  [0, 1, X[0], 0.5, 0.25], [1800, 1, X[0], -0.4, 0.45], [3600, 1.2, X[0], 0.9, 0.15], [5400, 1.6, X[0] + 1, -0.8, 0.6],
  [7200, 1e3, X[1], 0.6, 0.2], [9000, 1e3, X[1], -0.5, 0.05], [10800, 1e6, X[2], 0.7, 0.25], [12600, 1e6, X[2], -0.6, 0.5],
  [14400, 2.6e6, X[2] + 1.5e5, 0.35, 0.12], [16200, 2.6e6, X[2] + 1.5e5, -0.6, 0.3], [18000, 1e9, X[3], 0.8, 0.2], [19800, 1e9, X[3], -0.3, 0.02],
  [21600, 1e9, X[3], 0.4, 1.2], [23400, 1e9, X[3] + 1e8, -0.7, 0.25], [25200, 1e9, X[3] + 1e8, 0.6, 0.4], [27000, 1e9, X[3], -0.2, 0.15],
  [28800, 1e9, X[3], 0.9, 0.6], [30600, 1e6, X[2], 1.1, 0.05], [32400, 1e9, X[3], -1.1, 0.05], [34200, 1e9, X[3], 0, 1.45],
  [36000, 1e9, X[3], 0.5, 0.3], [37800, 1, X[0], 0.5, 0.25], [39600, 1, X[0], 0.5, 0.25],
];
const lerpLog = (a: number, b: number, k: number) => Math.exp(Math.log(a) + (Math.log(b) - Math.log(a)) * k);

const Camara: React.FC<{ms: number}> = ({ms}) => {
  let i = 0; while (i < CAM.length - 2 && ms >= CAM[i + 1][0]) i++;
  const [t0, h0, x0, a0, e0] = CAM[i], [, h1, x1, a1, e1] = CAM[i + 1];
  // cada tramo de 1,8 s: 0,9 s de movimiento rápido (SNAP) y deriva lenta el resto
  const k = interpolate(ms - t0, [0, 900], [0, 1], {...cl, easing: SNAP}) * 0 + 0;
  const kk = interpolate(ms, [CAM[i + 1][0] - 900, CAM[i + 1][0]], [0, 1], {...cl, easing: IO});
  const h = lerpLog(h0, h1, kk), x = h0 === h1 ? x0 + (x1 - x0) * kk : lerpLog(Math.max(1, x0), Math.max(1, x1), kk);
  const ang = a0 + (a1 - a0) * kk + Math.sin(ms / 2500) * 0.08, el = e0 + (e1 - e0) * kk;
  const d = h * 2.1, cam = useMemo(() => new THREE.PerspectiveCamera(45, 1080 / 1920, 0.01, 10), []);
  const look = new THREE.Vector3(x, h * 0.5, 0);
  cam.position.set(look.x + Math.sin(ang) * Math.cos(el) * d, look.y + Math.sin(el) * d, Math.cos(ang) * Math.cos(el) * d);
  cam.near = d / 200; cam.far = d * 200; cam.lookAt(look); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

const Barra: React.FC<{x: number; h: number; k: number; c: string; e?: number}> = ({x, h, k, c, e = 0.25}) => {
  if (k <= 0.001) return null;
  const hh = h * k, w = ANCHO(h);
  return <group position={[x, hh / 2, 0]}>
    <mesh castShadow><boxGeometry args={[w, hh, w]} /><meshStandardMaterial color={c} emissive={c} emissiveIntensity={e} roughness={0.35} metalness={0.2} /></mesh>
    <mesh position={[0, hh / 2 + w * 0.01, 0]}><boxGeometry args={[w * 1.001, w * 0.02, w * 1.001]} /><meshBasicMaterial color="#FFFFFF" /></mesh>
  </group>;
};

const Escena: React.FC<{ms: number}> = ({ms}) => {
  const crece = (at: number) => tw(ms, at, 1200, IO);
  const escala = useMemo(() => [1, 1e3, 1e6, 1e9], []);
  return <>
    <color attach="background" args={['#050A1A']} />
    <ambientLight intensity={0.35} />
    <directionalLight position={[1, 2, 1.5]} intensity={1.4} />
    <hemisphereLight args={['#9FDFFF', '#050A1A', 0.4]} />
    {/* suelos en rejilla a varias escalas (se ven según el zoom) */}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.001, 0]}><planeGeometry args={[4e10, 4e10]} /><meshStandardMaterial color="#1A3A6E" roughness={0.9} /></mesh>
    <Barra x={X[0]} h={H[0]} k={ms < 37800 ? crece(-600) : 1} c={CIAN} />
    <Barra x={X[1]} h={H[1]} k={crece(7300)} c={CIAN} />
    <Barra x={X[2]} h={H[2]} k={crece(10900)} c={CIAN} />
    <Barra x={X[2] + ANCHO(H[2]) * 1.2} h={VIDA} k={crece(14500)} c="#5A6B8F" e={0.05} />
    <Barra x={X[3]} h={H[3]} k={crece(18100)} c={CIAN} e={0.35} />
    <Barra x={X[3] + ANCHO(H[3]) * 1.1} h={HISTORIA} k={crece(23500)} c="#5A6B8F" e={0.05} />
    <Camara ms={ms} />
  </>;
};

const Etiqueta: React.FC<{ms: number; at: number; fin: number; v: string; sub: string; y?: number; c?: string}> = ({ms, at, fin, v, sub, y = 240, c = CIAN}) => {
  const k = interpolate(ms, [at, at + 250, fin - 200, fin], [0, 1, 1, 0], cl);
  if (k <= 0) return null;
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, opacity: k, transform: `translateY(${(1 - k) * -30}px)`}}>
    <div style={{fontSize: 150, fontWeight: 900, color: c, textShadow: `0 0 40px ${c}88`, letterSpacing: -3}}>{v}</div>
    <div style={{fontSize: 48, fontWeight: 800, color: BLANCO, letterSpacing: 6}}>{sub}</div>
  </div>;
};

export const PruebaMillones: React.FC = () => {
  const ms = (useCurrentFrame() / 30) * 1000;
  return <AbsoluteFill style={{background: '#050A1A'}}>
    <ThreeCanvas width={1080} height={1920} gl={{antialias: true, logarithmicDepthBuffer: true}}><Escena ms={ms} /></ThreeCanvas>
    <Etiqueta ms={ms} at={3600} fin={7100} v="1.000 s" sub="= 17 MINUTOS" />
    <Etiqueta ms={ms} at={7400} fin={10700} v="1.000.000 s" sub="= 11 DÍAS" />
    <Etiqueta ms={ms} at={11000} fin={14300} v="1.000 M s" sub="= 31 AÑOS" />
    <Etiqueta ms={ms} at={14500} fin={17900} v="80 años" sub="TU VIDA ENTERA" c="#9FB0D8" />
    <Etiqueta ms={ms} at={19900} fin={23300} v="31.700" sub="AÑOS · UN BILLÓN DE SEGUNDOS" />
    <Etiqueta ms={ms} at={23500} fin={26900} v="5.200 años" sub="HISTORIA ESCRITA" c="#9FB0D8" />
    <Etiqueta ms={ms} at={27100} fin={30500} v="−31.700" sub="EDAD DE HIELO · MAMUTS" />
    <Etiqueta ms={ms} at={30700} fin={34100} v="×1.000.000" sub="DE UN MILLÓN A UN BILLÓN" />
    <Subs ms={ms} subs={D.subs as any} acento={CIAN} modo="maquina" top={1380} size={88} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,10,.6) 100%)'}} />
  </AbsoluteFill>;
};
