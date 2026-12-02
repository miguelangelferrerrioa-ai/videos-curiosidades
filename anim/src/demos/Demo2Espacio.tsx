// @ts-nocheck  (tipos JSX de R3F)
// DEMO estilo 2 — Espacio (3D Three.js). Tema: en Venus un día dura más que un año. Sin voz ni música.
import React, {useMemo, useLayoutEffect} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Subs, palabras, tw, cl, rnd} from './kit';

const EIO = Easing.bezier(0.65, 0, 0.35, 1);
const R = 14; // radio de la órbita
const WS = palabras([[0, 'En Venus, un *día* dura más que un *año*.'], [6200, 'Tarda *225* días en dar la vuelta al Sol…'], [10600, '…pero *243* en girar sobre sí mismo.'],
  [15400, 'Y gira *al* *revés:*'], [17300, 'allí el Sol sale por el *oeste*.'], [20800, 'Un día más largo que un *año*.']]);

// textura de nubes de Venus (bandas + ruido) dibujada en un canvas
const useNubes = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const g = c.getContext('2d');
  const grad = g.createLinearGradient(0, 0, 0, 512); grad.addColorStop(0, '#E8C27A'); grad.addColorStop(0.5, '#F2D9A0'); grad.addColorStop(1, '#C9964F');
  g.fillStyle = grad; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 260; i++) {const y = rnd(i) * 512, h = 4 + rnd(i + 3) * 22; g.fillStyle = `rgba(${rnd(i + 1) > 0.5 ? '255,240,200' : '160,110,50'},${0.08 + rnd(i + 2) * 0.18})`;
    for (const dx of [-1024, 0, 1024]) {g.beginPath(); g.ellipse(rnd(i + 5) * 1024 + dx, y, 80 + rnd(i + 7) * 260, h, 0, 0, Math.PI * 2); g.fill();}}
  const t = new THREE.CanvasTexture(c); t.wrapS = THREE.RepeatWrapping; return t;
}, []);

const Estrellas = () => {
  const geo = useMemo(() => {const p = new Float32Array(1500 * 3); for (let i = 0; i < 1500; i++) {const th = rnd(i) * Math.PI * 2, ph = Math.acos(2 * rnd(i + 99) - 1), r = 120;
    p.set([r * Math.sin(ph) * Math.cos(th), r * Math.cos(ph), r * Math.sin(ph) * Math.sin(th)], i * 3);} const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); return g;}, []);
  return <points geometry={geo}><pointsMaterial color="#DDE6FF" size={0.35} sizeAttenuation transparent opacity={0.8} /></points>;
};

// posición de Venus en su órbita (año acelerado en la escena 2)
const angVenus = (s: number) => -0.6 + interpolate(s, [6, 14], [0, Math.PI * 1.6], {...cl, easing: EIO});
const posVenus = (s: number) => {const a = angVenus(s); return [Math.cos(a) * R, 0, Math.sin(a) * R];};

const Camara: React.FC<{s: number}> = ({s}) => {
  const cam = useMemo(() => new THREE.PerspectiveCamera(40, 1080 / 1920, 0.1, 400), []);
  const [vx, , vz] = posVenus(s);
  // 0: muy cerca de Venus · 1: se aleja para ver el Sol y la órbita · 2: vuelve a Venus · bucle
  const lejos = interpolate(s, [5.6, 8, 13.4, 15.2], [0, 1, 1, 0], {...cl, easing: EIO});
  const orb = Math.atan2(-vz, -vx) + 0.75 + Math.sin(s * 0.25) * 0.5, dCerca = 9.5 - Math.sin(s * 0.4) * 0.8;
  const cerca = new THREE.Vector3(vx + Math.cos(orb) * dCerca, 1.5 + Math.sin(s * 0.3) * 0.8, vz + Math.sin(orb) * dCerca);
  const alto = new THREE.Vector3(Math.cos(s * 0.08) * 8, 34, Math.sin(s * 0.08) * 8 + 30);
  cam.position.copy(cerca.lerp(alto, lejos));
  const mira = new THREE.Vector3(vx, 0, vz).lerp(new THREE.Vector3(0, 0, 0), lejos);
  cam.lookAt(mira); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

const Escena: React.FC<{s: number}> = ({s}) => {
  const tex = useNubes(), [vx, , vz] = posVenus(s);
  // rotación retrógrada lenta (exagerada para verla) + marca que la delata
  const giro = -s * 0.35;
  const orbita = tw(s * 1000, 6400, 1800);
  return <>
    <color attach="background" args={['#02030A']} />
    <ambientLight intensity={0.05} />
    <pointLight position={[0, 0, 0]} intensity={3200} distance={0} decay={2} color="#FFF1D6" castShadow />
    <Estrellas />
    {/* Sol: núcleo emisivo + halos */}
    <mesh><sphereGeometry args={[2.4, 48, 48]} /><meshBasicMaterial color="#FFD27A" /></mesh>
    {[3.2, 4.4, 6.5].map((r, i) => <mesh key={i}><sphereGeometry args={[r, 32, 32]} /><meshBasicMaterial color="#FF9F3D" transparent opacity={0.16 / (i + 1)} depthWrite={false} /></mesh>)}
    {/* órbita luminosa */}
    <mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[R, 0.06, 8, 256, Math.PI * 2 * orbita]} /><meshBasicMaterial color="#6FD3FF" transparent opacity={0.9} /></mesh>
    <mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[R, 0.25, 8, 256, Math.PI * 2 * orbita]} /><meshBasicMaterial color="#6FD3FF" transparent opacity={0.15} depthWrite={false} /></mesh>
    {/* Venus */}
    <group position={[vx, 0, vz]}>
      <mesh rotation={[0, giro, 0.05]} castShadow><sphereGeometry args={[1.5, 96, 96]} /><meshStandardMaterial map={tex} roughness={0.9} /></mesh>
      <mesh><sphereGeometry args={[1.58, 64, 64]} /><meshBasicMaterial color="#FFE3A8" transparent opacity={0.18} depthWrite={false} side={THREE.BackSide} blending={THREE.AdditiveBlending} /></mesh>
      {/* marca: un punto fijo en la superficie para ver el giro */}
      <group rotation={[0, giro, 0.05]}><mesh position={[1.5, 0.3, 0]}><sphereGeometry args={[0.05, 12, 12]} /><meshBasicMaterial color="#FF5F8F" /></mesh></group>
    </group>
    <Camara s={s} />
  </>;
};

// contador futurista
const Contador: React.FC<{ms: number; at: number; hasta: number; label: string; color: string; y: number; fin: number}> = ({ms, at, hasta, label, color, y, fin}) => {
  const k = tw(ms, at, 1600, EIO), vis = interpolate(ms, [at - 200, at, fin - 300, fin], [0, 1, 1, 0], cl);
  if (vis <= 0) return null;
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', opacity: vis, fontFamily: '"Inter Display", Inter, sans-serif', color: '#fff'}}>
    <div style={{fontSize: 40, letterSpacing: 12, fontWeight: 600, color}}>{label}</div>
    <div style={{fontSize: 170, fontWeight: 900, letterSpacing: -4, textShadow: `0 0 40px ${color}`}}>{Math.round(hasta * k)}<span style={{fontSize: 60, letterSpacing: 2}}> días</span></div>
  </div>;
};

export const Demo2Espacio: React.FC = () => {
  const f = useCurrentFrame(), s = f / 30, ms = s * 1000;
  return <AbsoluteFill style={{background: '#02030A'}}>
    <ThreeCanvas width={1080} height={1920} gl={{antialias: true}}><Escena s={s} /></ThreeCanvas>
    <Contador ms={ms} at={7000} hasta={225} label="1 AÑO EN VENUS" color="#6FD3FF" y={1380} fin={13200} />
    <Contador ms={ms} at={11200} hasta={243} label="1 DÍA EN VENUS" color="#FF5F8F" y={1080} fin={15000} />
    <Subs ms={ms} ws={WS} top={240} clave="#6FD3FF" sombra="0 0 20px rgba(0,0,0,.9)" />
  </AbsoluteFill>;
};
