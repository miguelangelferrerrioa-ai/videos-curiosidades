// @ts-nocheck  (tipos JSX de R3F)
// Vídeo 20 — Surtsey, la isla que nació del mar. ESTILO 3D LOW-POLY (Three.js en Remotion, render en GPU con --gl=angle).
// Un solo mundo continuo: la isla en el centro cambia de estado con la historia (sumergida → erupción → gris → verde → erosionada)
// y la cámara vuela de escena en escena. Miles de objetos con InstancedMesh (musgo, rocas, gaviotas, humo, burbujas, bombas de lava,
// espuma). Cielo, niebla y luz cambian por escena. Subtítulos palabra a palabra arriba; cifras grandes abajo.
import React, {useMemo, useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, Audio, interpolate, useCurrentFrame, Easing, staticFile} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import '@fontsource/montserrat/900.css';
import D from './surtsey.json';

const FPS = 30;
const F = D.frases;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EIO = Easing.bezier(0.65, 0, 0.35, 1);
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const AMAR = '#FFD23F';
const escena = (s: number) => {let i = 0; for (let k = 0; k < F.length; k++) if (s >= F[k].a - 0.35) i = k; return i;};
const rampa = (s: number, a: number, b: number) => interpolate(s, [a, b], [0, 1], {...cl, easing: EIO});

// ---------- ruido y relieve ----------
const hash = (x: number, z: number) => {const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s);};
const ruido = (x: number, z: number) => Math.sin(x * 0.9) * Math.cos(z * 0.8) * 0.5 + Math.sin(x * 2.1 + z * 1.3) * 0.25 + (hash(Math.round(x * 2), Math.round(z * 2)) - 0.5) * 0.25;
const altura = (x: number, z: number) => {
  const r = Math.hypot(x, z * 1.15) + ruido(x, z) * 1.2;
  return 7.5 * Math.exp(-Math.pow(r / 6.5, 2)) - 1.4 - 2.2 * Math.exp(-Math.pow(r / 1.6, 2)) + ruido(x * 1.7, z * 1.7) * 0.35;
};
// punto de la orilla en una dirección (donde la altura cruza 0,3)
const orilla = (dx: number, dz: number) => {for (let r = 3; r < 16; r += 0.05) if (altura(dx * r, dz * r) < 0.3) return [dx * r, altura(dx * r, dz * r), dz * r]; return [dx * 10, 0, dz * 10];};
const BP = orilla(0.8, 0.6);                                   // playa de la semilla
const TP = (() => {const x = 0.2 * 5, z = 0.98 * 5; return [x, altura(x, z), z];})(); // ladera de la tomatera
const CP = [-5.5, altura(-5.5, 1.5), 1.5];                       // cabaña de investigación

// ---------- estado de la isla según el tiempo ----------
const estado = (s: number) => {
  const i = escena(s);
  if (i === 0) return {up: 1, hgt: 1, verde: 1, size: 0.78, lava: 0, humo: 0, gaviotas: 1, cabana: 1, ola: 1};
  const up = i <= 2 ? 0 : i === 3 ? 0.55 * rampa(s, F[3].a, kw(3, 'negra') + 0.4) : i === 4 ? 0.55 + 0.45 * rampa(s, F[4].a, kw(4, '150') + 0.3) : 1;
  const lava = i === 2 ? 1 : i === 3 ? 1.2 : i === 4 ? 1.6 : 0;
  const humo = i === 1 ? 1 : i === 3 ? 1 : i === 4 ? 0.7 : 0;
  const verde = i < 7 ? 0 : i === 7 ? 0.03 : i === 8 ? 0.03 + 0.97 * rampa(s, kw(8, 'gaviotas') + 0.6, kw(8, 'verde') + 0.6) : 1;
  const size = i < 10 ? 1 : i === 10 ? 1 - 0.27 * rampa(s, kw(10, 'come') - 0.3, kw(10, 'mitad') + 0.5) : 0.73;
  const gaviotas = i < 8 ? 0 : rampa(s, F[8].a, kw(8, 'gaviotas') + 0.3);
  return {up, hgt: 1, verde, size, lava, humo, gaviotas, cabana: i >= 6 ? 1 : 0, ola: i === 10 ? 2.6 : 1};
};

// ---------- paleta por escena: [cielo alto, medio, horizonte, niebla, sol visible, luz sol, luz color, niebla cerca, niebla lejos] ----------
const PAL = [
  ['#262457', '#B4507A', '#FFB16E', '#D98579', 1, 2.6, '#FFC48A', 40, 200],   // 0 hoy, atardecer
  ['#3B4A66', '#8A93A6', '#E8C9A8', '#9AA3B0', 0.6, 1.6, '#FFE0C0', 30, 170], // 1 amanecer gris 1963
  ['#04161F', '#08303F', '#0E4A5A', '#0A3A4A', 0, 0.9, '#7FD0E0', 2, 42],     // 2 bajo el mar
  ['#2E2E36', '#5A5560', '#C08A6A', '#6E6670', 0.2, 1.4, '#FFB080', 25, 150], // 3 erupción, ceniza
  ['#06081A', '#1A1838', '#5A2A30', '#1A1626', 0, 0.25, '#8090FF', 25, 140],  // 4 noche de lava
  ['#4F7FB8', '#9CC1E0', '#E6EEF2', '#B9CCD8', 1, 2.2, '#FFF4E0', 40, 220],   // 5 día frío
  ['#4F7FB8', '#9CC1E0', '#E6EEF2', '#B9CCD8', 1, 2.2, '#FFF4E0', 40, 220],   // 6
  ['#5A8CC4', '#A8CBE6', '#F2EEDF', '#C4D2DA', 1, 2.3, '#FFF0D0', 40, 220],   // 7
  ['#5A9AD6', '#A8D4F0', '#F4F1DE', '#BFD6E2', 1, 2.4, '#FFF0D0', 40, 220],   // 8 primavera
  ['#5A9AD6', '#A8D4F0', '#F4F1DE', '#BFD6E2', 1, 2.4, '#FFF0D0', 40, 220],   // 9
  ['#2A3038', '#4A535E', '#7A848C', '#5A626C', 0, 1.1, '#C8D4E0', 15, 95],    // 10 temporal
  ['#1A1440', '#7A3A7A', '#FF8A5A', '#B0607A', 1, 2.2, '#FFB080', 40, 260],   // 11 crepúsculo final
];
const paleta = (s: number) => {
  const i = escena(s), k = i === 0 ? 1 : rampa(s, F[i].a - 0.35, F[i].a + 0.65), A = PAL[Math.max(0, i - 1)], B = PAL[i];
  const col = (j: number) => new THREE.Color(A[j]).lerp(new THREE.Color(B[j]), k);
  const num = (j: number) => A[j] + (B[j] - A[j]) * k;
  return {alto: col(0), medio: col(1), hor: col(2), niebla: col(3), sol: num(4), luz: num(5), luzC: col(6), cerca: num(7), lejos: num(8)};
};

// ---------- cámara: [p0, p1, l0, l1] por escena; dentro de la escena va de 0 a 1, entre escenas vuela 1,1 s ----------
const v = (a: number[], b: number[] = [0, 0, 0]) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const CAM = [
  [[26, 10, 28], [13, 6.5, 21], [0, 2.5, 0], [0, 3, 0]],
  [[24, 2.6, 30], [21, 2.2, 25], [0, 5, 0], [0, 7, 0]],
  [[17, -5, 19], [11, -7.5, 13], [0, -6, 0], [0, -6.5, 0]],
  [[22, 3, 22], [17, 7, 27], [0, 4, 0], [-2, 9, -8]],
  [[28, 11, 8], [18, 8, 19], [0, 3, 0], [0, 3.5, 0]],
  [[16, 13, 15], [11, 10, 13], [0, 2.5, 0], [0, 3, 0]],
  [v(CP, [4, 6, 12]), v(CP, [3, 4.5, 9]), v(CP, [0, 1, 0]), v(CP, [0, 1.2, 0])],
  [v(BP, [4, 3.2, 5]), v(BP, [2.8, 2.4, 3.4]), v(BP, [0, 0.4, 0]), v(BP, [0, 0.5, 0])],
  [[24, 9, 15], [15, 13, 22], [0, 4, 0], [0, 5, 0]],
  [v(TP, [3, 1.6, 3.4]), v(TP, [2, 1.2, 2.4]), v(TP, [0, 0.7, 0]), v(TP, [0, 0.9, 0])],
  [[19, 3, -15], [15, 4.5, -19], [0, 2, 0], [0, 2.5, 0]],
  [[15, 6, 22], [52, 22, 64], [0, 2, 0], [0, 1, 0]],
];
const camEn = (i: number, s: number) => {
  const a = F[i].a - 0.35, b = (F[i + 1]?.a ?? D.total) - 0.35, t = interpolate(s, [a, b], [0, 1], {...cl, easing: Easing.bezier(0.3, 0, 0.7, 1)});
  const [p0, p1, l0, l1] = CAM[i];
  return {p: new THREE.Vector3(...p0).lerp(new THREE.Vector3(...p1), t), l: new THREE.Vector3(...l0).lerp(new THREE.Vector3(...l1), t)};
};
const Camara: React.FC<{s: number}> = ({s}) => {
  const cam = useMemo(() => new THREE.PerspectiveCamera(50, 1080 / 1920, 0.1, 900), []);
  const i = escena(s), now = camEn(i, s);
  if (i > 0) {const k = rampa(s, F[i].a - 0.35, F[i].a + 0.75), prev = camEn(i - 1, s); now.p.copy(prev.p.lerp(now.p, k)); now.l.copy(prev.l.lerp(now.l, k));}
  cam.position.copy(now.p); cam.lookAt(now.l); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

// ---------- cielo en degradado ----------
const Cielo: React.FC<{p: any}> = ({p}) => {
  const mat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: {a: {value: new THREE.Color()}, m: {value: new THREE.Color()}, h: {value: new THREE.Color()}},
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'uniform vec3 a; uniform vec3 m; uniform vec3 h; varying vec3 vP; void main(){ float y = vP.y; vec3 c = mix(h, m, smoothstep(-0.02, 0.18, y)); c = mix(c, a, smoothstep(0.18, 0.6, y)); gl_FragColor = vec4(c,1.0); }',
  }), []);
  mat.uniforms.a.value.copy(p.alto); mat.uniforms.m.value.copy(p.medio); mat.uniforms.h.value.copy(p.hor);
  return <mesh material={mat}><sphereGeometry args={[500, 32, 16]} /></mesh>;
};

// ---------- océano ----------
const Oceano: React.FC<{s: number; ola: number}> = ({s, ola}) => {
  const geo = useMemo(() => {const g = new THREE.PlaneGeometry(460, 460, 120, 120); g.rotateX(-Math.PI / 2); return g;}, []);
  const base = useMemo(() => Float32Array.from(geo.attributes.position.array), [geo]);
  useLayoutEffect(() => {
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const x = base[i * 3], z = base[i * 3 + 2];
      p.setY(i, (Math.sin(x * 0.18 + s * 1.3) * 0.35 + Math.cos(z * 0.22 - s * 1.1) * 0.3) * ola + Math.sin((x + z) * 0.5 + s * 2.2) * 0.08 * ola);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  }, [s, geo, base, ola]);
  return <mesh geometry={geo} receiveShadow><meshStandardMaterial color="#2C3C6B" roughness={0.55} metalness={0.1} flatShading side={THREE.DoubleSide} /></mesh>;
};

// ---------- InstancedMesh: matrices (y colores) por fotograma ----------
const Instancias: React.FC<{n: number; geo: THREE.BufferGeometry; mat: THREE.Material; poner: (i: number, o: THREE.Object3D) => void; dep: any; sombra?: boolean; colores?: (i: number) => string}> = ({n, geo, mat, poner, dep, sombra = true, colores}) => {
  const ref = useRef<THREE.InstancedMesh>(null), o = useMemo(() => new THREE.Object3D(), []);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    for (let i = 0; i < n; i++) {o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); o.scale.set(1, 1, 1); poner(i, o); if (o.scale.x === 0) o.scale.set(1e-4, 1e-4, 1e-4); o.updateMatrix(); m.setMatrixAt(i, o.matrix);}
    m.instanceMatrix.needsUpdate = true;
    if (colores && !m.instanceColor) {const c = new THREE.Color(); for (let i = 0; i < n; i++) m.setColorAt(i, c.set(colores(i))); m.instanceColor.needsUpdate = true;}
  }, [dep, n, poner, colores, o]);
  return <instancedMesh ref={ref} args={[geo, mat, n]} castShadow={sombra} receiveShadow frustumCulled={false} />;
};
const puntos = (n: number, semilla: number, ok: (y: number) => boolean) => {
  const r: number[][] = []; let k = 0;
  while (r.length < n && k < n * 40) {k++; const x = (hash(k, semilla) - 0.5) * 34, z = (hash(semilla, k) - 0.5) * 34, y = altura(x, z); if (ok(y)) r.push([x, y, z]);}
  return r;
};

// ---------- geometrías y materiales compartidos ----------
const G = {
  roca: new THREE.IcosahedronGeometry(0.5, 0), cono: new THREE.ConeGeometry(0.22, 0.6, 5), humo: new THREE.IcosahedronGeometry(1, 0),
  bola: new THREE.IcosahedronGeometry(0.2, 0), espuma: new THREE.TetrahedronGeometry(0.35, 0),
  pajaro: (() => {const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0.35, -1, 0.25, -0.1, 0, 0, -0.35, 0, 0, 0.35, 0, 0, -0.35, 1, 0.25, -0.1], 3)); g.computeVertexNormals(); return g;})(),
};
const MAT = {
  roca: new THREE.MeshStandardMaterial({color: '#24222A', flatShading: true, roughness: 0.9}),
  blanco: new THREE.MeshStandardMaterial({color: '#ffffff', flatShading: true, roughness: 0.9}),
  pajaro: new THREE.MeshStandardMaterial({color: '#F4EEE6', side: THREE.DoubleSide, flatShading: true, emissive: '#FFE8D0', emissiveIntensity: 0.15}),
  humo: new THREE.MeshStandardMaterial({color: '#ffffff', flatShading: true, transparent: true, opacity: 0.8, roughness: 1}),
  lava: new THREE.MeshStandardMaterial({color: '#FF7A2B', emissive: '#FF4A10', emissiveIntensity: 2.5, flatShading: true}),
  burbuja: new THREE.MeshStandardMaterial({color: '#BFF4FF', emissive: '#7FE0F0', emissiveIntensity: 0.6, transparent: true, opacity: 0.7, flatShading: true}),
  espuma: new THREE.MeshStandardMaterial({color: '#F2F6FA', flatShading: true, transparent: true, opacity: 0.9}),
};

// ---------- isla ----------
const Terreno: React.FC<{verde: number; lava: number}> = ({verde, lava}) => {
  const geo = useMemo(() => {const g = new THREE.PlaneGeometry(36, 36, 72, 72); g.rotateX(-Math.PI / 2); const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) p.setY(i, altura(p.getX(i), p.getZ(i)));
    g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(p.count * 3), 3)); g.computeVertexNormals(); return g;}, []);
  useLayoutEffect(() => {
    const p = geo.attributes.position, c = geo.attributes.color, t = new THREE.Color();
    const cB = new THREE.Color('#24222A'), cA = new THREE.Color('#3B3436'), cC = new THREE.Color('#4A4448'), cM = new THREE.Color('#5E8F3E'), cM2 = new THREE.Color('#7DAA4A'), cL = new THREE.Color('#5A1E10');
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i), y = p.getY(i), h = hash(x, z);
      if (y < 0.5) t.copy(cA); else if (y > 4.2) t.copy(cB); else t.copy(h > 0.4 ? cC : cB);
      if (y >= 0.6 && y <= 4 && h < verde * 1.05 - 0.05 + (y < 3 ? 0.05 : -0.15)) t.copy(h > 0.5 ? cM : cM2).lerp(cB, THREE.MathUtils.smoothstep(y, 3, 4.5) * 0.6);
      if (lava > 0 && y > 3.6) t.lerp(cL, Math.min(1, lava * 0.5));
      c.setXYZ(i, t.r, t.g, t.b);
    }
    c.needsUpdate = true;
  }, [geo, verde, lava]);
  return <group>
    <mesh geometry={geo} castShadow receiveShadow><meshStandardMaterial vertexColors flatShading roughness={0.95} /></mesh>
    {/* raíz submarina del volcán */}
    <mesh position={[0, -9.4, 0]} receiveShadow><cylinderGeometry args={[11.5, 27, 16, 11, 2]} /><meshStandardMaterial color="#1E1C24" flatShading roughness={1} /></mesh>
  </group>;
};

const Cabana: React.FC<{s: number}> = ({s}) => <group position={CP as any} rotation={[0, 0.5, 0]} scale={0.8}>
  <mesh castShadow receiveShadow position={[0, 0.7, 0]}><boxGeometry args={[2.2, 1.4, 1.6]} /><meshStandardMaterial color="#E9E2D3" flatShading /></mesh>
  <mesh castShadow position={[0, 1.75, 0]} rotation={[0, 0, Math.PI / 4]} scale={[1, 1, 1.25]}><boxGeometry args={[1.3, 1.3, 1.4]} /><meshStandardMaterial color="#B5302E" flatShading /></mesh>
  <mesh position={[0.4, 0.55, 0.81]}><boxGeometry args={[0.5, 1, 0.02]} /><meshStandardMaterial color="#5A3A2A" /></mesh>
  {[0, 1, 2].map(k => {const a = s * 0.5 + k * 2.1, r = 2.2 + k * 0.4, x = Math.cos(a) * r, z = Math.sin(a) * r * 0.7;
    return <group key={k} position={[x, altura(CP[0] + x, CP[2] + z) - CP[1], z]} rotation={[0, -a, 0]} scale={0.5}>
      <mesh castShadow position={[0, 1.2, 0]}><capsuleGeometry args={[0.3, 0.8, 4, 8]} /><meshStandardMaterial color="#FF7A1A" flatShading /></mesh>
      <mesh castShadow position={[0, 2.05, 0]}><icosahedronGeometry args={[0.26, 1]} /><meshStandardMaterial color="#E8B48C" flatShading /></mesh>
      {[1, -1].map(j => <mesh key={j} castShadow position={[0, 0.4, 0.15 * j]} rotation={[0, 0, Math.sin(s * 5 + k) * 0.4 * j]}><boxGeometry args={[0.15, 0.8, 0.15]} /><meshStandardMaterial color="#2E3550" /></mesh>)}
    </group>;})}
</group>;

// planta pionera (oruga de mar: hojas carnosas y flores blancas)
const Brote: React.FC<{k: number; pos: number[]}> = ({k, pos}) => k <= 0 ? null : <group position={pos as any} scale={1.1 * k}>
  <mesh castShadow position={[0, 0.4, 0]}><cylinderGeometry args={[0.06, 0.08, 0.8, 5]} /><meshStandardMaterial color="#4F8A3A" flatShading /></mesh>
  {[0, 1, 2, 3, 4].map(j => <mesh key={j} castShadow position={[Math.cos(j * 1.26) * 0.35, 0.3 + j * 0.1, Math.sin(j * 1.26) * 0.35]} rotation={[0.6, j * 1.26, 0]}><icosahedronGeometry args={[0.22, 0]} /><meshStandardMaterial color="#6FB04A" flatShading /></mesh>)}
  {[0, 1, 2].map(j => <mesh key={j} position={[Math.cos(j * 2.1) * 0.15, 0.9, Math.sin(j * 2.1) * 0.15]}><icosahedronGeometry args={[0.12, 0]} /><meshStandardMaterial color="#FFFFFF" emissive="#FFFFFF" emissiveIntensity={0.2} flatShading /></mesh>)}
</group>;

const Tomatera: React.FC<{s: number}> = ({s}) => {
  const sale = rampa(s, kw(9, 'tomatera') - 0.2, kw(9, 'tomatera') + 0.4), quita = rampa(s, kw(9, 'arrancarla'), kw(9, 'arrancarla') + 0.8);
  if (sale <= 0 || quita >= 1 || escena(s) !== 9) return null;
  return <group position={[TP[0], TP[1] + quita * 3, TP[2]]} scale={0.6 * sale * (1 - quita * 0.6)} rotation={[0, s * 0.3, quita * 0.5]}>
    <mesh castShadow position={[0, 0.8, 0]}><cylinderGeometry args={[0.07, 0.1, 1.6, 6]} /><meshStandardMaterial color="#3F7A2E" flatShading /></mesh>
    {[0, 1, 2, 3, 4, 5].map(j => <mesh key={j} castShadow position={[Math.cos(j) * 0.45, 0.6 + j * 0.2, Math.sin(j) * 0.45]}><icosahedronGeometry args={[0.32, 0]} /><meshStandardMaterial color="#4E9A3A" flatShading /></mesh>)}
    {[0, 1, 2, 3].map(j => <mesh key={j} castShadow position={[Math.cos(j * 1.7 + 0.5) * 0.55, 0.7 + j * 0.25, Math.sin(j * 1.7 + 0.5) * 0.55]}><sphereGeometry args={[0.22, 12, 10]} /><meshStandardMaterial color="#E8322A" roughness={0.3} /></mesh>)}
    {quita > 0 && [0, 1, 2].map(j => <mesh key={j} position={[Math.cos(j * 2) * 0.15, -0.2 - j * 0.15, Math.sin(j * 2) * 0.15]}><cylinderGeometry args={[0.02, 0.04, 0.6, 4]} /><meshStandardMaterial color="#7A5A3A" /></mesh>)}
  </group>;
};

// gigante de fuego (Surtur) detrás de la isla, con espada llameante
const Gigante: React.FC<{s: number}> = ({s}) => {
  const k = interpolate(s, [kw(3, 'surtur') - 0.2, kw(3, 'surtur') + 0.5, F[4].a - 0.6, F[4].a], [0, 1, 1, 0], cl);
  if (k <= 0) return null;
  const m = <meshStandardMaterial color="#FF5A1A" emissive="#FF3A0A" emissiveIntensity={1.6} transparent opacity={0.55 * k} flatShading depthWrite={false} />;
  return <group position={[-14, -6 + k * 4, -26]} scale={2.3} rotation={[0, 0.3, 0]}>
    <mesh position={[0, 7, 0]} scale={[1.6, 2.4, 1]}><icosahedronGeometry args={[1.6, 0]} />{m}</mesh>
    <mesh position={[0, 11.2, 0]}><icosahedronGeometry args={[1.1, 0]} />{m}</mesh>
    {[1, -1].map(j => <mesh key={j} position={[2.6 * j, 7.6, 0]} rotation={[0, 0, j * 0.5]}><boxGeometry args={[0.8, 4, 0.8]} />{m}</mesh>)}
    {[1, -1].map(j => <mesh key={j} position={[1 * j, 2.6, 0]}><boxGeometry args={[1, 5, 1]} />{m}</mesh>)}
    <mesh position={[3.8, 12, 0]} rotation={[0, 0, -0.25 + Math.sin(s * 2) * 0.05]}><boxGeometry args={[0.35, 9, 0.2]} /><meshStandardMaterial color="#FFD24A" emissive="#FFB020" emissiveIntensity={3} transparent opacity={0.8 * k} /></mesh>
    <pointLight position={[0, 8, 4]} color="#FF6A2A" intensity={200 * k} distance={60} />
  </group>;
};

// lupa de la ciencia
const Lupa: React.FC<{s: number}> = ({s}) => {
  const k = interpolate(s, [kw(5, 'unico') - 0.2, kw(5, 'unico') + 0.4, F[6].a - 0.4, F[6].a], [0, 1, 1, 0], cl);
  if (k <= 0) return null;
  return <group position={[5.5, 7 + Math.sin(s * 1.5) * 0.3, 5.5]} rotation={[0.35, Math.PI / 4, 0]} scale={k}>
    <mesh castShadow><torusGeometry args={[2, 0.22, 8, 24]} /><meshStandardMaterial color="#2E3550" metalness={0.5} roughness={0.3} /></mesh>
    <mesh><circleGeometry args={[2, 24]} /><meshStandardMaterial color="#CFEFFF" transparent opacity={0.25} roughness={0} side={THREE.DoubleSide} /></mesh>
    <mesh castShadow position={[0, -3.2, 0]}><cylinderGeometry args={[0.25, 0.3, 2.4, 8]} /><meshStandardMaterial color="#B5302E" flatShading /></mesh>
  </group>;
};

// pesquero de 1963
const Barco: React.FC<{s: number}> = ({s}) => escena(s) !== 1 && escena(s) !== 0 ? null : <group position={[16, Math.sin(s * 1.6) * 0.2, 18]} rotation={[Math.sin(s * 1.3) * 0.05, 2.4, Math.sin(s * 1.1) * 0.06]} visible={escena(s) === 1}>
  <mesh castShadow position={[0, 0.4, 0]}><boxGeometry args={[4.6, 1.1, 1.7]} /><meshStandardMaterial color="#B23A3A" flatShading /></mesh>
  <mesh castShadow position={[2.6, 0.55, 0]} rotation={[0, 0, 0.5]}><boxGeometry args={[1.2, 0.8, 1.6]} /><meshStandardMaterial color="#B23A3A" flatShading /></mesh>
  <mesh castShadow position={[-0.6, 1.5, 0]}><boxGeometry args={[1.6, 1.2, 1.3]} /><meshStandardMaterial color="#EDE6DA" flatShading /></mesh>
  <mesh castShadow position={[1.1, 2.4, 0]}><cylinderGeometry args={[0.07, 0.07, 3, 5]} /><meshStandardMaterial color="#3A3033" /></mesh>
  <mesh position={[-0.2, 1.6, 0.66]}><boxGeometry args={[0.6, 0.35, 0.02]} /><meshStandardMaterial color="#FFD27A" emissive="#FFB84A" emissiveIntensity={1.5} /></mesh>
</group>;

// ríos de lava (tubos que se dibujan ladera abajo)
const Rios: React.FC<{k: number}> = ({k}) => {
  const geos = useMemo(() => [0.3, 2.2, 4.1].map(a => {const pts = []; for (let r = 1.6; r < 11; r += 0.5) {const x = Math.cos(a + r * 0.05) * r, z = Math.sin(a + r * 0.05) * r; pts.push(new THREE.Vector3(x, Math.max(-0.2, altura(x, z)) + 0.12, z));}
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.28, 5);}), []);
  geos.forEach(g => g.setDrawRange(0, Math.floor(g.index.count * k / 3) * 3));
  return k <= 0 ? null : <>{geos.map((g, i) => <mesh key={i} geometry={g} material={MAT.lava} />)}</>;
};

// ---------- mundo ----------
const Mundo: React.FC<{s: number; e: any}> = ({s, e}) => {
  const f = Math.round(s * FPS), i = escena(s);
  const rocas = useMemo(() => puntos(520, 3, y => y > -0.6 && y < 0.9).filter(([x, , z]) => Math.hypot(x - BP[0], z - BP[2]) > 2.5), []);
  const musgo = useMemo(() => puntos(2600, 7, y => y > 0.7 && y < 3.8), []);
  const pilares = useMemo(() => Array.from({length: 26}, (_, j) => {const a = j * 2.39, r = 20 + hash(j, 1) * 16; return [Math.cos(a) * r, Math.sin(a) * r, 1 + hash(j, 2) * 3];}), []);
  const off = -9 * (1 - e.up), crY = 3.6 + off;

  const ponRoca = useMemo(() => (j, o) => {const [x, y, z] = rocas[j]; o.position.set(x, y, z); o.rotation.set(j, j * 2.1, j * 0.7); const k = 0.4 + hash(j, 9) * 1.1; o.scale.set(k, k * 0.7, k);}, [rocas]);
  const ponMusgo = useMemo(() => (j, o) => {const [x, y, z] = musgo[j]; const h = hash(j, 11), vis = interpolate(e.verde, [h * 0.95, h * 0.95 + 0.05], [0, 1], cl); const k = (0.6 + hash(j, 4) * 0.9) * vis * (Math.hypot(x - TP[0], z - TP[2]) < 1.8 ? 0 : 1); o.position.set(x, y + 0.2 * k, z); o.rotation.set(0, j, Math.sin(s * 1.5 + j) * 0.08); o.scale.set(k, k, k);}, [musgo, s, e.verde]);
  const ponPilar = useMemo(() => (j, o) => {const [x, z, h] = pilares[j]; o.position.set(x, h / 2 - 1, z); o.rotation.set(0, j, 0); o.scale.set(1, h, 1);}, [pilares]);
  const ponPajaro = useMemo(() => (j, o) => {
    const b = j % 3, r = 6 + b * 5 + hash(j, 5) * 4, vv = 0.25 + b * 0.08, a = s * vv * (b === 1 ? -1 : 1) + hash(j, 6) * Math.PI * 2;
    const vis = hash(j, 12) < e.gaviotas ? 1 : 0, llega = (1 - e.gaviotas) * 40;
    o.position.set(Math.cos(a) * (r + llega), 6 + b * 2.5 + hash(j, 7) * 3 + Math.sin(s * 2 + j) * 0.3, Math.sin(a) * (r + llega));
    o.rotation.set(0, -a + (b === 1 ? Math.PI : 0), 0);
    const ale = Math.sin(s * 9 + j * 1.7); o.scale.set(0.55 * vis, 0.55 * (0.2 + ale * 1.2) * vis, 0.55 * vis);
  }, [s, e.gaviotas]);
  // humo: columna negra de tefra + vapor blanco; sale del mar (escena 1) o del cráter
  const ponHumo = useMemo(() => (j, o) => {
    const t = (s * 0.09 + hash(j, 8)) % 1, d = t * 12, y0 = Math.max(0, crY);
    o.position.set(Math.sin(j * 3.1) * (0.6 + d * 0.4) + d * 0.8, y0 + d * 3.2, Math.cos(j * 2.3) * (0.6 + d * 0.4));
    o.rotation.set(j, t * 2, 0); const k = (0.3 + t * 1.7) * (1 - Math.pow(t, 6)) * e.humo; o.scale.set(k, k, k);
  }, [s, crY, e.humo]);
  const colHumo = useMemo(() => (j) => j % 3 === 0 ? '#2A2628' : j % 3 === 1 ? '#6A6066' : '#E8E4E6', []);
  // burbujas bajo el mar
  const ponBurbuja = useMemo(() => (j, o) => {const t = (s * 0.25 + hash(j, 13)) % 1, vis = i === 2 ? 1 : 0;
    o.position.set((hash(j, 14) - 0.5) * 3 + Math.sin(s * 3 + j) * 0.2, crY + t * (-crY), (hash(j, 15) - 0.5) * 3); const k = (0.4 + t) * vis; o.scale.set(k, k, k);}, [s, crY, i]);
  // bombas de lava en parábola
  const ponBomba = useMemo(() => (j, o) => {const t = (s * 0.55 + hash(j, 16)) % 1, a = hash(j, 17) * 6.28, vel = 2 + hash(j, 18) * 6, vis = e.lava > 1 && crY > 0 ? 1 : 0;
    o.position.set(Math.cos(a) * vel * t, crY + 14 * t - 16 * t * t, Math.sin(a) * vel * t); o.rotation.set(t * 5, j, 0); const k = vis * (1 - t * 0.5); o.scale.set(k, k, k);}, [s, crY, e.lava]);
  // espuma del temporal
  const ponEspuma = useMemo(() => (j, o) => {const t = (s * 0.7 + hash(j, 19)) % 1, a = hash(j, 20) * 6.28, r = 10 * e.size + hash(j, 21) * 2, vis = e.ola > 1.5 ? 1 : 0;
    o.position.set(Math.cos(a) * r, Math.sin(t * Math.PI) * 3, Math.sin(a) * r); o.rotation.set(t * 4, j, t * 3); const k = vis * Math.sin(t * Math.PI); o.scale.set(k, k, k);}, [s, e.size, e.ola]);
  const colMusgo = useMemo(() => (j) => ['#5E8F3E', '#7DAA4A', '#4C7A35', '#9BB85A'][j % 4], []);
  const broteK = i >= 7 ? rampa(s, kw(7, 'planta') - 0.3, kw(7, 'planta') + 0.6) : 0;
  const semilla = i === 7 ? rampa(s, kw(7, 'semilla') - 0.3, F[7].b + 0.3) : -1;
  const dir = [BP[0] / Math.hypot(BP[0], BP[2]), BP[2] / Math.hypot(BP[0], BP[2])];

  return <group>
    <group position={[0, off, 0]} scale={[e.size, 1, e.size]}>
      <Terreno verde={e.verde} lava={e.lava} />
      <Instancias n={rocas.length} geo={G.roca} mat={MAT.roca} poner={ponRoca} dep={0} />
      <Instancias n={musgo.length} geo={G.cono} mat={MAT.blanco} poner={ponMusgo} dep={f} colores={colMusgo} />
      <mesh position={[0, 3.55, 0]} rotation={[-Math.PI / 2, 0, 0]} visible={e.lava > 0}><circleGeometry args={[1.2, 8]} /><meshStandardMaterial color="#FF6A2B" emissive="#FF4A10" emissiveIntensity={2.4} /></mesh>
      <pointLight position={[0, 5, 0]} color="#FF7A3A" intensity={90 * e.lava} distance={18} />
      {e.lava > 1.4 && <Rios k={rampa(s, F[4].a, kw(4, '150'))} />}
      {e.cabana > 0 && <Cabana s={s} />}
      <Brote k={broteK} pos={[BP[0] - dir[0] * 1.2, BP[1] + 0.1, BP[2] - dir[1] * 1.2]} />
      <Tomatera s={s} />
    </group>
    <Instancias n={300} geo={G.pajaro} mat={MAT.pajaro} poner={ponPajaro} dep={f} sombra={false} />
    <Instancias n={110} geo={G.humo} mat={MAT.humo} poner={ponHumo} dep={f} colores={colHumo} />
    <Instancias n={160} geo={G.bola} mat={MAT.burbuja} poner={ponBurbuja} dep={f} sombra={false} />
    <Instancias n={120} geo={G.bola} mat={MAT.lava} poner={ponBomba} dep={f} sombra={false} />
    <Instancias n={260} geo={G.espuma} mat={MAT.espuma} poner={ponEspuma} dep={f} sombra={false} />
    {semilla >= 0 && semilla < 1 && <mesh position={[BP[0] + dir[0] * 9 * (1 - semilla), 0.25 + Math.sin(s * 3) * 0.12, BP[2] + dir[1] * 9 * (1 - semilla)]} scale={[0.35, 0.22, 0.22]} rotation={[0, s, Math.sin(s * 2) * 0.3]}>
      <icosahedronGeometry args={[1, 1]} /><meshStandardMaterial color="#8A5A34" flatShading /></mesh>}
    <mesh position={[0, -17, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[300, 300]} /><meshStandardMaterial color="#2A3A3A" flatShading /></mesh>
    <Barco s={s} />
    <Gigante s={s} />
    <Lupa s={s} />
  </group>;
};

const Escena: React.FC<{s: number}> = ({s}) => {
  const p = paleta(s), e = estado(s), dia = rampa(s, F[5].a - 0.35, F[5].a + 0.65) * (1 - rampa(s, F[10].a - 0.35, F[10].a + 0.65));
  return <>
    <fog attach="fog" args={[p.niebla, p.cerca, p.lejos]} />
    <Cielo p={p} />
    <group position={[-140, 26, -300]} visible={p.sol > 0.05}><mesh><circleGeometry args={[15, 32]} /><meshBasicMaterial color="#FFE0A0" fog={false} transparent opacity={p.sol} /></mesh><mesh position={[0, 0, -1]}><circleGeometry args={[34, 32]} /><meshBasicMaterial color="#FFB070" fog={false} transparent opacity={0.22 * p.sol} /></mesh></group>
    <hemisphereLight args={[p.medio, '#2A2550', 0.75]} />
    <ambientLight intensity={0.18} />
    <directionalLight castShadow position={[-60 + 120 * dia, 30 + 20 * dia, -120 + 170 * dia]} intensity={p.luz} color={p.luzC} shadow-mapSize={[4096, 4096]} shadow-bias={-0.0004}
      shadow-camera-left={-45} shadow-camera-right={45} shadow-camera-top={45} shadow-camera-bottom={-45} shadow-camera-far={320} />
    <directionalLight position={[50, 30, 60]} intensity={0.25 + p.luz * 0.38} color="#C8D0FF" />
    <Camara s={s} />
    <Oceano s={s} ola={e.ola} />
    <Mundo s={s} e={e} />
  </>;
};

// ---------- textos ----------
const CLAVES = F.map(f => f.clave.split('|'));
const Subtitulo: React.FC<{s: number}> = ({s}) => {
  const i = F.findLastIndex(f => s >= f.words[0].a - 0.05); if (i < 0) return null;
  const fr = F[i]; if (s > fr.b + 0.5) return null;
  const j = fr.words.findLastIndex(w => s >= w.a - 0.03); if (j < 0) return null;
  const w = fr.words[j], k = s - w.a, clave = CLAVES[i].some(c => nz(w.w).includes(c) && c.length > 0);
  const pop = interpolate(k, [0, 0.07, 0.16], [0.72, 1.12, 1], cl);
  return <div style={{position: 'absolute', top: 300, width: '100%', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900,
    fontSize: clave ? 150 : 118, color: clave ? AMAR : '#FFFFFF', textTransform: 'uppercase', transform: `scale(${pop})`, letterSpacing: -2,
    textShadow: '0 8px 0 rgba(0,0,0,.38), 0 0 40px rgba(0,0,0,.5)'}}>{w.w.replace(/[…,.:;]+$/, '')}</div>;
};
const Tag: React.FC<{s: number; text: string; at: number; hasta: number; color?: string; size?: number; y?: number}> = ({s, text, at, hasta: h0, color = '#FFFFFF', size = 160, y = 1380}) => {
  const hasta = Math.max(h0, at + 1.2);
  const k = interpolate(s, [at, at + 0.2, hasta - 0.25, hasta], [0, 1, 1, 0], cl);
  if (k <= 0) return null;
  const pop = interpolate(s - at, [0, 0.1, 0.22], [0.6, 1.1, 1], cl);
  return <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, color, opacity: k,
    letterSpacing: -3, transform: `scale(${pop})`, textShadow: '0 10px 0 rgba(0,0,0,.4), 0 0 50px rgba(0,0,0,.55)'}}>{text}</div>;
};
const fin = (i: number) => F[i + 1]?.a - 0.35 ?? D.total;
const Tags: React.FC<{s: number}> = ({s}) => <>
  <Tag s={s} text="SOLO CIENTÍFICOS" at={kw(0, 'permiso')} hasta={fin(0)} size={96} color={AMAR} />
  <Tag s={s} text="14 NOV 1963" at={F[1].a} hasta={fin(1)} size={120} />
  <Tag s={s} text="−130 m" at={kw(2, '130')} hasta={fin(2)} color="#7FE0F0" />
  <Tag s={s} text="SURTSEY" at={kw(3, 'surtsey')} hasta={kw(3, 'surtur')} color="#FF8A3D" size={150} />
  <Tag s={s} text="150 m" at={kw(4, '150')} hasta={fin(4)} color="#FF8A3D" />
  <Tag s={s} text="1963 → 1967" at={kw(4, '3')} hasta={kw(4, '150')} size={110} />
  <Tag s={s} text="SIN SEMILLAS" at={kw(6, 'semilla')} hasta={fin(6)} size={110} color={AMAR} />
  <Tag s={s} text="1965" at={kw(7, '1965')} hasta={fin(7)} color="#9BE36A" />
  <Tag s={s} text="1969 🍅" at={kw(9, 'tomatera')} hasta={fin(9)} size={130} />
  <Tag s={s} text="2,7 → 1,3 km²" at={kw(10, 'mitad') - 0.3} hasta={kw(10, 'mitad') + 1.3} size={110} color={AMAR} />
</>;

export const SurtseyTres: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const s = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{background: '#1A1440'}}>
    <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping}}><Escena s={s} /></ThreeCanvas>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 60%, rgba(10,6,24,.55) 100%)', pointerEvents: 'none'}} />
    <Subtitulo s={s} />
    <Tags s={s} />
    {audio && D.audio && <Audio src={staticFile(D.audio)} />}
  </AbsoluteFill>;
};

// portada: la isla verde hoy al atardecer, con titular
const PortadaEscena: React.FC = () => <AbsoluteFill>
  <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping}}><Escena s={2.2} /></ThreeCanvas>
</AbsoluteFill>;
export const SurtseyPortada: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <PortadaEscena />
  <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(0,0,0,.15) 15%, rgba(0,0,0,.55) 35%, rgba(0,0,0,0) 60%)'}} />
  <div style={{position: 'absolute', top: 330, left: 40, right: 40, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, lineHeight: 0.98, letterSpacing: -3,
    textShadow: '0 10px 0 rgba(0,0,0,.6), 0 0 70px rgba(0,0,0,.8)'}}>
    <div style={{fontSize: 124, color: '#FFFFFF'}}>LA ISLA QUE</div>
    <div style={{fontSize: 150, color: AMAR}}>NADIE PISA</div>
  </div>
</AbsoluteFill>;
