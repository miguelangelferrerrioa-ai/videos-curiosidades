// @ts-nocheck  (tipos JSX de R3F)
// Prueba 3D low-poly (10 s): isla volcánica al atardecer (gancho del vídeo 20, Surtsey).
// Three.js en Remotion: cielo en degradado, océano animado, isla con colores por altura, miles de objetos con InstancedMesh
// (rocas, matas de musgo, gaviotas, humo), niebla, luz de sol rasante con sombras, cámara que vuela por una curva
// y subtítulos palabra a palabra arriba. Render en GPU: --gl=angle.
import React, {useMemo, useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import '@fontsource/montserrat/900.css';

const FPS = 30;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const C = {cieloAlto: '#262457', cieloMedio: '#B4507A', horizonte: '#FFB16E', sol: '#FFE3A8', mar: '#2C3C6B', basalto: '#24222A', arena: '#3B3436', musgo: '#5E8F3E', musgo2: '#7DAA4A', niebla: '#D98579'};

// ruido determinista barato
const hash = (x: number, z: number) => {const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s);};
const ruido = (x: number, z: number) => Math.sin(x * 0.9) * Math.cos(z * 0.8) * 0.5 + Math.sin(x * 2.1 + z * 1.3) * 0.25 + (hash(Math.round(x * 2), Math.round(z * 2)) - 0.5) * 0.25;
// altura de la isla en (x, z): cono volcánico con cráter, por debajo del mar fuera del radio 11
const altura = (x: number, z: number) => {
  const r = Math.hypot(x, z * 1.15) + ruido(x, z) * 1.2;
  const cono = 7.5 * Math.exp(-Math.pow(r / 6.5, 2)) - 1.4;
  const crater = -2.2 * Math.exp(-Math.pow(r / 1.6, 2));
  return cono + crater + ruido(x * 1.7, z * 1.7) * 0.35;
};

// ---------- cielo en degradado ----------
const Cielo: React.FC = () => {
  const mat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: {a: {value: new THREE.Color(C.cieloAlto)}, m: {value: new THREE.Color(C.cieloMedio)}, h: {value: new THREE.Color(C.horizonte)}},
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'uniform vec3 a; uniform vec3 m; uniform vec3 h; varying vec3 vP; void main(){ float y = vP.y; vec3 c = mix(h, m, smoothstep(0.0, 0.18, y)); c = mix(c, a, smoothstep(0.18, 0.6, y)); gl_FragColor = vec4(c,1.0); }',
  }), []);
  return <mesh material={mat}><sphereGeometry args={[400, 32, 16]} /></mesh>;
};

// ---------- océano con olas (geometría recalculada por fotograma) ----------
const Oceano: React.FC<{s: number}> = ({s}) => {
  const geo = useMemo(() => {const g = new THREE.PlaneGeometry(420, 420, 110, 110); g.rotateX(-Math.PI / 2); return g;}, []);
  const base = useMemo(() => Float32Array.from(geo.attributes.position.array), [geo]);
  useLayoutEffect(() => {
    const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) {
      const x = base[i * 3], z = base[i * 3 + 2];
      p.setY(i, Math.sin(x * 0.18 + s * 1.3) * 0.35 + Math.cos(z * 0.22 - s * 1.1) * 0.3 + Math.sin((x + z) * 0.5 + s * 2.2) * 0.08);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  }, [s, geo, base]);
  return <mesh geometry={geo} receiveShadow><meshStandardMaterial color={C.mar} roughness={0.55} metalness={0.1} flatShading /></mesh>;
};

// ---------- isla ----------
const Isla: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.PlaneGeometry(36, 36, 72, 72); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, col: number[] = [];
    const cB = new THREE.Color(C.basalto), cA = new THREE.Color(C.arena), cM = new THREE.Color(C.musgo), cM2 = new THREE.Color(C.musgo2), tmp = new THREE.Color();
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i), y = altura(x, z); p.setY(i, y);
      if (y < 0.5) tmp.copy(cA); else if (y > 4.2) tmp.copy(cB); else tmp.copy(hash(x, z) > 0.5 ? cM : cM2).lerp(cB, THREE.MathUtils.smoothstep(y, 3, 4.5));
      col.push(tmp.r, tmp.g, tmp.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
  }, []);
  return <mesh geometry={geo} castShadow receiveShadow><meshStandardMaterial vertexColors flatShading roughness={0.95} /></mesh>;
};

// ---------- InstancedMesh genérico: fija las matrices en cada fotograma ----------
const Instancias: React.FC<{n: number; geo: THREE.BufferGeometry; mat: THREE.Material; poner: (i: number, o: THREE.Object3D) => void; dep: number; sombra?: boolean; colores?: (i: number) => string}> = ({n, geo, mat, poner, dep, sombra = true, colores}) => {
  const ref = useRef<THREE.InstancedMesh>(null), o = useMemo(() => new THREE.Object3D(), []);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    for (let i = 0; i < n; i++) {o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); o.scale.set(1, 1, 1); poner(i, o); o.updateMatrix(); m.setMatrixAt(i, o.matrix);}
    m.instanceMatrix.needsUpdate = true;
    if (colores && !m.instanceColor) {const c = new THREE.Color(); for (let i = 0; i < n; i++) m.setColorAt(i, c.set(colores(i))); m.instanceColor.needsUpdate = true;}
  }, [dep, n, poner, colores, o]);
  return <instancedMesh ref={ref} args={[geo, mat, n]} castShadow={sombra} receiveShadow frustumCulled={false} />;
};

// puntos fijos sobre la isla (rocas en la orilla, musgo en la ladera)
const puntos = (n: number, semilla: number, ok: (y: number) => boolean) => {
  const r: [number, number, number][] = []; let k = 0;
  while (r.length < n && k < n * 40) {k++; const x = (hash(k, semilla) - 0.5) * 34, z = (hash(semilla, k) - 0.5) * 34, y = altura(x, z); if (ok(y)) r.push([x, y, z]);}
  return r;
};

const Mundo: React.FC<{s: number}> = ({s}) => {
  const f = Math.round(s * FPS);
  const R = useMemo(() => ({
    roca: new THREE.IcosahedronGeometry(0.5, 0), cono: new THREE.ConeGeometry(0.22, 0.6, 5), humo: new THREE.IcosahedronGeometry(1, 0),
    columna: new THREE.CylinderGeometry(0.35, 0.7, 1, 6),
    pajaro: (() => {const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0.35, -1, 0.25, -0.1, 0, 0, -0.35, 0, 0, 0.35, 0, 0, -0.35, 1, 0.25, -0.1], 3)); g.computeVertexNormals(); return g;})(),
    mRoca: new THREE.MeshStandardMaterial({color: C.basalto, flatShading: true, roughness: 0.9}),
    mMusgo: new THREE.MeshStandardMaterial({color: '#ffffff', flatShading: true, roughness: 0.9}),
    mPajaro: new THREE.MeshStandardMaterial({color: '#F4EEE6', side: THREE.DoubleSide, flatShading: true, emissive: '#FFB38A', emissiveIntensity: 0.25}),
    mHumo: new THREE.MeshStandardMaterial({color: '#B8A9B0', flatShading: true, transparent: true, opacity: 0.6, roughness: 1, emissive: '#5A3A4A', emissiveIntensity: 0.4}),
  }), []);
  const rocas = useMemo(() => puntos(520, 3, y => y > -0.6 && y < 0.9), []);
  const musgo = useMemo(() => puntos(2600, 7, y => y > 0.7 && y < 3.8), []);
  const pilares = useMemo(() => Array.from({length: 26}, (_, i) => {const a = i * 2.39, r = 20 + hash(i, 1) * 16; return [Math.cos(a) * r, Math.sin(a) * r, 1 + hash(i, 2) * 3];}), []);

  const ponRoca = useMemo(() => (i, o) => {const [x, y, z] = rocas[i]; o.position.set(x, y, z); o.rotation.set(i, i * 2.1, i * 0.7); const k = 0.4 + hash(i, 9) * 1.1; o.scale.set(k, k * 0.7, k);}, [rocas]);
  const ponMusgo = useMemo(() => (i, o) => {const [x, y, z] = musgo[i]; const k = 0.6 + hash(i, 4) * 0.9; o.position.set(x, y + 0.2 * k, z); o.rotation.set(0, i, Math.sin(s * 1.5 + i) * 0.08); o.scale.set(k, k, k);}, [musgo, s]);
  const ponPilar = useMemo(() => (i, o) => {const [x, z, h] = pilares[i]; o.position.set(x, h / 2 - 1, z); o.rotation.set(0, i, 0); o.scale.set(1, h, 1);}, [pilares]);
  // gaviotas: 3 bandadas que giran alrededor del cráter, con aleteo (escala en y)
  const ponPajaro = useMemo(() => (i, o) => {
    const b = i % 3, r = 6 + b * 5 + hash(i, 5) * 4, v = 0.25 + b * 0.08, a = s * v * (b === 1 ? -1 : 1) + hash(i, 6) * Math.PI * 2;
    o.position.set(Math.cos(a) * r, 6 + b * 2.5 + hash(i, 7) * 3 + Math.sin(s * 2 + i) * 0.3, Math.sin(a) * r);
    o.rotation.set(0, -a + (b === 1 ? Math.PI : 0), 0);
    const ale = Math.sin(s * 9 + i * 1.7); o.scale.set(0.55, 0.55 * (0.2 + ale * 1.2), 0.55);
  }, [s]);
  // humo y vapor que suben del cráter
  const ponHumo = useMemo(() => (i, o) => {
    const t = (s * 0.09 + hash(i, 8)) % 1, d = t * 10;
    o.position.set(Math.sin(i * 3.1) * (0.6 + d * 0.35) + d * 0.9, 5.2 + d * 3.2, Math.cos(i * 2.3) * (0.6 + d * 0.35));
    o.rotation.set(i, t * 2, 0); const k = (0.3 + t * 1.5) * (1 - Math.pow(t, 6)); o.scale.set(k, k, k);
  }, [s]);
  const colMusgo = useMemo(() => (i) => ['#5E8F3E', '#7DAA4A', '#4C7A35', '#9BB85A'][i % 4], []);

  return <group>
    <Isla />
    <Instancias n={rocas.length} geo={R.roca} mat={R.mRoca} poner={ponRoca} dep={0} />
    <Instancias n={musgo.length} geo={R.cono} mat={R.mMusgo} poner={ponMusgo} dep={f} colores={colMusgo} />
    <Instancias n={pilares.length} geo={R.columna} mat={R.mRoca} poner={ponPilar} dep={0} />
    <Instancias n={300} geo={R.pajaro} mat={R.mPajaro} poner={ponPajaro} dep={f} sombra={false} />
    <Instancias n={90} geo={R.humo} mat={R.mHumo} poner={ponHumo} dep={f} />
    <mesh position={[0, 3.3, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[1.1, 8]} /><meshStandardMaterial color="#FF6A2B" emissive="#FF4A10" emissiveIntensity={2.2} /></mesh>
    <pointLight position={[0, 4.5, 0]} color="#FF7A3A" intensity={60} distance={14} />
    <Barco s={s} />
  </group>;
};

// pesquero low-poly que cabecea
const Barco: React.FC<{s: number}> = ({s}) => <group position={[-30, Math.sin(s * 1.6) * 0.2, -18]} rotation={[Math.sin(s * 1.3) * 0.05, 0.9, Math.sin(s * 1.1) * 0.06]}>
  <mesh castShadow position={[0, 0.4, 0]}><boxGeometry args={[4.6, 1.1, 1.7]} /><meshStandardMaterial color="#B23A3A" flatShading /></mesh>
  <mesh castShadow position={[2.6, 0.55, 0]} rotation={[0, 0, 0.5]}><boxGeometry args={[1.2, 0.8, 1.6]} /><meshStandardMaterial color="#B23A3A" flatShading /></mesh>
  <mesh castShadow position={[-0.6, 1.5, 0]}><boxGeometry args={[1.6, 1.2, 1.3]} /><meshStandardMaterial color="#EDE6DA" flatShading /></mesh>
  <mesh castShadow position={[1.1, 2.4, 0]}><cylinderGeometry args={[0.07, 0.07, 3, 5]} /><meshStandardMaterial color="#3A3033" /></mesh>
  <mesh position={[-0.2, 1.6, 0.66]}><boxGeometry args={[0.6, 0.35, 0.02]} /><meshStandardMaterial color="#FFD27A" emissive="#FFB84A" emissiveIntensity={1.5} /></mesh>
</group>;

// cámara que vuela por una curva suave
const Camara: React.FC<{s: number}> = ({s}) => {
  const cam = useMemo(() => new THREE.PerspectiveCamera(50, 1080 / 1920, 0.1, 900), []);
  const ruta = useMemo(() => new THREE.CatmullRomCurve3([[30, 11, 34], [16, 7, 26], [2, 9, 24], [-14, 13, 18], [-22, 8, 6], [-19, 4.8, -3]].map(p => new THREE.Vector3(...p))), []);
  const mira = useMemo(() => new THREE.CatmullRomCurve3([[0, 3, 0], [0, 3.5, 0], [0, 4, 0], [-2, 4, -2], [-12, 2, -10], [-31, 1.8, -20]].map(p => new THREE.Vector3(...p))), []);
  const t = interpolate(s, [0, 10], [0, 1], {...cl, easing: Easing.bezier(0.45, 0, 0.55, 1)});
  cam.position.copy(ruta.getPoint(t)); cam.lookAt(mira.getPoint(t)); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};

const Escena: React.FC<{s: number}> = ({s}) => <>
  <fog attach="fog" args={[C.niebla, 30, 190]} />
  <Cielo />
  <mesh position={[-140, 22, -300]}><circleGeometry args={[18, 32]} /><meshBasicMaterial color={C.sol} fog={false} /></mesh>
  <hemisphereLight args={['#FFC9A0', '#2A2550', 0.7]} />
  <ambientLight intensity={0.15} />
  <directionalLight castShadow position={[-60, 22, -120]} intensity={2.6} color="#FFC48A" shadow-mapSize={[4096, 4096]} shadow-bias={-0.0004}
    shadow-camera-left={-45} shadow-camera-right={45} shadow-camera-top={45} shadow-camera-bottom={-45} shadow-camera-far={300} />
  <directionalLight position={[50, 30, 60]} intensity={0.35} color="#8C8CFF" />
  <Camara s={s} />
  <Oceano s={s} />
  <Mundo s={s} />
</>;

// subtítulos palabra a palabra (arriba), clave en amarillo con pop — tiempos estimados hasta tener la voz
const TXT = 'Esta isla no existía hace 63 años… y casi nadie tiene permiso para pisarla. 1963.';
const CLAVE = ['existía', '63', 'nadie', 'permiso', '1963.'];
const PAL = (() => {const w = TXT.split(' '); let t = 0.3; return w.map(x => {const d = 0.16 + x.replace(/[^\wáéíóúñ]/gi, '').length * 0.045 + (/[….]$/.test(x) ? 0.45 : 0); const o = {w: x, a: t}; t += d; return o;});})();
const Subtitulo: React.FC<{s: number}> = ({s}) => {
  const i = PAL.findLastIndex(p => s >= p.a); if (i < 0) return null;
  const p = PAL[i], k = s - p.a, clave = CLAVE.includes(p.w.replace(/…/, '')) || CLAVE.includes(p.w);
  const pop = interpolate(k, [0, 0.08, 0.18], [0.7, 1.12, 1], cl);
  return <div style={{position: 'absolute', top: 300, width: '100%', textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900,
    fontSize: clave ? 150 : 120, color: clave ? '#FFD23F' : '#FFFFFF', textTransform: 'uppercase', transform: `scale(${pop})`,
    textShadow: '0 8px 0 rgba(0,0,0,.35), 0 0 40px rgba(0,0,0,.45)'}}>{p.w.replace(/…$/, '')}</div>;
};

export const PruebaTres: React.FC = () => {
  const s = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{background: C.horizonte}}>
    <ThreeCanvas width={1080} height={1920} shadows gl={{antialias: true, toneMapping: THREE.ACESFilmicToneMapping}}><Escena s={s} /></ThreeCanvas>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 50%, transparent 60%, rgba(20,8,30,.55) 100%)', pointerEvents: 'none'}} />
    <Subtitulo s={s} />
  </AbsoluteFill>;
};
