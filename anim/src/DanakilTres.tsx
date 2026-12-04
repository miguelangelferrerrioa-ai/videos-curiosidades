// @ts-nocheck  (tipos JSX de R3F)
// Vídeo 19 — prueba 3D (React Three Fiber): primeros 10 s del Danakil.
// 0–4,6 s: salar abrasador, figura sola y gota de agua que se evapora · 4,6–9,7 s: la cámara baja bajo el «nivel del mar»
// (lámina azul translúcida) hasta el fondo de la depresión · 9,7 s: termómetro 3D que sube a 45 °.
import React, {useMemo, useLayoutEffect} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import D from './danakil.json';
import {Captions} from './lib/captions';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EIO = Easing.bezier(0.65, 0, 0.35, 1);
const FONT = 'Montserrat, sans-serif';
const C = {sal: '#E6D6BC', ocre: '#C9783E', ocre2: '#9C4F2A', roca: '#6B3424', azufre: '#F2D43A', verde: '#3FD6A0', mar: '#4FC3F7', cielo: '#F6A55A', piel: '#8A5A3C', tela: '#E9E2D0'};

const M: React.FC<{c: string; r?: number; e?: number; o?: number}> = ({c, r = 0.85, e = 0, o = 1}) =>
  <meshStandardMaterial color={c} roughness={r} emissive={c} emissiveIntensity={e} flatShading transparent={o < 1} opacity={o} />;

// terreno: cuenca hundida (profundidad −6 en el centro) con laderas de roca
const Terreno: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.PlaneGeometry(120, 120, 90, 90); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, col = [];
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x * 0.8, z);
      const ruido = Math.sin(x * 0.7) * Math.cos(z * 0.6) * 0.35 + Math.sin(x * 2.3 + z * 1.7) * 0.12;
      const borde = THREE.MathUtils.smoothstep(r, 16, 34);
      const y = -6 + borde * 14 + ruido * (0.4 + borde * 3);
      p.setY(i, y);
      const c = new THREE.Color(borde < 0.08 ? C.sal : borde < 0.4 ? C.ocre : borde < 0.75 ? C.ocre2 : C.roca);
      if (borde < 0.08 && Math.sin(x * 3) * Math.sin(z * 3) > 0.6) c.set('#D4BF9C'); // polígonos de sal
      col.push(c.r, c.g, c.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    return g;
  }, []);
  return <mesh geometry={geo} receiveShadow castShadow><meshStandardMaterial vertexColors flatShading roughness={0.95} /></mesh>;
};

// conos de azufre y charcas ácidas (Dallol) al fondo de la cuenca
const Dallol: React.FC<{s: number}> = ({s}) => <group position={[6, -6, -10]}>
  {[[0, 0, 1.4], [2.4, 1.2, 1], [-2, 1.8, 0.8], [1, -2.2, 0.9]].map(([x, z, k], i) => <group key={i} position={[x, 0, z]} scale={k}>
    <mesh castShadow position={[0, 0.7, 0]}><coneGeometry args={[1, 1.5, 7]} /><M c={C.azufre} /></mesh>
    <mesh position={[0, 1.5 + ((s * 0.8 + i * 0.3) % 1) * 1.2, 0]} scale={0.25 + ((s * 0.8 + i * 0.3) % 1) * 0.4}><icosahedronGeometry args={[0.5, 0]} /><M c="#FFFFFF" o={0.5 * (1 - ((s * 0.8 + i * 0.3) % 1))} /></mesh>
  </group>)}
  {[[-3.5, -1, 1.6], [3.6, -2.5, 1.1]].map(([x, z, r], i) => <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.05, z]}><circleGeometry args={[r, 9]} /><M c={C.verde} e={0.5} r={0.2} /></mesh>)}
</group>;

// caminante low-poly
const Persona: React.FC<{s: number; pos: [number, number, number]}> = ({s, pos}) => {
  const paso = Math.sin(s * 4);
  return <group position={pos} rotation={[0, 0.5, 0]}>
    <mesh castShadow position={[0, 1.3, 0]}><capsuleGeometry args={[0.28, 0.8, 4, 8]} /><M c={C.tela} /></mesh>
    <mesh castShadow position={[0, 2.15, 0]}><icosahedronGeometry args={[0.24, 1]} /><M c={C.piel} /></mesh>
    <mesh castShadow position={[0, 2.35, 0]}><coneGeometry args={[0.42, 0.2, 10]} /><M c={C.tela} /></mesh>
    {[1, -1].map(k => <mesh key={k} castShadow position={[0, 0.45, 0.14 * k]} rotation={[0, 0, paso * 0.4 * k]}><boxGeometry args={[0.14, 0.9, 0.14]} /><M c={C.ocre2} /></mesh>)}
    {[1, -1].map(k => <mesh key={k} castShadow position={[0, 1.45, 0.36 * k]} rotation={[0, 0, -paso * 0.35 * k]}><boxGeometry args={[0.12, 0.75, 0.12]} /><M c={C.tela} /></mesh>)}
  </group>;
};

// gota de agua que se evapora al decir «agua»
const Gota: React.FC<{s: number}> = ({s}) => {
  const a = kw(0, 'agua'), k = interpolate(s, [a, a + 0.35], [0, 1], cl), ev = interpolate(s, [kw(0, 'durarias'), kw(0, 'dia') + 0.3], [1, 0], {...cl, easing: Easing.in(Easing.quad)});
  if (k * ev <= 0.01) return null;
  return <group position={[1.3, -3.6 + Math.sin(s * 2) * 0.1, 1]} scale={k * ev * 0.9} rotation={[0, s * 1.2, 0]}>
    <mesh castShadow><sphereGeometry args={[0.6, 16, 12]} /><meshStandardMaterial color={C.mar} roughness={0.05} metalness={0.1} transparent opacity={0.85} emissive={C.mar} emissiveIntensity={0.3} /></mesh>
    <mesh castShadow position={[0, 0.65, 0]}><coneGeometry args={[0.42, 0.8, 16]} /><meshStandardMaterial color={C.mar} roughness={0.05} transparent opacity={0.85} emissive={C.mar} emissiveIntensity={0.3} /></mesh>
  </group>;
};

// lámina del nivel del mar (y = 0) con borde brillante
const NivelMar: React.FC<{s: number}> = ({s}) => {
  const k = interpolate(s, [F[1].a - 0.2, F[1].a + 0.6, F[2].a - 0.5, F[2].a + 0.2], [0, 1, 1, 0], cl);
  if (k <= 0) return null;
  return <group position={[0, 0.2, 0]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial color="#2E9BE0" transparent opacity={0.4 * k} side={THREE.DoubleSide} emissive={C.mar} emissiveIntensity={0.4} depthWrite={false} /></mesh>
    <lineSegments rotation={[-Math.PI / 2, 0, 0]}><edgesGeometry args={[new THREE.PlaneGeometry(60, 60, 12, 12)]} /><lineBasicMaterial color={C.mar} transparent opacity={0.5 * k} /></lineSegments>
  </group>;
};

// termómetro 3D que sube a 45 °
const Termometro: React.FC<{s: number}> = ({s}) => {
  const ap = interpolate(s, [F[2].a - 0.3, F[2].a + 0.3], [0, 1], cl), sube = interpolate(s, [F[2].a, kw(2, '45') + 0.4], [0.1, 1], {...cl, easing: EIO});
  if (ap <= 0) return null;
  return <group position={[-2.2, -5.9, 2]} scale={ap} rotation={[0, Math.sin(s) * 0.3, 0]}>
    <mesh castShadow position={[0, 2, 0]}><cylinderGeometry args={[0.35, 0.35, 4, 16]} /><meshStandardMaterial color="#FFFFFF" transparent opacity={0.35} roughness={0.1} /></mesh>
    <mesh castShadow position={[0, 0, 0]}><sphereGeometry args={[0.6, 16, 12]} /><M c="#FF3B2F" e={0.6} r={0.3} /></mesh>
    <mesh position={[0, 0.2 + 1.8 * sube, 0]} scale={[1, sube, 1]}><cylinderGeometry args={[0.2, 0.2, 3.6, 12]} /><M c="#FF3B2F" e={0.6} r={0.3} /></mesh>
  </group>;
};

// cámara: plano alto sobre la figura → baja atravesando el nivel del mar → fondo de la cuenca
const Camara: React.FC<{s: number}> = ({s}) => {
  const cam = useMemo(() => new THREE.PerspectiveCamera(45, 1080 / 1920, 0.1, 300), []);
  const sube = interpolate(s, [F[1].a - 0.3, kw(1, '100') + 0.3], [0, 1], {...cl, easing: EIO});
  const vuelve = interpolate(s, [F[2].a - 0.5, F[2].a + 0.7], [0, 1], {...cl, easing: EIO});
  const k = sube * (1 - vuelve), orb = 0.4 + s * 0.06;
  const r = 6.5 + s * 0.15 + k * 24, y = -4.6 + k * 12;
  cam.position.set(Math.sin(orb) * r, y, Math.cos(orb) * r);
  cam.lookAt(new THREE.Vector3(-vuelve * 1.2, -4.4 - k * 1.2 + vuelve * 0.3, 0)); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

// partículas de calina
const Calina: React.FC<{s: number}> = ({s}) => <group>{Array.from({length: 40}, (_, i) => {
  const t = (s * 0.15 + i * 0.137) % 1;
  return <mesh key={i} position={[((i * 7.3) % 20) - 10, -5.5 + t * 8, ((i * 3.7) % 16) - 8]}><icosahedronGeometry args={[0.05 + (i % 3) * 0.03, 0]} /><M c="#FFE2B0" e={1} o={0.6 * Math.sin(t * Math.PI)} /></mesh>;})}</group>;

const Escena: React.FC<{s: number}> = ({s}) => <>
  <color attach="background" args={[C.cielo]} />
  <fog attach="fog" args={[C.cielo, 35, 120]} />
  <ambientLight intensity={0.3} />
  <hemisphereLight args={['#FFD9A8', '#6B3424', 0.6]} />
  <directionalLight castShadow position={[12, 25, 8]} intensity={1.5} color="#FFE6C0" shadow-mapSize={[2048, 2048]}
    shadow-camera-left={-30} shadow-camera-right={30} shadow-camera-top={30} shadow-camera-bottom={-30} />
  <mesh position={[-20, 30, -60]}><sphereGeometry args={[5, 24, 16]} /><meshBasicMaterial color="#FFF4D6" /></mesh>
  <Camara s={s} />
  <Terreno />
  <Dallol s={s} />
  <Persona s={s} pos={[0, -6, 0]} />
  <Gota s={s} />
  <NivelMar s={s} />
  <Termometro s={s} />
  <Calina s={s} />
</>;

const Tag: React.FC<{text: string; at: number; hasta: number; y: number; color: string; size?: number}> = ({text, at, hasta, y, color, size = 110}) => {
  const s = useCurrentFrame() / 30, k = interpolate(s, [at, at + 0.25, hasta - 0.2, hasta], [0, 1, 1, 0], cl);
  return k <= 0 ? null : <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color,
    transform: `scale(${0.8 + 0.2 * k})`, opacity: k, textShadow: '0 6px 24px rgba(0,0,0,.55)'}}>{text}</div>;
};

export const DanakilTres: React.FC = () => {
  const s = useCurrentFrame() / 30;
  return <AbsoluteFill style={{background: C.cielo}}>
    <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true}}><Escena s={s} /></ThreeCanvas>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(40,10,0,.55) 100%)'}} />
    <Tag text="NIVEL DEL MAR · 0 m" at={kw(1, 'nivel') - 0.3} hasta={F[2].a} y={1380} color={C.mar} size={70} />
    <Tag text="−100 m" at={kw(1, '100')} hasta={F[2].a} y={1470} color="#FFFFFF" size={150} />
    <Tag text="45 °C" at={kw(2, '45')} hasta={F[3].a} y={1450} color="#FF5A3C" size={170} />
    <Captions frases={F as any} size={88} />
  </AbsoluteFill>;
};
