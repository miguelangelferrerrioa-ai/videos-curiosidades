// @ts-nocheck  (tipos JSX de R3F: el render funciona; se omite la comprobación)
// Vídeo 12 — ESTILO 3D (React Three Fiber en Remotion): un mundo low-poly continuo; la cámara viaja de estación en estación
// (una por frase), con luz ambiental + direccional con sombras, objetos geométricos animados y textos HTML encima.
import React, {useMemo, useLayoutEffect} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import D from './abejas.json';
import {Captions} from './lib/captions';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EIO = Easing.bezier(0.65, 0, 0.35, 1);
const FONT = '"Inter Display", Inter, sans-serif';
const C = {amarillo: '#FFC83D', negro: '#2A2238', ala: '#DDEFFF', rosa: '#FF5F8F', verde: '#35C48A', verde2: '#2F9E6E', azul: '#3F8CFF', marron: '#B07A52', crema: '#F4EEDF', rojo: '#E53950', suelo: '#7FCF8E'};
const ESP = 14; // separación entre estaciones (eje x)
const est = (i: number) => i * ESP;
const pop = (s: number, at: number, d = 0.45) => {const k = interpolate(s, [at, at + d], [0, 1], cl); return k <= 0 ? 0 : 1 + Math.sin(k * Math.PI) * 0.25 * (1 - k) - (1 - k) * 0.0 - (1 - Math.min(1, k * 1.2)) ;};
const sc = (s: number, at: number) => Math.max(0.0001, Math.min(1, interpolate(s, [at, at + 0.35], [0, 1.12], cl)) - Math.max(0, interpolate(s, [at + 0.35, at + 0.5], [0, 0.12], cl)));

const M: React.FC<{c: string; r?: number; m?: number; e?: number}> = ({c, r = 0.6, m = 0, e = 0}) => <meshStandardMaterial color={c} roughness={r} metalness={m} emissive={c} emissiveIntensity={e} flatShading />;

// abeja low-poly
const Abeja: React.FC<{s: number; pos: [number, number, number]; esc?: number; fase?: number}> = ({s, pos, esc = 1, fase = 0}) => {
  const ala = Math.sin(s * 60 + fase) * 0.6, fl = Math.sin(s * 2.4 + fase) * 0.25;
  return <group position={[pos[0], pos[1] + fl, pos[2]]} scale={esc} rotation={[0, Math.sin(s * 0.8 + fase) * 0.4, Math.sin(s * 1.7 + fase) * 0.08]}>
    <mesh castShadow scale={[1.4, 1, 1]}><icosahedronGeometry args={[0.6, 1]} /><M c={C.amarillo} /></mesh>
    {[-0.35, 0.05, 0.45].map((x, i) => <mesh key={i} castShadow position={[x, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.61 - Math.abs(x) * 0.25, 0.61 - Math.abs(x) * 0.25, 0.16, 12]} /><M c={C.negro} /></mesh>)}
    <mesh castShadow position={[-0.95, 0.1, 0]}><icosahedronGeometry args={[0.38, 1]} /><M c={C.negro} /></mesh>
    {[-0.18, 0.18].map((z, i) => <mesh key={i} position={[-1.15, 0.25, z]}><sphereGeometry args={[0.08, 8, 8]} /><M c="#ffffff" e={0.3} /></mesh>)}
    <mesh position={[0.95, 0, 0]} rotation={[0, 0, -Math.PI / 2]}><coneGeometry args={[0.12, 0.35, 8]} /><M c={C.negro} /></mesh>
    {[1, -1].map(k => <mesh key={k} position={[0, 0.55, 0.35 * k]} rotation={[k * (0.5 + ala), 0, 0.2]}><boxGeometry args={[0.7, 0.03, 0.9]} /><meshStandardMaterial color={C.ala} transparent opacity={0.7} /></mesh>)}
  </group>;
};

const Flor: React.FC<{pos: [number, number, number]; c: string; s: number; gris?: number; esc?: number}> = ({pos, c, s, gris = 0, esc = 1}) => {
  const col = new THREE.Color(c).lerp(new THREE.Color('#9A9AA6'), gris).getStyle();
  return <group position={pos} scale={esc} rotation={[0, 0, Math.sin(s * 1.3 + pos[0]) * 0.06]}>
    <mesh castShadow position={[0, 0.8, 0]}><cylinderGeometry args={[0.05, 0.07, 1.6, 6]} /><M c={new THREE.Color(C.verde2).lerp(new THREE.Color('#77777f'), gris).getStyle()} /></mesh>
    {[0, 1, 2, 3, 4].map(k => <mesh key={k} castShadow position={[Math.cos(k * 1.256) * 0.32, 1.65, Math.sin(k * 1.256) * 0.32]}><icosahedronGeometry args={[0.24, 0]} /><M c={col} /></mesh>)}
    <mesh position={[0, 1.68, 0]}><icosahedronGeometry args={[0.18, 0]} /><M c={new THREE.Color(C.amarillo).lerp(new THREE.Color('#9A9AA6'), gris).getStyle()} /></mesh>
  </group>;
};

// 3/4 de tarta en 3D (cilindro con thetaLength)
const Tarta: React.FC<{k: number; pos: [number, number, number]}> = ({k, pos}) => <group position={pos} rotation={[0.5, 0, 0]}>
  <mesh castShadow receiveShadow><cylinderGeometry args={[2.4, 2.4, 0.5, 48, 1, false, 0, Math.PI * 2]} /><M c={C.crema} /></mesh>
  <mesh castShadow position={[0, 0.3, 0]}><cylinderGeometry args={[2.45, 2.45, 0.55, 48, 1, false, 0, Math.max(0.01, Math.PI * 2 * 0.75 * k)]} /><M c={C.amarillo} /></mesh>
</group>;

const Panal: React.FC<{s: number; pos: [number, number, number]; n: number}> = ({s, pos, n}) => <group position={pos}>
  {Array.from({length: 35}, (_, i) => {const c = i % 7, r = Math.floor(i / 7), on = Math.min(1, Math.max(0, n * 35 - i));
    return <mesh key={i} castShadow position={[(c - 3) * 0.9 + (r % 2) * 0.45, (r - 2) * 0.78 + 3, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[on, 1, on]}>
      <cylinderGeometry args={[0.48, 0.48, 0.5 + Math.sin(s * 2 + i) * 0.05, 6]} /><M c={i % 5 === 0 ? '#E8A21E' : C.amarillo} r={0.3} m={0.1} /></mesh>;})}
</group>;

const Vaca: React.FC<{pos: [number, number, number]; s: number}> = ({pos, s}) => <group position={pos} rotation={[0, -0.5, 0]}>
  <mesh castShadow position={[0, 1.3, 0]}><boxGeometry args={[2.2, 1.1, 1.1]} /><M c="#FFFFFF" /></mesh>
  <mesh castShadow position={[-0.4, 1.5, 0.56]}><boxGeometry args={[0.7, 0.5, 0.02]} /><M c={C.negro} /></mesh>
  <mesh castShadow position={[1.35, 1.75 + Math.sin(s * 2) * 0.05, 0]}><boxGeometry args={[0.7, 0.7, 0.8]} /><M c="#FFFFFF" /></mesh>
  <mesh position={[1.72, 1.6, 0]}><boxGeometry args={[0.1, 0.35, 0.6]} /><M c="#FFB3C7" /></mesh>
  {[[-0.8, 0.4], [-0.8, -0.4], [0.8, 0.4], [0.8, -0.4]].map(([x, z], i) => <mesh key={i} castShadow position={[x, 0.4, z]}><boxGeometry args={[0.25, 0.8, 0.25]} /><M c="#FFFFFF" /></mesh>)}
</group>;

const Arbol: React.FC<{pos: [number, number, number]; s: number}> = ({pos, s}) => <group position={pos}>
  <mesh castShadow position={[0, 1.5, 0]}><cylinderGeometry args={[0.25, 0.35, 3, 7]} /><M c={C.marron} /></mesh>
  <mesh castShadow position={[0, 4, 0]} rotation={[0, s * 0.1, 0]}><icosahedronGeometry args={[2, 0]} /><M c={C.verde} /></mesh>
  {[0, 1, 2, 3, 4, 5].map(k => <mesh key={k} position={[Math.cos(k) * 1.7, 4 + Math.sin(k * 2) * 1.2, Math.sin(k) * 1.7]}><icosahedronGeometry args={[0.18, 0]} /><M c="#FFFFFF" e={0.2} /></mesh>)}
  <group position={[-2.2, 0, 0.8]} rotation={[0, 0, -0.25]}>{[0, 1].map(k => <mesh key={k} castShadow position={[k * 0.6, 1.8, 0]}><boxGeometry args={[0.08, 3.6, 0.08]} /><M c={C.marron} /></mesh>)}
    {[0, 1, 2, 3, 4].map(k => <mesh key={k} position={[0.3, 0.5 + k * 0.7, 0]}><boxGeometry args={[0.6, 0.06, 0.06]} /><M c={C.marron} /></mesh>)}</group>
  <group position={[-1.6, 2.6 + Math.sin(s * 3) * 0.05, 0.9]}><mesh castShadow><capsuleGeometry args={[0.25, 0.7, 4, 8]} /><M c={C.azul} /></mesh>
    <mesh position={[0, 0.75, 0]}><sphereGeometry args={[0.25, 12, 12]} /><M c="#F2B48C" /></mesh>
    <mesh position={[0.4, 0.4, 0]} rotation={[0, 0, -0.8 + Math.sin(s * 6) * 0.3]}><boxGeometry args={[0.06, 0.7, 0.06]} /><M c={C.marron} /></mesh></group>
</group>;

// estaciones del mundo
const Mundo: React.FC<{s: number}> = ({s}) => {
  const gris = interpolate(s, [kw(11, 'colores') - 0.3, kw(11, 'colores') + 0.8], [0, 1], cl);
  return <group>
    <mesh receiveShadow rotation={[-Math.PI / 2, 0, 0]} position={[est(6), 0, 0]}><planeGeometry args={[ESP * 16, 60]} /><M c={C.suelo} r={0.95} /></mesh>
    {Array.from({length: 40}, (_, i) => <mesh key={i} receiveShadow castShadow position={[-10 + ((i * 37) % (ESP * 14)), 0.15, -8 - ((i * 13) % 10)]}><icosahedronGeometry args={[0.6 + (i % 3) * 0.3, 0]} /><M c={i % 2 ? C.verde : C.verde2} /></mesh>)}
    {/* 0 y 12: la abeja protagonista */}
    <Abeja s={s} pos={[est(0), 2.6, 0]} esc={1.6} />
    <Abeja s={s} pos={[est(12), 2.6, 0]} esc={1.6} fase={1} />
    {/* 1: un "4" gigante de bloques que se derrumba al decir 'nunca' */}
    {(() => {const caida = interpolate(s, [kw(1, 'nunca'), kw(1, 'nunca') + 0.8], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
      const B: [number, number][] = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 3], [2, 4], [2, 1], [2, 0], [1, 2]];
      return <group position={[est(1) - 1, 0.5, 0]}>{B.map(([x, y], i) => <mesh key={i} castShadow position={[x, Math.max(0.5, y + 0.5 - caida * y * 1.2), 0]} rotation={[0, 0, caida * (i % 2 ? 0.6 : -0.5)]}>
        <boxGeometry args={[0.9, 0.9, 0.9]} /><M c={C.rosa} /></mesh>)}</group>;})()}
    {/* 2: signos de interrogación = esferas flotando */}
    {[0, 1, 2].map(k => <mesh key={k} castShadow position={[est(2) - 2 + k * 2, 2.5 + Math.sin(s * 2 + k) * 0.4, 0]} scale={sc(s, F[2].a + k * 0.2)}><octahedronGeometry args={[0.7, 0]} /><M c={[C.azul, C.amarillo, C.rosa][k]} /></mesh>)}
    {/* 3: trigo, arroz, maíz + viento */}
    {Array.from({length: 15}, (_, i) => {const tipo = i % 3, x = est(3) - 4 + (i % 5) * 2, z = -1 + Math.floor(i / 5) * 1.4, at = kw(3, ['trigo', 'arroz', 'maiz'][tipo]);
      return <group key={i} position={[x, 0, z]} scale={sc(s, at)} rotation={[0, 0, Math.sin(s * 2.5 + i) * 0.12 * interpolate(s, [kw(3, 'viento'), kw(3, 'viento') + 0.4], [0.2, 1], cl)]}>
        <mesh castShadow position={[0, 0.8, 0]}><cylinderGeometry args={[0.04, 0.05, 1.6, 5]} /><M c={C.verde2} /></mesh>
        <mesh castShadow position={[0, 1.8, 0]}>{tipo === 2 ? <capsuleGeometry args={[0.2, 0.6, 3, 8]} /> : <coneGeometry args={[0.18, 0.8, 6]} />}<M c={tipo === 1 ? C.crema : C.amarillo} /></mesh></group>;})}
    {/* 4: tarta 3/4 */}
    <Tarta k={interpolate(s, [kw(4, '3') - 0.2, kw(4, '4') + 0.6], [0, 1], {...cl, easing: EIO})} pos={[est(4), 2.6, 0]} />
    {/* 5: frutas */}
    {[['almendras', C.marron, 'alm'], ['manzanas', C.rojo, 'esf'], ['fresas', C.rosa, 'cono'], ['cerezas', C.rojo, 'esf2'], ['cafe', C.crema, 'taza']].map(([w, c, f], i) =>
      <group key={i} position={[est(5) - 4 + i * 2, 1.4 + Math.sin(s * 2 + i) * 0.15, 0]} scale={sc(s, kw(5, w))} rotation={[0, s * 0.8, 0]}>
        {f === 'alm' && <mesh castShadow scale={[0.6, 1, 0.45]}><icosahedronGeometry args={[0.7, 1]} /><M c={c} /></mesh>}
        {f === 'esf' && <mesh castShadow><icosahedronGeometry args={[0.7, 1]} /><M c={c} /></mesh>}
        {f === 'cono' && <mesh castShadow rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.6, 1.1, 8]} /><M c={c} /></mesh>}
        {f === 'esf2' && [-0.35, 0.35].map(x => <mesh key={x} castShadow position={[x, 0, 0]}><sphereGeometry args={[0.38, 12, 12]} /><M c={c} /></mesh>)}
        {f === 'taza' && <mesh castShadow><cylinderGeometry args={[0.55, 0.45, 0.8, 16]} /><M c={c} /></mesh>}
      </group>)}
    {/* 6: alfalfa → vaca → leche */}
    {Array.from({length: 6}, (_, i) => <mesh key={i} castShadow position={[est(6) - 4 + (i % 3) * 0.5, 0.6, -1 + Math.floor(i / 3)]} scale={sc(s, kw(6, 'alfalfa') + i * 0.05)}><coneGeometry args={[0.25, 1.2, 5]} /><M c={C.verde} /></mesh>)}
    <group scale={sc(s, kw(6, 'vacas'))}><Vaca pos={[est(6), 0, 0]} s={s} /></group>
    <mesh castShadow position={[est(6) + 3.5, 1, 0]} scale={sc(s, kw(6, 'leche'))}><cylinderGeometry args={[0.45, 0.45, 2, 12]} /><M c="#FFFFFF" /></mesh>
    {/* 7: algodón → camiseta */}
    {Array.from({length: 5}, (_, i) => <mesh key={i} castShadow position={[est(7) - 2.5 + Math.cos(i) * 0.6, 1.6 + Math.sin(i * 2) * 0.4, Math.sin(i) * 0.5]} scale={sc(s, kw(7, 'algodon') + i * 0.06)}><icosahedronGeometry args={[0.55, 1]} /><M c="#FFFFFF" r={1} /></mesh>)}
    <group position={[est(7) + 2, 1.8, 0]} scale={sc(s, kw(7, 'cosecha'))} rotation={[0, Math.sin(s) * 0.3, 0]}>
      <mesh castShadow><boxGeometry args={[1.6, 1.9, 0.3]} /><M c={C.azul} /></mesh>{[-1, 1].map(k => <mesh key={k} castShadow position={[k * 1.05, 0.6, 0]} rotation={[0, 0, k * -0.6]}><boxGeometry args={[0.7, 0.5, 0.3]} /><M c={C.azul} /></mesh>)}</group>
    {/* 8: polinizar a mano */}
    <Arbol pos={[est(8), 0, 0]} s={s} />
    {/* 9: etiqueta "gratis" */}
    <group position={[est(9), 2.4, 0]} scale={sc(s, kw(9, 'gratis') - 0.3)} rotation={[0, Math.sin(s * 1.5) * 0.3, 0.1]}>
      <mesh castShadow><boxGeometry args={[3.2, 1.4, 0.15]} /><M c={C.verde} /></mesh></group>
    <Abeja s={s} pos={[est(9) + Math.sin(s * 1.2) * 2, 4.4, 0.5]} esc={0.9} fase={2} />
    {/* 10: panal + muchas abejas */}
    <Panal s={s} pos={[est(10), 0, -1]} n={interpolate(s, [F[10].a, kw(10, 'especies') + 0.5], [0, 1], cl)} />
    {Array.from({length: 7}, (_, i) => <Abeja key={i} s={s} pos={[est(10) - 3.5 + i * 1.2, 1.2 + (i % 3) * 0.9, 1.5]} esc={0.4} fase={i} />)}
    {/* 11: prado de flores que pierde el color */}
    {Array.from({length: 14}, (_, i) => <Flor key={i} s={s} pos={[est(11) - 4.5 + (i % 7) * 1.5, 0, -0.8 + Math.floor(i / 7) * 1.6]} c={[C.rosa, C.amarillo, C.azul, '#B98CFF', '#FF8A3D'][i % 5]} gris={gris} esc={sc(s, F[11].a + i * 0.05)} />)}
  </group>;
};

// cámara: viaja entre estaciones con ease-in-out y orbita un poco en cada una
const Camara: React.FC<{s: number}> = ({s}) => {
  const i = Math.max(0, F.findIndex((f, k) => s < (F[k + 1]?.a ?? 1e9) - 0.2));
  const a = i === 0 ? 0 : F[i].a - 0.2, k = interpolate(s, [a, a + 0.9], [0, 1], {...cl, easing: EIO});
  const x = est(Math.max(0, i - 1)) + (est(i) - est(Math.max(0, i - 1))) * (i === 0 ? 1 : k);
  const orb = Math.sin(s * 0.35) * 2.2, dist = 11 - Math.sin(s * 0.5) * 0.8;
  const cam = useMemo(() => new THREE.PerspectiveCamera(42, 1080 / 1920, 0.1, 200), []);
  cam.position.set(x + orb, 4.2 + Math.sin(s * 0.7) * 0.4, dist);
  cam.lookAt(x, 2.1, 0); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

const Escena3D: React.FC = () => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), s = f / fps;
  return <>
    <color attach="background" args={['#BFE3FF']} />
    <fog attach="fog" args={['#BFE3FF', 18, 45]} />
    <ambientLight intensity={0.6} />
    <hemisphereLight args={['#FFFFFF', '#7FCF8E', 0.5]} />
    <directionalLight castShadow position={[est(6) + 8, 18, 10]} intensity={1.6} shadow-mapSize={[2048, 2048]}
      shadow-camera-left={-ESP * 8} shadow-camera-right={ESP * 8} shadow-camera-top={20} shadow-camera-bottom={-20} />
    <Camara s={s} />
    <Mundo s={s} />
  </>;
};

const Tag: React.FC<{text: string; at: number; y: number; color?: string; size?: number}> = ({text, at, y, color = '#1F1B2E', size = 80}) => {
  const s = useCurrentFrame() / 30, i = F.findIndex(f => f.a > at) , fin = i < 0 ? 1e9 : F[i].a - 0.2;
  const k = interpolate(s, [at, at + 0.25, fin - 0.2, fin], [0, 1, 1, 0], cl);
  return k <= 0 ? null : <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color,
    transform: `scale(${0.85 + 0.15 * k})`, opacity: k, textShadow: '0 4px 20px rgba(255,255,255,.8)'}}>{text}</div>;
};

export const AbejasTres: React.FC = () => <AbsoluteFill>
  <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true}}><Escena3D /></ThreeCanvas>
  <Tag text="¿4 AÑOS?" at={kw(0, '4')} y={1500} color={C.rosa} size={140} />
  <Tag text="FALSO" at={kw(1, 'verdad')} y={1500} color={C.rojo} size={150} />
  <Tag text="3 de 4" at={kw(4, '3')} y={1500} color="#1F1B2E" size={150} />
  <Tag text="GRATIS" at={kw(9, 'gratis')} y={1500} color={C.verde2} size={140} />
  <Tag text="20.000" at={kw(10, '20.000')} y={1500} color="#E8A21E" size={160} />
  <Tag text="Dímelo abajo 👇" at={kw(12, 'dimelo')} y={1500} color="#1F1B2E" size={90} />
  <Captions frases={F as any} claro size={88} />
</AbsoluteFill>;
