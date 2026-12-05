// @ts-nocheck  (tipos JSX de R3F)
// Vídeo 21 — El Ejército Fantasma. ESTILO FIJO DE HISTORIA: «halftone-dossier» (Lemo-Opuscar) aplicado a nuestra escena 3D de Remotion.
// Todo es papel: objetos low-poly 3D con tinta plana, contorno grueso marino (casco invertido en espacio de pantalla, «boil» a 10 fps)
// y sombras hechas de puntos de imprenta (dos tramas con ángulos distintos). Halo de puntos detrás del sujeto, HUD de expediente,
// titulares en slab negra con sombra desregistrada, barra de subtítulo con la clave en amarillo, sellos que golpean con sacudida y
// flash, cortinillas de puntos entre escenas. Las escenas «secretas» se imprimen sobre tinta marino.
import React, {useMemo, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Audio, Img, interpolate, useCurrentFrame, Easing, staticFile, delayRender, continueRender} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import '@fontsource/montserrat/900.css';
import '@fontsource/alfa-slab-one/400.css';
import '@fontsource/bagel-fat-one/400.css';
import '@fontsource/jetbrains-mono/800.css';
import D from './fantasma.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EIO = Easing.bezier(0.65, 0, 0.35, 1);
const BACK = Easing.bezier(0.34, 1.7, 0.64, 1);
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const PAPEL = '#ECE4D1', MARINO = '#1F2342', COBALTO = '#2F4FB8', AMAR = '#FFD23F', ROJO = '#D7362B', OLIVA = '#6E7436', PIEL = '#E8A47E';
const rampa = (s: number, a: number, b: number) => interpolate(s, [a, b], [0, 1], {...cl, easing: EIO});
const pop = (s: number, a: number, d = 0.36) => s <= a ? 0 : interpolate(s, [a, a + d], [0, 1], {...cl, easing: BACK});
const L3 = (a: number[], b: number[], t: number) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};

// ---------- escenas: la imagen cambia 0,15 s antes de cada frase (tapada por la cortinilla de puntos) ----------
const T = (i: number) => F[i].a;
const corte = (i: number) => i === 0 ? -99 : F[i].a - 0.15;
const fin = (i: number) => i + 1 < F.length ? corte(i + 1) : D.total;
const ESC = [0, 1, 2, 3, 4, 4, 6, 7, 7, 7, 10, 11, 12];
const frase = (s: number) => {let i = 0; for (let k = 1; k < F.length; k++) if (s >= corte(k)) i = k; return i;};
const NOCHE = (e: number) => e === 1 || e === 10;
const WIPES: [number, string][] = [[1, MARINO], [2, COBALTO], [3, AMAR], [4, COBALTO], [6, ROJO], [7, MARINO], [11, AMAR], [12, COBALTO]];

// ---------- materiales: tinta plana + trama de puntos en pantalla; contorno en espacio de pantalla ----------
const U = {uStep: {value: 22}, uRes: {value: new THREE.Vector2(W, H)}, uSeed: {value: 0}, uPx: {value: 1}, uLejos: {value: 60},
  uCerca: {value: 9}, uPapel: {value: new THREE.Color(PAPEL)}};
const TRAMA_DECL = `
uniform float uStep; uniform float uSeed; uniform float uPx; uniform float uLejos; uniform vec3 uPapel;
uniform vec3 uInk; uniform vec3 uInkB; uniform float uBase; uniform float uMax; uniform float uGrano;
float hashT(vec2 p) {vec3 p3 = fract(vec3(p.xyx) * 0.1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z);}
float puntoT(vec2 p, float ang, float dens) {
  if (dens <= 0.002) return 0.0;
  float c = cos(ang), s = sin(ang);
  vec2 q = mat2(c, -s, s, c) * p / uStep;
  vec2 f = fract(q) - 0.5; float d = length(f);
  float r = sqrt(min(dens, 1.0)) * 0.74;
  float aa = length(fwidth(q)) * 0.7 + 0.002;
  return 1.0 - smoothstep(r - aa, r + aa, d);
}`;
const TRAMA_MAIN = `
float Lw = dot(outgoingLight, vec3(0.3333)) / max(dot(diffuseColor.rgb, vec3(0.3333)), 0.002);
float dens = (1.0 - smoothstep(0.5, 1.02, Lw)) * uMax;
float vz = 1.0 / gl_FragCoord.w;
float fade = clamp(1.35 - vz / uLejos, 0.3, 1.0);
vec3 col = diffuseColor.rgb;
col = mix(col, uInkB, puntoT(gl_FragCoord.xy, 0.2618, uBase * fade));
col = mix(col, uInk, puntoT(gl_FragCoord.xy + 0.5 * uStep, 0.7854, dens));
float g = hashT(floor(gl_FragCoord.xy / (2.0 * uPx)) + uSeed * 7.0);
col = mix(col, uPapel, step(1.0 - uGrano, g) * 0.6);
gl_FragColor = vec4(col, diffuseColor.a);`;
const cacheM = new Map();
const mT = (c: string, o: any = {}) => {
  const key = c + JSON.stringify(o); if (cacheM.has(key)) return cacheM.get(key);
  const m = new THREE.MeshLambertMaterial({color: c, flatShading: true, vertexColors: !!o.vc, side: o.side ?? THREE.FrontSide});
  const u = {uInk: {value: new THREE.Color(o.ink ?? MARINO)}, uInkB: {value: new THREE.Color(o.inkB ?? COBALTO)}, uBase: {value: o.base ?? 0},
    uMax: {value: o.max ?? 0.62}, uGrano: {value: o.grano ?? 0.035}};
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U, u);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + TRAMA_DECL).replace('#include <opaque_fragment>', TRAMA_MAIN);
  };
  m.customProgramCacheKey = () => 'trama-v1';
  cacheM.set(key, m); return m;
};
const cacheO = new Map();
const mO = (px = 5, c = MARINO) => {
  const key = px + c; if (cacheO.has(key)) return cacheO.get(key);
  const m = new THREE.MeshBasicMaterial({color: c, side: THREE.BackSide});
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, {uRes: U.uRes, uPx: U.uPx, uSeed: U.uSeed, uCerca: U.uCerca, uAncho: {value: px}});
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform vec2 uRes; uniform float uPx; uniform float uSeed; uniform float uCerca; uniform float uAncho;')
      .replace('#include <project_vertex>', `#include <project_vertex>
{
  mat4 mI = mat4(1.0);
  #ifdef USE_INSTANCING
  mI = instanceMatrix;
  #endif
  float esc = length((modelMatrix * mI * vec4(1.0, 0.0, 0.0, 0.0)).xyz);
  vec4 c0 = projectionMatrix * modelViewMatrix * mI * vec4(0.0, 0.0, 0.0, 1.0);
  vec2 dd = (gl_Position.xy / gl_Position.w - c0.xy / c0.w) * uRes;
  vec2 dir = dd / max(length(dd), 0.0001);
  float boil = 1.0 + 0.22 * sin(dot(position, vec3(41.3, 17.9, 29.1)) * 3.0 + uSeed * 2.4);
  float lejos = clamp(uCerca / max(gl_Position.w, 0.001), 0.22, 1.0);
  gl_Position.xy += dir * (2.0 / uRes) * uAncho * uPx * boil * lejos * gl_Position.w;
  if (esc < 0.002) gl_Position = vec4(0.0, 0.0, -2.0, 1.0);
}`);
  };
  m.customProgramCacheKey = () => 'contorno-v1';
  cacheO.set(key, m); return m;
};

// ---------- geometrías ----------
const memo = new Map();
const gm = (k: string, f: () => any) => {if (!memo.has(k)) memo.set(k, f()); return memo.get(k);};
const caja = () => gm('caja', () => new THREE.BoxGeometry(1, 1, 1));
const cajaR = (w: number, h: number, d: number, r = 0.08) => gm(`cr${w},${h},${d},${r}`, () => new RoundedBoxGeometry(w, h, d, 2, r));
const cil = (rt: number, rb: number, h: number, n = 10, ab = false) => gm(`c${rt},${rb},${h},${n},${ab}`, () => new THREE.CylinderGeometry(rt, rb, h, n, 1, ab));
const esf = (r: number, d = 1) => gm(`e${r},${d}`, () => new THREE.IcosahedronGeometry(r, d));
const caps = (r: number, l: number, n = 8) => gm(`k${r},${l},${n}`, () => new THREE.CapsuleGeometry(r, l, 3, n));
const toro = (R: number, t: number, n = 16, arc = Math.PI * 2) => gm(`t${R},${t},${n},${arc}`, () => new THREE.TorusGeometry(R, t, 6, n, arc));
const media = (r: number) => gm(`m${r}`, () => new THREE.SphereGeometry(r, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2));
const estrella = (r: number, h = 0.04) => gm(`s${r},${h}`, () => {
  const sh = new THREE.Shape();
  for (let k = 0; k < 10; k++) {const a = Math.PI / 2 + k * Math.PI / 5, rr = k % 2 ? r * 0.42 : r; k ? sh.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : sh.moveTo(Math.cos(a) * rr, Math.sin(a) * rr);}
  return new THREE.ExtrudeGeometry(sh, {depth: h, bevelEnabled: false});
});
// varias piezas en una sola geometría con color por vértice (para miles de instancias)
const fusion = (parts: any[]) => mergeGeometries(parts.map(([g, c, p, r = [0, 0, 0], sc = [1, 1, 1]]) => {
  const q = g.index ? g.toNonIndexed() : g.clone();
  q.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(...p), new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)), new THREE.Vector3(...sc)));
  const col = new THREE.Color(c), n = q.attributes.position.count, arr = new Float32Array(n * 3);
  for (let k = 0; k < n; k++) {arr[k * 3] = col.r; arr[k * 3 + 1] = col.g; arr[k * 3 + 2] = col.b;}
  q.setAttribute('color', new THREE.BufferAttribute(arr, 3));
  for (const a of Object.keys(q.attributes)) if (!['position', 'normal', 'color'].includes(a)) q.deleteAttribute(a);
  q.clearGroups(); return q;
}));

// ---------- piezas con contorno ----------
const Pz: React.FC<any> = ({g, c = OLIVA, m, p, r, sc, o = 5, oc = MARINO, sombra = true}) => <group position={p} rotation={r} scale={sc}>
  <mesh geometry={g} material={m ?? mT(c)} castShadow={sombra} receiveShadow />
  {o > 0 && <mesh geometry={g} material={mO(o, oc)} />}
</group>;
const Multi: React.FC<any> = ({n, g, m, poner, dep, o = 3, oc = MARINO, sombra = true}) => {
  const ref = useRef<THREE.InstancedMesh>(null), refO = useRef<THREE.InstancedMesh>(null), obj = useMemo(() => new THREE.Object3D(), []);
  useLayoutEffect(() => {
    const a = ref.current; if (!a) return;
    for (let j = 0; j < n; j++) {
      obj.position.set(0, 0, 0); obj.rotation.set(0, 0, 0); obj.scale.set(1, 1, 1); poner(j, obj);
      if (Math.abs(obj.scale.x) < 1e-4) obj.scale.set(1e-4, 1e-4, 1e-4); obj.updateMatrix(); a.setMatrixAt(j, obj.matrix);
    }
    a.instanceMatrix.needsUpdate = true;
    if (refO.current) refO.current.instanceMatrix = a.instanceMatrix;
  }, [dep, n, poner, obj]);
  return <>
    <instancedMesh ref={ref} args={[g, m, n]} castShadow={sombra} receiveShadow frustumCulled={false} />
    {o > 0 && <instancedMesh ref={refO} args={[g, mO(o, oc), n]} frustumCulled={false} />}
  </>;
};
const MV = () => mT('#ffffff', {vc: true});

// ---------- modelos ----------
const P_TANQUE = (c: string, oc = MARINO) => [
  [caps(0.3, 2.1), oc, [0.8, 0.31, 0], [Math.PI / 2, 0, 0]],
  [caps(0.3, 2.1), oc, [-0.8, 0.31, 0], [Math.PI / 2, 0, 0]],
  [cajaR(1.5, 0.5, 2.5, 0.14), c, [0, 0.72, 0]],
  [cil(0.5, 0.58, 0.42, 10), c, [0, 1.17, -0.15]],
  [cil(0.07, 0.09, 1.5, 8), c, [0, 1.2, 0.9], [Math.PI / 2, 0, 0]],
  [cil(0.2, 0.2, 0.08, 8), c, [0.18, 1.42, -0.3]],
];
const P_CAMION = (c: string, oc = MARINO) => [
  [cajaR(1.25, 0.7, 0.95, 0.1), c, [0, 0.98, 0.75]],
  [cajaR(1.1, 0.5, 0.95, 0.1), c, [0, 0.72, 1.6]],
  [cil(0.32, 0.32, 0.2, 10), oc, [0.62, 0.32, 1.55], [0, 0, Math.PI / 2]],
  [cil(0.32, 0.32, 0.2, 10), oc, [-0.62, 0.32, 1.55], [0, 0, Math.PI / 2]],
  [caps(0.28, 1.3), oc, [0.6, 0.3, -0.5], [Math.PI / 2, 0, 0]],
  [caps(0.28, 1.3), oc, [-0.6, 0.3, -0.5], [Math.PI / 2, 0, 0]],
  [cajaR(1.4, 0.45, 1.75, 0.08), c, [0, 0.82, -0.55]],
];
const P_SOLDADO = (c = OLIVA, piel = PIEL, casco = OLIVA, pi = MARINO) => [
  [caja(), pi, [0.075, 0.2, 0], [0, 0, 0], [0.12, 0.4, 0.14]],
  [caja(), pi, [-0.075, 0.2, 0], [0, 0, 0], [0.12, 0.4, 0.14]],
  [cajaR(0.36, 0.4, 0.22, 0.05), c, [0, 0.58, 0]],
  [caja(), c, [0.225, 0.58, 0], [0, 0, 0.1], [0.1, 0.36, 0.11]],
  [caja(), c, [-0.225, 0.58, 0], [0, 0, -0.1], [0.1, 0.36, 0.11]],
  [esf(0.15, 1), piel, [0, 0.92, 0]],
  [media(0.17), casco, [0, 0.95, 0]],
];
const P_ARCHIVADOR = (c = OLIVA) => [
  [cajaR(1.6, 3.0, 1.4, 0.05), c, [0, 1.5, 0]],
  ...[0, 1, 2].flatMap(k => [[cajaR(1.45, 0.82, 0.06, 0.02), c, [0, 2.5 - k * 0.95, 0.72]], [caja(), PAPEL, [0, 2.7 - k * 0.95, 0.76], [0, 0, 0], [0.42, 0.16, 0.02]],
    [cajaR(0.5, 0.08, 0.08, 0.03), MARINO, [0, 2.45 - k * 0.95, 0.78]]]),
];
const GEO = {
  tanque: gm('fT', () => fusion(P_TANQUE(OLIVA))),
  tanqueM: gm('fTM', () => fusion(P_TANQUE(MARINO, MARINO))),
  camion: gm('fC', () => fusion(P_CAMION(OLIVA))),
  soldado: gm('fS', () => fusion(P_SOLDADO())),
  fantasma: gm('fF', () => fusion(P_SOLDADO(PAPEL, PAPEL, PAPEL, PAPEL))),
  arbol: gm('fA', () => fusion([[cil(0.0, 1.1, 2.6, 7), OLIVA, [0, 2.1, 0]], [cil(0.12, 0.16, 0.9, 6), MARINO, [0, 0.45, 0]]])),
  seto: gm('fSe', () => fusion([[esf(0.7, 0), OLIVA, [0, 0.4, 0], [0, 0, 0], [1.5, 0.8, 1]]])),
  archivador: gm('fAr', () => fusion(P_ARCHIVADOR())),
  pontón: gm('fP', () => fusion([[cajaR(2.2, 0.3, 1.1, 0.06), OLIVA, [0, 0.15, 0]]])),
  barca: gm('fB', () => fusion([[cajaR(0.9, 0.35, 2.0, 0.12), OLIVA, [0, 0.17, 0]], ...[-0.5, 0, 0.5].map(z => [esf(0.13, 0), OLIVA, [0, 0.5, z]])])),
};

const Tanque: React.FC<{c?: string}> = ({c = OLIVA}) => <group>
  {P_TANQUE(c).map(([g, col, p, r], j) => <Pz key={j} g={g} c={col} p={p} r={r} />)}
  {[1, -1].map(j => <mesh key={j} geometry={estrella(0.22)} material={mT(PAPEL, {max: 0, grano: 0})} position={[0.755 * j, 0.74, 0.1]} rotation={[0, j * Math.PI / 2, 0]} />)}
  <mesh geometry={estrella(0.26)} material={mT(PAPEL, {max: 0, grano: 0})} position={[0, 0.98, 0.3]} rotation={[-Math.PI / 2, 0, 0]} />
</group>;

const Semioruga: React.FC<{s: number; tA: number}> = ({s, tA}) => <group>
  {P_CAMION(OLIVA).map(([g, col, p, r], j) => <Pz key={j} g={g} c={col} p={p} r={r} />)}
  <Pz g={cajaR(0.6, 0.45, 0.5, 0.06)} c={MARINO} p={[0, 1.27, -0.45]} o={4} />
  <group position={[0, 1.45, -0.3]} rotation={[0.75, 0, 0]}>
    <Pz g={cil(0.62, 0.18, 0.9, 14, true)} m={mT(PAPEL, {side: THREE.DoubleSide})} p={[0, 0.45, 0]} o={5} />
    <Pz g={cil(0.12, 0.12, 0.5, 8)} c={MARINO} p={[0, -0.1, 0]} o={3} />
  </group>
</group>;

const Radio: React.FC<{cinta: number}> = ({cinta}) => <group>
  <Pz g={cajaR(1.3, 0.9, 0.7, 0.07)} c={OLIVA} p={[0, 0.45, 0]} />
  <Pz g={caja()} c={PAPEL} p={[0, 0.5, 0.355]} sc={[1.05, 0.6, 0.02]} o={3} />
  <Pz g={cil(0.2, 0.2, 0.03, 18)} c={MARINO} p={[-0.25, 0.48, 0.375]} r={[Math.PI / 2, 0, 0]} o={3} />
  {[-0.09, 0, 0.09].map(y => <mesh key={y} geometry={caja()} material={mT(PAPEL, {max: 0, grano: 0})} position={[-0.25, 0.48 + y, 0.392]} scale={[0.3, 0.028, 0.01]} />)}
  <Pz g={caja()} c={MARINO} p={[0.24, 0.66, 0.37]} sc={[0.42, 0.13, 0.02]} o={2} />
  <mesh geometry={caja()} material={mT(ROJO, {max: 0, grano: 0})} position={[0.18, 0.66, 0.384]} scale={[0.025, 0.11, 0.01]} />
  <Pz g={cil(0.1, 0.1, 0.06, 12)} c={MARINO} p={[0.24, 0.38, 0.38]} r={[Math.PI / 2, 0, 0]} o={3} />
  <Pz g={cil(0.02, 0.02, 0.8, 6)} c={MARINO} p={[0.5, 1.25, -0.15]} r={[0, 0, -0.15]} o={3} />
  <Pz g={esf(0.07, 1)} c={ROJO} p={[0.56, 1.65, -0.15]} o={3} />
  <Pz g={caps(0.07, 0.42)} c={MARINO} p={[-0.25, 0.99, 0]} r={[0, 0, Math.PI / 2]} o={3} />
</group>;

// personaje (≈1,1 de alto): brazos con pivote en el hombro (bD/bI = abrir hacia fuera, bDx/bIx = hacia delante)
const Tipo: React.FC<any> = ({c = OLIVA, pierna = MARINO, gorro = 'gorra', gc = OLIVA, bD = 0, bI = 0, bDx = 0, bIx = 0, ojos = 1, mirar = 0, boca = null, o = 5, acc = null, accI = null, extra = null}) => <group>
  {[1, -1].map(j => <Pz key={j} g={caja()} c={pierna} p={[0.075 * j, 0.2, 0]} sc={[0.12, 0.4, 0.14]} o={o} />)}
  <Pz g={cajaR(0.36, 0.4, 0.22, 0.05)} c={c} p={[0, 0.58, 0]} o={o} />
  <group position={[0.235, 0.74, 0]} rotation={[bDx, 0, bD]}>
    <Pz g={caja()} c={c} p={[0, -0.16, 0]} sc={[0.1, 0.34, 0.11]} o={o} />
    <Pz g={esf(0.06, 1)} c={PIEL} p={[0, -0.35, 0]} o={o} />
    {acc}
  </group>
  <group position={[-0.235, 0.74, 0]} rotation={[bIx, 0, -bI]}>
    <Pz g={caja()} c={c} p={[0, -0.16, 0]} sc={[0.1, 0.34, 0.11]} o={o} />
    <Pz g={esf(0.06, 1)} c={PIEL} p={[0, -0.35, 0]} o={o} />
    {accI}
  </group>
  {extra}
  <group position={[0, 0.94, 0]} rotation={[0, mirar, 0]}>
    <Pz g={esf(0.17, 2)} m={mT(PIEL, {max: 0.4})} o={o} />
    {[1, -1].map(j => <group key={j} position={[0.065 * j, 0.01, 0.15]} scale={[1, ojos, 1]}>
      <mesh geometry={esf(0.026, 1)} material={mT(MARINO, {max: 0, grano: 0})} scale={[1, 1.35, 0.6]} />
      <mesh geometry={esf(0.011, 0)} material={mT(PAPEL, {max: 0, grano: 0})} position={[0.009, 0.016, 0.016]} />
    </group>)}
    {boca === 'o' && <mesh geometry={cil(0.032, 0.032, 0.02, 10)} material={mT(MARINO, {max: 0})} position={[0, -0.085, 0.155]} rotation={[Math.PI / 2, 0, 0]} />}
    {boca === 'sonrisa' && <mesh geometry={toro(0.05, 0.012, 10, Math.PI)} material={mT(MARINO, {max: 0})} position={[0, -0.06, 0.158]} rotation={[0, 0, Math.PI]} />}
    {gorro === 'casco' && <><Pz g={media(0.19)} c={gc} p={[0, 0.02, 0]} o={o} /><Pz g={cil(0.22, 0.22, 0.02, 14)} c={gc} p={[0, 0.02, 0]} o={o} /></>}
    {gorro === 'gorra' && <Pz g={cajaR(0.3, 0.08, 0.22, 0.03)} c={gc} p={[0.02, 0.15, 0]} r={[0, 0, 0.12]} o={o} />}
    {gorro === 'boina' && <Pz g={cil(0.19, 0.2, 0.06, 14)} c={gc} p={[0.03, 0.15, 0]} r={[0, 0, 0.22]} o={o} />}
  </group>
</group>;
const parpadeo = (s: number, o: number) => ((s + o) % 2.9) < 0.12 ? 0.12 : 1;

const Bici: React.FC<{rueda: number}> = ({rueda}) => <group>
  {[0.48, -0.48].map(z => <Pz key={z} g={toro(0.3, 0.03, 18)} c={MARINO} p={[0, 0.3, z]} r={[0, Math.PI / 2, rueda]} o={3} />)}
  <Pz g={caja()} c={ROJO} p={[0, 0.58, 0.04]} sc={[0.04, 0.04, 0.62]} o={3} />
  <Pz g={caja()} c={ROJO} p={[0, 0.43, 0.2]} r={[0.9, 0, 0]} sc={[0.04, 0.04, 0.5]} o={3} />
  <Pz g={caja()} c={ROJO} p={[0, 0.44, -0.18]} r={[-0.5, 0, 0]} sc={[0.04, 0.04, 0.42]} o={3} />
  <Pz g={caja()} c={MARINO} p={[0, 0.66, -0.2]} sc={[0.1, 0.04, 0.16]} o={3} />
  <Pz g={caja()} c={MARINO} p={[0, 0.8, 0.42]} sc={[0.42, 0.035, 0.035]} o={3} />
  <Pz g={caja()} c={ROJO} p={[0, 0.56, 0.45]} r={[0.25, 0, 0]} sc={[0.035, 0.5, 0.035]} o={3} />
</group>;

const Medalla: React.FC<{giro: number}> = ({giro}) => <group rotation={[0, giro, 0]}>
  <Pz g={cil(1, 1, 0.16, 32)} c={AMAR} r={[Math.PI / 2, 0, 0]} o={6} />
  {[1, -1].map(j => <group key={j} rotation={[0, j > 0 ? 0 : Math.PI, 0]}>
    <Pz g={toro(0.9, 0.06, 32)} c={AMAR} p={[0, 0, 0.08]} o={4} />
    <Pz g={estrella(0.55, 0.06)} c={AMAR} p={[0, 0, 0.08]} o={4} />
  </group>)}
</group>;

const Archivador: React.FC<{abierto?: number; carpeta?: number}> = ({abierto = 0, carpeta = -1}) => <group>
  <Pz g={cajaR(1.6, 3.0, 1.4, 0.05)} c={OLIVA} p={[0, 1.5, 0]} />
  {[0, 1, 2].map(k => <group key={k} position={[0, 2.5 - k * 0.95, 0.7 + (k === 0 ? abierto * 1.15 : 0)]}>
    <Pz g={cajaR(1.45, 0.82, 0.06, 0.02)} c={OLIVA} p={[0, 0, 0.03]} o={4} />
    <Pz g={caja()} c={PAPEL} p={[0, 0.2, 0.07]} sc={[0.42, 0.16, 0.02]} o={3} />
    <Pz g={cajaR(0.5, 0.08, 0.08, 0.03)} c={MARINO} p={[0, -0.05, 0.1]} o={3} />
    {k === 0 && abierto > 0.02 && <group>
      {[[0.7, 0], [-0.7, 0]].map(([x], j) => <Pz key={j} g={caja()} c={OLIVA} p={[x, 0.1, -0.6]} sc={[0.04, 0.6, 1.2]} o={3} />)}
      {Array.from({length: 24}, (_, j) => j === 11 ? null : <Pz key={j} g={caja()} c={j % 4 === 1 ? AMAR : PAPEL} p={[0, 0.22 + (j % 3) * 0.02, -0.1 - j * 0.045]} sc={[1.25, 0.62, 0.03]} o={2} />)}
      {carpeta >= 0 && <group position={[0, 0.22 + carpeta * 2.6, -0.1 - 11 * 0.045]}>
        <Pz g={caja()} c={AMAR} sc={[1.25, 0.62, 0.035]} o={4} />
        <Pz g={caja()} c={ROJO} p={[-0.35, 0.36, 0]} sc={[0.3, 0.12, 0.035]} o={3} />
      </group>}
    </group>}
  </group>)}
</group>;

// ---------- suelo ----------
const Suelo: React.FC<any> = ({c = PAPEL, base = 0.16, inkB = OLIVA, max = 0.6, y = 0, tam = 700}) =>
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, y, 0]} receiveShadow material={mT(c, {base, inkB, max, grano: 0})}><planeGeometry args={[tam, tam]} /></mesh>;
const Arboles: React.FC<{centro?: number[]; r0?: number; r1?: number; n?: number; rect?: number[]; esc?: number}> = ({centro = [0, 0, 0], r0 = 34, r1 = 70, n = 60, rect, esc = 1}) => {
  const poner = useMemo(() => (j, o) => {const a = hash(j, 3) * Math.PI * 2, r = r0 + hash(j, 4) * (r1 - r0);
    if (rect) o.position.set(rect[0] + hash(j, 3) * (rect[1] - rect[0]), 0, rect[2] + hash(j, 4) * (rect[3] - rect[2])); else o.position.set(centro[0] + Math.cos(a) * r, 0, centro[2] + Math.sin(a) * r); const k = (0.8 + hash(j, 5) * 0.7) * esc; o.scale.set(k, k, k);}, [centro, r0, r1, rect, esc]);
  return <Multi n={n} g={GEO.arbol} m={MV()} poner={poner} dep={0} o={3} />;
};

// ---------- cámara (una sola función: la usan la escena 3D y los rótulos 2D) ----------
const camara = (s: number) => {
  const i = frase(s), e = ESC[i];
  let p = [0, 2, 8], l = [0, 0.8, 0], fov = 38;
  if (e === 0) {
    const a = kw(0, 'cientos') - 0.25, b = kw(0, 'nazis') + 0.5, k = rampa(s, a, b);
    p = L3(L3([5.4, 2.4, 7.2], [4.8, 2.2, 6.4], rampa(s, 0, a)), [14, 6.5, 22], k); l = L3([0, 0.6, 0], [0, 2.0, -10], k);
  } else if (e === 1) {
    const k = rampa(s, T(1) - 0.2, fin(1)); p = L3([0, 1.5, 6.5], [0, 6.5, 13], k); l = L3([0, 1.1, -3], [0, 3.0, -14], k); fov = 40;
  } else if (e === 2) {
    p = [0, 0.72, 6.7 - 0.35 * rampa(s, T(2), fin(2))]; l = [0, 0.4, 0]; fov = 30;
  } else if (e === 3) {
    const k1 = rampa(s, kw(3, 'altavoces') - 0.45, kw(3, 'altavoces') + 0.05), k2 = rampa(s, kw(3, 'mensajes') - 0.45, kw(3, 'mensajes') + 0.05), x = -7 + 7 * k1 + 7 * k2;
    p = [x + 0.8, 3.0, 9.4]; l = [x, 0.8, 0]; fov = 36;
  } else if (e === 4) {
    const k = rampa(s, T(5) - 0.3, fin(5)); p = L3([-0.45, 3.7, 14.2], [0.5, 2.7, 9.4], k); l = L3([-0.4, 1.1, -1.2], [0.7, 1.4, -0.3], k);
  } else if (e === 7) {
    fov = 40;
    const A = [[-30, 3.5, 24], [-31, 0.6, 8]], B = [[-32, 26, 50], [-30, 0, 2]], C = [[-26, 62, 24], [-26, 0, -6]], Dd = [[30, 62, 24], [30, 0, -6]], E = [[37, 15, 44], [30, 5, -60]];
    if (i === 7) {const k = rampa(s, T(7) - 0.2, fin(7)); p = L3(A[0], B[0], k); l = L3(A[1], B[1], k);}
    else if (i === 8) {const k0 = rampa(s, T(8) - 0.3, kw(8, 'movieron') + 0.3), k = rampa(s, kw(8, 'mientras') - 0.1, kw(8, 'verdad') + 0.5);
      p = L3(L3(B[0], C[0], k0), Dd[0], k); l = L3(L3(B[1], C[1], k0), Dd[1], k);}
    else {const k = rampa(s, T(9) - 0.2, fin(9) + 0.2); p = L3(Dd[0], E[0], k); l = L3(Dd[1], E[1], k);}
  } else if (e === 11) {
    const k = rampa(s, kw(11, 'casi') - 0.5, kw(11, 'vivo') + 0.2); p = L3([0, 5.4, 8.8 - 0.6 * rampa(s, T(11), kw(11, 'casi'))], [0, 9.5, 17], k); l = L3([0, 5.15, 2], [0, 0.2, -9], k); fov = 36;
  } else if (e === 12) {
    const k = rampa(s, kw(12, 'cajon') - 0.3, D.total); p = L3([2.8, 5.6, 7.6], [8, 10, 27], k); l = L3([0, 2.1, 0.8], [0, 2.4, -7], k); fov = 38;
  }
  return {p, l, fov};
};
const _cam = new THREE.PerspectiveCamera(38, W / H, 0.1, 1200), _v = new THREE.Vector3();
const pantalla = (s: number, pt: number[]) => {
  const c = camara(s); _cam.fov = c.fov; _cam.position.set(c.p[0], c.p[1], c.p[2]); _cam.lookAt(c.l[0], c.l[1], c.l[2]);
  _cam.updateProjectionMatrix(); _cam.updateMatrixWorld(); _v.set(pt[0], pt[1], pt[2]).project(_cam);
  return [(_v.x + 1) / 2 * W, (1 - _v.y) / 2 * H];
};
const Camara: React.FC<{s: number}> = ({s}) => {
  const cam = useMemo(() => new THREE.PerspectiveCamera(38, W / H, 0.1, 1200), []);
  const c = camara(s); cam.fov = c.fov; cam.position.set(c.p[0], c.p[1], c.p[2]); cam.lookAt(c.l[0], c.l[1], c.l[2]); cam.updateProjectionMatrix();
  const set = useThree(st => st.set);
  useLayoutEffect(() => {set({camera: cam});}, [cam, set]);
  return null;
};
const Ajustes: React.FC<{f: number; lejos: number; cerca: number}> = ({f, lejos, cerca}) => {
  const gl = useThree(st => st.gl), v = new THREE.Vector2(); gl.getDrawingBufferSize(v);
  U.uRes.value.copy(v); U.uPx.value = v.y / H; U.uStep.value = 22 * U.uPx.value; U.uSeed.value = Math.floor(f / 3) % 97; U.uLejos.value = lejos; U.uCerca.value = cerca;
  return null;
};
const Luces: React.FC<{obj: number[]; cam: number[]; tam: number}> = ({obj, cam, tam}) => {
  const target = useMemo(() => new THREE.Object3D(), []), ref = useRef<THREE.DirectionalLight>(null);
  target.position.set(obj[0], obj[1], obj[2]); target.updateMatrixWorld();
  useLayoutEffect(() => {if (ref.current) ref.current.target = target;}, [target]);
  // luz principal desde el lado de la cámara (girada a su izquierda): caras visibles claras, sombras de puntos detrás
  const a = Math.atan2(cam[0] - obj[0], cam[2] - obj[2]) - 0.75;
  return <>
    <primitive object={target} />
    <ambientLight intensity={0.55 * Math.PI} />
    <directionalLight ref={ref} castShadow position={[obj[0] + Math.sin(a) * 16, obj[1] + 24, obj[2] + Math.cos(a) * 16]} intensity={0.8 * Math.PI}
      shadow-mapSize={[4096, 4096]} shadow-bias={-0.0006} shadow-normalBias={0.02}
      shadow-camera-left={-tam} shadow-camera-right={tam} shadow-camera-top={tam} shadow-camera-bottom={-tam} shadow-camera-near={1} shadow-camera-far={140} />
  </>;
};

// ---------- etapas 3D ----------
const Etapa0: React.FC<{s: number}> = ({s}) => {
  const tG = kw(0, 'goma'), tC = kw(0, 'cientos'), f = Math.round(s * FPS);
  const jig = s > tG - 0.05 ? Math.exp(-(s - tG) * 3.2) * Math.sin((s - tG) * 22) : 0;
  const filas = useMemo(() => {const r = []; for (let a = -9; a <= 9; a++) for (let b = -12; b <= 3; b++) {if (Math.abs(a) <= 1 && b >= -1 && b <= 1) continue;
    r.push([a * 3.4 + (hash(a, b) - 0.5) * 0.6, b * 4.3 + (hash(b, a) - 0.5) * 0.6, (hash(a + 9, b) - 0.5) * 0.3]);} return r;}, []);
  const poner = useMemo(() => (j, o) => {const [x, z, r] = filas[j]; o.position.set(x, 0, z); o.rotation.set(0, r, 0); o.scale.setScalar(pop(s, tC - 0.1 + Math.hypot(x, z) * 0.035, 0.4));}, [filas, s, tC]);
  return <>
    <Suelo />
    <group scale={[1 + jig * 0.08, 1 - jig * 0.13, 1 + jig * 0.05]} rotation={[0, 0, jig * 0.07]}><Tanque /></group>
    <Multi n={filas.length} g={GEO.tanque} m={MV()} poner={poner} dep={f} o={4} />
    <Arboles r0={46} r1={80} n={70} />
  </>;
};

const Etapa1: React.FC<{s: number}> = ({s}) => {
  const f = Math.round(s * FPS), cols = 44, n = 1100, tF = kw(1, 'fantasma'), tN = kw(1, '1.100');
  const poner = useMemo(() => (j, o) => {const c = j % cols, r = Math.floor(j / cols);
    const a = r < 4 ? T(1) - 0.35 : tF - 0.3 + (r - 4) / 21 * (tN - tF + 0.2);
    o.position.set((c - (cols - 1) / 2) * 0.85 + (hash(j, 1) - 0.5) * 0.05, 0, -r * 1.05); o.scale.setScalar(pop(s, a + hash(j, 2) * 0.12, 0.35));}, [s, tF, tN]);
  return <>
    <Suelo c={MARINO} base={0.12} inkB={COBALTO} max={0} />
    <Multi n={n} g={GEO.fantasma} m={mT('#ffffff', {vc: true, max: 0.75})} poner={poner} dep={f} o={3} />
  </>;
};

const PROPS = [
  {gorro: 'boina', gc: ROJO, c: OLIVA},
  {gorro: 'gorra', gc: OLIVA, c: OLIVA},
  {gorro: 'gorra', gc: OLIVA, c: OLIVA},
];
const Etapa2: React.FC<{s: number}> = ({s}) => {
  const ts = [kw(2, 'pintores'), kw(2, 'disenadores'), kw(2, 'fotografos')];
  return <>{[-0.62, 0, 0.62].map((x, k) => {
    const hop = Math.sin(Math.min(1, Math.max(0, (s - ts[k]) / 0.3)) * Math.PI) * 0.08, sel = s >= ts[k] ? 1 : 0;
    const accP = k === 0 ? <group position={[0, -0.36, 0.06]} rotation={[1.25, 0, 0]}>
      <Pz g={cil(0.013, 0.017, 0.34, 6)} c={MARINO} p={[0, 0.12, 0]} o={2} /><Pz g={cil(0.0, 0.03, 0.08, 6)} c={ROJO} p={[0, 0.32, 0]} r={[Math.PI, 0, 0]} o={2} /></group>
      : k === 1 ? <group position={[0, -0.37, 0.05]} rotation={[1.1, 0, 0]}><Pz g={cil(0.02, 0.02, 0.3, 6)} c={AMAR} p={[0, 0.1, 0]} o={2} /><Pz g={cil(0.0, 0.02, 0.06, 6)} c={MARINO} p={[0, 0.28, 0]} o={2} /></group>
      : null;
    const accI = k === 0 ? <group position={[0, -0.39, 0.06]} rotation={[1.35, 0, 0.3]}>
      <Pz g={cil(0.14, 0.14, 0.02, 12)} c={PAPEL} o={3} />
      {[[0.06, AMAR], [-0.05, ROJO], [0.0, COBALTO]].map(([x2, col], j) => <mesh key={j} geometry={esf(0.03, 0)} material={mT(col, {max: 0})} position={[x2, 0.02, j * 0.05 - 0.05]} />)}
    </group> : null;
    const extra = k === 1 ? <group>
      <Pz g={toro(0.15, 0.016, 14, Math.PI)} c={AMAR} p={[0, 0.79, 0.01]} r={[Math.PI / 2 + 0.25, 0, Math.PI]} o={2} />
      {[0.12, -0.12].map(x2 => <Pz key={x2} g={caja()} c={AMAR} p={[x2, 0.62, 0.12]} sc={[0.04, 0.3, 0.012]} o={2} />)}
    </group> : k === 2 ? <group position={[0, 0.66, 0.2]}>
      <Pz g={cajaR(0.24, 0.15, 0.1, 0.02)} c={MARINO} o={3} />
      <Pz g={cil(0.05, 0.05, 0.08, 12)} c={PAPEL} p={[0, 0, 0.08]} r={[Math.PI / 2, 0, 0]} o={3} />
      <Pz g={esf(0.035 + 0.05 * Math.max(0, 1 - (s - ts[2]) * 3) * (s >= ts[2] ? 1 : 0), 1)} c={PAPEL} p={[0.09, 0.11, 0]} o={2} />
    </group> : null;
    const brazos = k === 0 ? {bDx: -0.75, bD: 0.25, bIx: -1.15, bI: 0.15} : k === 1 ? {bDx: -1.0, bD: 0.12, bIx: 0, bI: 0.1} : {bDx: -1.25, bD: -0.35, bIx: -1.25, bI: -0.35};
    return <group key={k} position={[x, hop, 0]} scale={[1, 1 + Math.sin(s * 3 + k) * 0.012, 1]} rotation={[0, (k - 1) * -0.12, 0]}>
      <Tipo {...PROPS[k]} {...brazos} ojos={parpadeo(s, k * 1.3)} boca={sel ? 'sonrisa' : null} acc={accP} accI={accI} extra={extra} />
    </group>;
  })}</>;
};

const Etapa3: React.FC<{s: number}> = ({s}) => {
  const tH = kw(3, 'hinchables'), tA = kw(3, 'altavoces'), tM = kw(3, 'mensajes');
  const inf = s < tH - 0.45 ? 0.06 : interpolate(s, [tH - 0.45, tH + 0.25, tH + 0.5, tH + 0.7], [0.06, 1.12, 0.95, 1], {...cl, easing: EIO});
  return <>
    {[-7, 0, 7].map(x => <Pz key={x} g={cil(1.9, 1.9, 0.35, 28)} c={PAPEL} p={[x, 0.175, 0]} o={5} />)}
    <group position={[-7, 0.35, 0]} rotation={[0, -0.55, 0]} scale={[1 + (1 - inf) * 0.2, Math.max(0.05, inf), 1 + (1 - inf) * 0.1]}><Tanque /></group>
    <group position={[0, 0.35, 0]} rotation={[0, -0.75, 0]} scale={0.8}><Semioruga s={s} tA={tA} /></group>
    <group position={[7, 0.35, 0]} rotation={[0, -0.35, 0]} scale={1.25}><Radio cinta={1.5 * rampa(s, tM - 0.1, tM + 1.4)} /></group>
  </>;
};

const rotY = (x: number, z: number, a: number) => [x * Math.cos(a) + z * Math.sin(a), -x * Math.sin(a) + z * Math.cos(a)];
const T4 = [0.8, 0, 0.5], A4 = -0.9;
const S4 = [[-1.25, 1.0], [1.25, 1.0], [-1.25, -1.0], [1.25, -1.0]].map(([x, z]) => {const [rx, rz] = rotY(x, z, A4); return [T4[0] + rx, T4[2] + rz];});
const Etapa4: React.FC<{s: number}> = ({s}) => {
  const tL = kw(4, 'levantar'), tM = kw(4, 'manos'), tF = kw(5, 'fuertes'), tV = kw(4, 'vieron');
  const lift = rampa(s, tL - 0.25, tL + 0.6), sorpresa = s > tM - 0.1, llega = rampa(s, T(4) - 0.3, tV + 0.2), flex = rampa(s, tF - 0.5, tF + 0.1);
  const setos = useMemo(() => Array.from({length: 40}, (_, j) => [(j - 20) * 1.3 + hash(j) * 0.4, -4.7 - hash(j, 1) * 0.4]), []);
  const ponSeto = useMemo(() => (j, o) => {const [x, z] = setos[j]; o.position.set(x, 0, z); o.rotation.set(0, hash(j, 2) * 3, 0); const k = 0.55 + hash(j, 3) * 0.35; o.scale.set(k, k, k);}, [setos]);
  return <>
    <Suelo />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, -3.0]} receiveShadow material={mT(PAPEL, {max: 0.6})}><planeGeometry args={[80, 2.0]} /></mesh>
    <Multi n={setos.length} g={GEO.seto} m={MV()} poner={ponSeto} dep={0} o={3} />
    <Arboles rect={[-36, 30, -50, -22]} n={44} esc={0.7} />
    <group position={[T4[0], 1.08 * lift, T4[2]]} rotation={[0, A4, Math.sin(s * 3) * 0.02 * lift]}><Tanque /></group>
    {S4.map(([x, z], k) => {
      const arr = lift * 2.95, uno = k === 1 ? flex : 0;
      return <group key={k} position={[x, 0, z]} rotation={[0, -0.25, 0]}>
        <Tipo gorro="casco" bD={k === 1 ? arr * (1 - uno) + 2.25 * uno : arr} bI={arr} ojos={parpadeo(s, k * 0.7)} boca={k === 1 && uno > 0.5 ? 'sonrisa' : null} mirar={k === 1 ? -0.35 * uno : 0} />
      </group>;
    })}
    {[0, 1].map(k => {
      const x = -11 + (k ? 9.0 : 8.5) * llega, rueda = -x / 0.3;
      return <group key={k} position={[x, 0, -2.85 - k * 0.5]} rotation={[0, Math.PI / 2, 0]}>
        <Bici rueda={rueda} />
        <group position={[0, 0.28, -0.12]}><Tipo c={COBALTO} gorro="boina" gc={MARINO} bDx={-1.15} bIx={-1.15} ojos={sorpresa ? 1.55 : parpadeo(s, k)} boca={sorpresa ? 'o' : null} mirar={-0.9 * rampa(s, tV - 0.3, tV + 0.3)} /></group>
      </group>;
    })}
  </>;
};

const Etapa7: React.FC<{s: number}> = ({s}) => {
  const f = Math.round(s * FPS), t6 = kw(7, '600'), tMo = kw(8, 'movieron'), tAl = kw(8, 'alli'), tCr = kw(8, 'cruzaba'), tS = kw(9, 'salvaron'), tV = kw(9, 'vidas');
  const señ = useMemo(() => Array.from({length: 600}, (_, j) => {const c = j % 24, r = Math.floor(j / 24); return [-64 + c * 2.5 + (hash(j) - 0.5) * 0.5, 6.5 + r * 3.6 + (hash(j, 1) - 0.5) * 0.5, r % 3 === 2 ? 1 : 0];}), []);
  const ponTanque = useMemo(() => (j, o) => {const [x, z, t] = señ[j]; o.position.set(x, 0, z); o.rotation.set(0, Math.PI + (hash(j, 2) - 0.5) * 0.2, 0); o.scale.setScalar(t ? 0 : pop(s, t6 - 0.3 + (z - 6.5) * 0.012 + hash(j, 3) * 0.15, 0.35));}, [señ, s, t6]);
  const ponCamion = useMemo(() => (j, o) => {const [x, z, t] = señ[j]; o.position.set(x, 0, z); o.rotation.set(0, Math.PI + (hash(j, 2) - 0.5) * 0.2, 0); o.scale.setScalar(t ? pop(s, t6 - 0.3 + (z - 6.5) * 0.012 + hash(j, 3) * 0.15, 0.35) : 0);}, [señ, s, t6]);
  const mueve = rampa(s, tMo - 0.1, tAl + 0.9);
  const ale = useMemo(() => Array.from({length: 80}, (_, j) => [-50 + (j % 20) * 5.2 + hash(j, 4) * 1.5, -10 - Math.floor(j / 20) * 4.5 - hash(j, 5) * 1.5]), []);
  const ponAle = useMemo(() => (j, o) => {const [x0, z] = ale[j], x = x0 - 36 * Math.min(1, Math.max(0, mueve * 1.3 - hash(j, 6) * 0.3));
    o.position.set(x, 0, z); o.rotation.set(0, mueve > 0.02 && mueve < 0.98 ? -Math.PI / 2 : 0, 0); o.scale.setScalar(1);}, [ale, mueve]);
  const cruza = rampa(s, tCr - 0.3, F[9].b);
  const ponPonton = useMemo(() => (j, o) => {o.position.set(32, 0.02, 4.3 - j * 1.08); o.scale.setScalar(pop(s, tCr - 0.4 + j * 0.06, 0.3));}, [s, tCr]);
  const ponBarca = useMemo(() => (j, o) => {const z = 6 - cruza * 13 - (j % 4) * 1.5; o.position.set(25 + Math.floor(j / 4) * 2.2, 0.02, Math.max(-6, z)); o.scale.setScalar(pop(s, tCr - 0.3 + j * 0.05, 0.3));}, [s, tCr, cruza]);
  const ponReal = useMemo(() => (j, o) => {const c = j % 6, r = Math.floor(j / 6), z = 8 + r * 3.6 - cruza * 26; o.position.set(28.5 + c * 1.9, 0, z < -4.5 ? z - 3 : z > 4.5 ? z : 99); o.scale.setScalar(z > 4.5 || z < -4.5 ? 1 : 0);}, [cruza]);
  const ponTropa = useMemo(() => (j, o) => {const c = j % 36, r = Math.floor(j / 36), x = 19.5 + c * 0.85 + (r % 2) * 0.42, z = -8.5 - r * 1.25; o.position.set(x, 0, z); o.rotation.set(0, 0, 0); o.scale.setScalar(1.5 * pop(s, tS - 0.3 + (r / 25) * (tV - tS + 0.2) + hash(j, 10) * 0.12, 0.3));}, [s, tS, tV]);
  const flecha = (k: number, x0: number, z0: number, x1: number, z1: number, col: string) => {
    if (k <= 0.01) return null; const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz) * k, a = Math.atan2(dx, dz);
    return <group position={[x0, 0.06, z0]} rotation={[0, a, 0]}>
      <Pz g={caja()} c={col} p={[0, 0, L / 2]} sc={[0.9, 0.05, L]} o={5} sombra={false} m={mT(col, {max: 0})} />
      <Pz g={cil(0, 1.6, 0.05, 3)} c={col} p={[0, 0, L + 0.6]} r={[0, 0, 0]} o={5} sombra={false} m={mT(col, {max: 0})} />
    </group>;
  };
  return <>
    <Suelo />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.015, 0]} receiveShadow material={mT(COBALTO, {base: 0.2, inkB: PAPEL, max: 0})}><planeGeometry args={[400, 9]} /></mesh>
    <Multi n={600} g={GEO.tanque} m={MV()} poner={ponTanque} dep={f} o={3} />
    <Multi n={600} g={GEO.camion} m={MV()} poner={ponCamion} dep={f} o={3} />
    <Multi n={80} g={GEO.tanqueM} m={MV()} poner={ponAle} dep={f} o={3} oc={PAPEL} />
    <Multi n={9} g={GEO.pontón} m={MV()} poner={ponPonton} dep={f} o={3} />
    <Multi n={16} g={GEO.barca} m={MV()} poner={ponBarca} dep={f} o={3} />
    <Multi n={36} g={GEO.tanque} m={MV()} poner={ponReal} dep={f} o={3} />
    <Multi n={900} g={GEO.soldado} m={MV()} poner={ponTropa} dep={f} o={2} />
    {flecha(rampa(s, tMo, tAl + 0.6), 40, -16, -26, -16, ROJO)}
    {flecha(rampa(s, tCr - 0.2, tCr + 0.9), 36, 14, 36, -14, AMAR)}
    <Arboles centro={[0, 0, 0]} r0={70} r1={130} n={120} />
  </>;
};

const Etapa11: React.FC<{s: number}> = ({s}) => {
  const f = Math.round(s * FPS), tC = kw(11, 'casi'), tV = kw(11, 'vivo'), cols = 44;
  const quedan = useMemo(() => new Set([20, 23, 66, 108, 113, 200, 245]), []);
  const poner = useMemo(() => (j, o) => {const c = j % cols, r = Math.floor(j / cols); o.position.set((c - (cols - 1) / 2) * 0.85, 0, -2 - r * 1.05);
    const fuera = quedan.has(j) ? 0 : rampa(s, tC - 0.1 + hash(j, 11) * (tV - tC + 0.2), tC + 0.05 + hash(j, 11) * (tV - tC + 0.2)); o.scale.setScalar(1 - fuera);}, [s, tC, tV, quedan]);
  return <>
    <Suelo />
    <group position={[0, 5.35 + Math.sin(s * 1.6) * 0.06, 2]} scale={0.78}><Medalla giro={Math.sin(s * 0.9) * 0.3} /></group>
    <Multi n={1100} g={GEO.soldado} m={MV()} poner={poner} dep={f} o={3} />
  </>;
};

const Etapa12: React.FC<{s: number}> = ({s}) => {
  const tG = kw(12, 'guardados'), tCj = kw(12, 'cajon');
  const baja = 1 - rampa(s, T(12) - 0.1, tG - 0.1), cierra = rampa(s, tG, tCj + 0.1);
  const poner = useMemo(() => (j, o) => {const c = j % 9, r = Math.floor(j / 9); const x = (c - 4) * 1.75, z = -3.2 - r * 3.6; o.position.set(x, 0, r === 0 && c === 4 ? 99 : z); }, []);
  const lados = useMemo(() => (j, o) => {const k = j % 2 ? 1 : -1, n = Math.floor(j / 2); o.position.set(k * (1.75 + n * 1.75), 0, 0);}, []);
  return <>
    <Suelo base={0.1} inkB={COBALTO} />
    <Archivador abierto={1 - cierra} carpeta={baja} />
    <Multi n={8} g={GEO.archivador} m={MV()} poner={lados} dep={0} o={4} />
    <Multi n={72} g={GEO.archivador} m={MV()} poner={poner} dep={0} o={3} />
  </>;
};

const Escena: React.FC<{s: number}> = ({s}) => {
  const i = frase(s), e = ESC[i], c = camara(s), f = Math.round(s * FPS);
  const tam = e === 7 ? 48 : e === 0 ? 40 : e === 1 || e === 11 ? 30 : 16;
  return <>
    <Ajustes f={f} lejos={e === 7 ? 140 : e === 0 ? 70 : 50} cerca={e === 7 ? 30 : e === 2 ? 7 : 9} />
    <Camara s={s} />
    <Luces obj={c.l} cam={c.p} tam={tam} />
    {e === 0 && <Etapa0 s={s} />}
    {e === 1 && <Etapa1 s={s} />}
    {e === 2 && <Etapa2 s={s} />}
    {e === 3 && <Etapa3 s={s} />}
    {e === 4 && <Etapa4 s={s} />}
    {e === 7 && <Etapa7 s={s} />}
    {e === 11 && <Etapa11 s={s} />}
    {e === 12 && <Etapa12 s={s} />}
  </>;
};

// ---------- 2D: trama de puntos, textos, sellos, HUD ----------
const Puntos: React.FC<{dens: (x: number, y: number) => number; color: string; paso?: number; ang?: number}> = ({dens, color, paso = 24, ang = 15}) => {
  const c = Math.cos(ang * Math.PI / 180), sn = Math.sin(ang * Math.PI / 180), R = Math.hypot(W, H) / 2 + paso, out = [];
  for (let u = -R; u <= R; u += paso) for (let v = -R; v <= R; v += paso) {
    const x = W / 2 + u * c - v * sn, y = H / 2 + u * sn + v * c;
    if (x < -paso || x > W + paso || y < -paso || y > H + paso) continue;
    const d = dens(x, y); if (d <= 0.02) continue;
    out.push(<circle key={out.length} cx={x.toFixed(1)} cy={y.toFixed(1)} r={(Math.sqrt(Math.min(1, d)) * 0.72 * paso).toFixed(2)} />);
  }
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}><g fill={color}>{out}</g></svg>;
};
const radial = (cx: number, cy: number, r: number, max = 0.5) => (x: number, y: number) => Math.pow(Math.max(0, 1 - Math.hypot(x - cx, y - cy) / r), 0.75) * max;
const borde = (d0: number, max = 0.6) => (x: number, y: number) => Math.max(0, 1 - Math.min(x, y, W - x, H - y) / d0) * max;

const Titular: React.FC<any> = ({s, t, at, hasta = 999, x = 64, y = 300, size = 120, color = MARINO, sombra = COBALTO, font = 'Alfa Slab One', align = 'left'}) => {
  if (s < at - 0.001 || s > hasta) return null;
  const out = Math.min(1, Math.max(0, (hasta - s) / 0.15));
  let n = 0;
  return <div style={{position: 'absolute', left: align === 'center' ? 0 : x, width: align === 'center' ? W : undefined, top: y, textAlign: align, fontFamily: font, fontSize: size, lineHeight: 1.02, color, whiteSpace: 'pre', transform: `scale(${out})`, transformOrigin: 'left top'}}>
    {t.split('\n').map((ln, li) => <div key={li}>{[...ln].map((ch, k) => {
      const a = at + (n++) * 0.03, p = pop(s, a, 0.3), sq = 1 + Math.exp(-(s - a) * 14) * Math.sin((s - a) * 30) * 0.12 * (s > a ? 1 : 0);
      return <span key={k} style={{display: 'inline-block', opacity: s < a ? 0 : 1, transform: `translateY(${(1 - Math.min(1, p)) * -70}px) scale(${1 / sq}, ${sq})`, transformOrigin: '50% 100%',
        textShadow: `8px 8px 0 ${sombra}`}}>{ch === ' ' ? ' ' : ch}</span>;
    })}</div>)}
  </div>;
};
const Cifra: React.FC<any> = ({s, t, at, hasta = 999, x = 64, y = 300, size = 230, fill = AMAR, puntos = 'rgba(31,35,66,.28)', align = 'left', rot = 0}) => {
  if (s < at - 0.001 || s > hasta) return null;
  const p = pop(s, at, 0.38), out = Math.min(1, Math.max(0, (hasta - s) / 0.15)), sq = 1 + Math.exp(-(s - at) * 10) * Math.sin((s - at) * 24) * 0.1;
  return <div style={{position: 'absolute', left: align === 'center' ? 0 : x, width: align === 'center' ? W : undefined, top: y, textAlign: align, transform: `rotate(${rot}deg) scale(${p * out / sq}, ${p * out * sq})`, transformOrigin: align === 'center' ? '50% 70%' : '20% 70%'}}>
    <span style={{fontFamily: 'Bagel Fat One', fontSize: size, lineHeight: 1, whiteSpace: 'pre', color: 'transparent', WebkitTextStroke: `9px ${MARINO}`, paintOrder: 'stroke fill',
      background: `radial-gradient(circle, ${puntos} 34%, transparent 37%) 0 0 / 16px 16px, ${fill}`, WebkitBackgroundClip: 'text', backgroundClip: 'text',
      filter: `drop-shadow(10px 10px 0 ${COBALTO})`}}>{t}</span>
  </div>;
};
const Etiqueta: React.FC<any> = ({s, t, at, hasta = 999, x, y, fondo = MARINO, color = PAPEL, size = 40}) => {
  if (s < at - 0.001 || s > hasta) return null;
  const p = pop(s, at, 0.3);
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -100%) scale(${p})`, transformOrigin: '50% 100%', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
    <div style={{background: fondo, color, fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, padding: '10px 26px', borderRadius: 14, boxShadow: `7px 7px 0 ${COBALTO}`, whiteSpace: 'nowrap', letterSpacing: 1}}>{t}</div>
    <div style={{width: 6, height: 46, background: fondo}} />
  </div>;
};

// sellos: golpe de ~0,09 s de 2,6× a 1×, rebote amortiguado; sacudida y flash en el mismo fotograma
const SELLOS = [
  {t: 'ENGAÑADOS', at: kw(0, 'nazis'), x: 560, y: 610, rot: -9, size: 96, e: 0},
  {t: 'SECRETO', at: kw(1, 'secreto'), x: 770, y: 730, rot: 8, size: 90, e: 1},
  {t: 'FALSO', at: kw(3, 'falsos'), x: 620, y: 640, rot: -10, size: 110, e: 3},
  {t: 'CLASIFICADO', at: kw(10, 'secreto'), x: 540, y: 780, rot: -8, size: 92, e: 10},
  {t: 'ARCHIVADO', at: kw(12, 'cajon'), x: 560, y: 640, rot: 7, size: 92, e: 12},
];
const Sello: React.FC<any> = ({s, t, at, x, y, rot, size, color = ROJO}) => {
  if (s < at) return null;
  const k = s - at, sc = k < 0.09 ? interpolate(k, [0, 0.09], [2.6, 1], {...cl, easing: Easing.in(Easing.quad)}) : 1 + Math.exp(-(k - 0.09) * 12) * Math.sin((k - 0.09) * 40) * 0.05;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${sc})`, opacity: 0.93, filter: 'url(#tinta)'}}>
    <div style={{border: `11px solid ${color}`, borderRadius: 30, padding: 8}}>
      <div style={{border: `5px solid ${color}`, borderRadius: 18, padding: '4px 34px', fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, color, letterSpacing: 5, lineHeight: 1.1, whiteSpace: 'nowrap'}}>{t}</div>
    </div>
  </div>;
};
const FLASHES = () => [...SELLOS.map(x => [x.at, 0.45]), [kw(2, 'pintores'), 0.5], [kw(2, 'disenadores'), 0.5], [kw(2, 'fotografos'), 0.5], [kw(9, 'vidas'), 0.3], [kw(11, 'medalla'), 0.3]];
const sacudida = (s: number) => {
  let a = 0; for (const x of SELLOS) {const k = s - x.at; if (k >= 0.06 && k < 0.5) a += 22 * Math.pow(1 - (k - 0.06) / 0.44, 2);}
  const tL = kw(4, 'levantar'); if (s > tL + 0.4 && s < tL + 0.8) a += 6 * (1 - (s - tL - 0.4) / 0.4);
  const f = Math.round(s * FPS); return [(hash(f, 1) - 0.5) * 2 * a, (hash(f, 2) - 0.5) * 2 * a];
};

// barra de subtítulo: píldora marino con sombra cobalto, palabras al pronunciarse, clave en amarillo
const CLAVES = F.map(f => f.clave.split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && nz(w).startsWith(c));
// trozos de subtítulo: primero se corta tras la puntuación; cada tramo se reparte en trozos parejos (≤4 palabras, ≤21 letras)
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {
    const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 4), Math.ceil(largo / 21)), por = Math.ceil(t.length / n);
    for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));
  }
  // ningún trozo termina en artículo o preposición: pasa al siguiente si cabe
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|hacia)$/i, largo = t => t.map(j => f.words[j].w).join(' ').length;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 5 && largo([r[k][r[k].length - 1], ...r[k + 1]]) <= 24) r[k + 1].unshift(r[k].pop());
  // un trozo de una sola palabra corta se une al anterior si cabe
  for (let k = r.length - 1; k > 0; k--) {
    const une = [...r[k - 1], ...r[k]], txt = une.map(j => f.words[j].w).join(' ');
    if (r[k].length === 1 && f.words[r[k][0]].w.length <= 4 && une.length <= 4 && txt.length <= 22 && !/[.:;…?!»]$/.test(f.words[r[k - 1][r[k - 1].length - 1]].w)) {r.splice(k - 1, 2, une);}
  }
  return r;
});
const Barra: React.FC<{s: number; noche: boolean}> = ({s, noche}) => {
  let i = -1; for (let k = 0; k < F.length; k++) if (s >= F[k].words[0].a - 0.12 || k === 0) i = k;
  const fr = F[i], tr = TROZOS[i];
  let c = 0; for (let k = 0; k < tr.length; k++) if (s >= fr.words[tr[k][0]].a - 0.04) c = k;
  const ultimo = fr.words[fr.words.length - 1];
  if (i < F.length - 1 && s > ultimo.b + 0.8) return null;
  const a0 = fr.words[tr[c][0]].a - 0.04, p = pop(s, a0, 0.22);
  return <div style={{position: 'absolute', top: 1340, left: 0, width: W, display: 'flex', justifyContent: 'center'}}>
    <div style={{background: MARINO, borderRadius: 999, padding: '20px 44px 24px', boxShadow: `10px 10px 0 ${COBALTO}`, outline: noche ? `4px solid ${PAPEL}` : 'none',
      transform: `scale(${Math.max(0.001, p)})`, maxWidth: 1000, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 62, lineHeight: 1.1, letterSpacing: 0.5}}>
      {tr[c].map((j, k) => {const w = fr.words[j], v = s >= w.a - 0.04, q = pop(s, w.a - 0.04, 0.22), sig = tr[c][k + 1] !== undefined && s >= fr.words[tr[c][k + 1]].a - 0.04;
        return <span key={j} style={{display: v ? 'inline-block' : 'none', marginRight: sig ? 18 : 0, color: esClave(i, w.w) ? AMAR : PAPEL,
          transform: `scale(${0.6 + 0.4 * q})`, textTransform: 'uppercase'}}>{w.w.replace(/[«»]/g, '')}</span>;})}
    </div>
  </div>;
};

const CAPS = ['PRUEBA Nº 1', 'LA UNIDAD', 'LOS ARTISTAS', 'EL ARSENAL', 'LOS TESTIGOS', 'LOS TESTIGOS', 'OPERACIONES', 'EL RIN', 'EL RIN', 'BALANCE', 'EL SECRETO', 'HOMENAJE', 'ARCHIVO'];
const FECHAS = ['1944', '1944', '1944', '1944', '1944', '1944', '1944-45', 'MAR 1945', 'MAR 1945', '1945', '1945-96', '2024', 'HOY'];
const HUD: React.FC<{s: number; noche: boolean}> = ({s, noche}) => {
  const i = frase(s), ink = noche ? PAPEL : MARINO, rec = Math.floor(s * 2) % 2 === 0;
  return <>
    <div style={{position: 'absolute', left: 56, top: 168, fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 30, color: ink, letterSpacing: 1}}>EXPEDIENTE Nº 23-HQ-ST</div>
    <div style={{position: 'absolute', left: 56, top: 214, background: noche ? PAPEL : MARINO, color: noche ? MARINO : PAPEL, fontFamily: 'Montserrat', fontWeight: 900, fontSize: 30,
      padding: '6px 18px', borderRadius: 10}}>CAP. {i + 1} · <span style={{color: noche ? ROJO : AMAR}}>{CAPS[i]}</span></div>
    <div style={{position: 'absolute', right: 56, top: 172, border: `5px solid ${ink}`, borderRadius: 14, padding: '6px 18px', display: 'flex', alignItems: 'center', gap: 14,
      fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 32, color: ink}}>
      <div style={{width: 22, height: 22, borderRadius: 11, background: ROJO, opacity: rec ? 1 : 0.25}} />{FECHAS[i]}
    </div>
  </>;
};

// cortinilla de puntos: rejilla gruesa que crece hasta tapar y se encoge (retraso en diagonal); el cambio ocurre tapado
const Cortinilla: React.FC<{s: number}> = ({s}) => {
  const w = WIPES.find(([i]) => Math.abs(s - corte(i)) < 0.36); if (!w) return null;
  const t0 = corte(w[0]), paso = 120, out = [];
  for (let y = paso / 2; y < H + paso; y += paso) for (let x = paso / 2; x < W + paso; x += paso) {
    const tc = t0 + ((x / W + y / H) / 2 - 0.5) * 0.16, f = Math.min(1, Math.max(0, (0.27 - Math.abs(s - tc)) / 0.1));
    if (f > 0) out.push(<circle key={out.length} cx={x} cy={y} r={f * paso * 0.75} />);
  }
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}><g fill={w[1]}>{out}</g></svg>;
};
const Grano: React.FC<{f: number}> = ({f}) => {
  const k = Math.floor(f / 2), out = [];
  for (let j = 0; j < 380; j++) {const ink = j < 70; out.push(<circle key={j} cx={hash(j, k) * W} cy={hash(k, j + 7) * H} r={ink ? 1.1 + hash(j, k + 3) : 1.3 + hash(j, k + 5) * 1.4} fill={ink ? MARINO : PAPEL} opacity={ink ? 0.5 : 0.8} />);}
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>{out}</svg>;
};

// ---------- 2D por escena ----------
const Regla: React.FC<{s: number}> = ({s}) => {
  const [, y0] = pantalla(s, [0, 0, 0]), [, y1] = pantalla(s, [0, 1.28, 0]), out = [];
  for (let k = 0; k <= 10; k++) {const y = y0 + (y1 - y0) * k / 10, big = k % 2 === 0;
    out.push(<div key={k} style={{position: 'absolute', left: 120, right: 120, top: y, height: big ? 5 : 3, background: MARINO, opacity: big ? 0.55 : 0.3}} />);
    if (big) [34, W - 110].forEach((x, j) => out.push(<div key={k + 'n' + j} style={{position: 'absolute', left: x, top: y - 22, fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 34, color: MARINO, opacity: 0.75}}>{k * 20}</div>));}
  return <>{out}</>;
};
const Placas: React.FC<{s: number}> = ({s}) => {
  const ts = [kw(2, 'pintores'), kw(2, 'disenadores'), kw(2, 'fotografos')], n = ['PINTOR', 'DISEÑADOR', 'FOTÓGRAFO'];
  return <>{[-0.62, 0, 0.62].map((x, k) => {const [px, py] = pantalla(s, [x, 0, 0.1]); const p = pop(s, ts[k], 0.3); if (p <= 0) return null;
    return <div key={k} style={{position: 'absolute', left: px, top: py + 26, transform: `translate(-50%, 0) rotate(${(k - 1) * 2}deg) scale(${p})`, background: MARINO, borderRadius: 12, padding: '8px 16px',
      boxShadow: `6px 6px 0 ${COBALTO}`, textAlign: 'center'}}>
      <div style={{fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 20, color: PAPEL}}>Nº 23-{String(k * 37 + 104).padStart(4, '0')}</div>
      <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 36, color: AMAR}}>{n[k]}</div>
    </div>;})}</>;
};
const Numeros: React.FC<{s: number}> = ({s}) => <>{[-7, 0, 7].map((x, k) => {
  const [px, py] = pantalla(s, [x - 1.1, 2.2, -1.6]); if (px < -400 || px > W + 400) return null;
  return <div key={k} style={{position: 'absolute', left: px, top: py, transform: 'translate(-50%, -50%)', fontFamily: 'Bagel Fat One', fontSize: 560, lineHeight: 1, color: 'transparent',
    WebkitTextStroke: `10px ${MARINO}`, background: `radial-gradient(circle, ${COBALTO} 36%, transparent 39%) 0 0 / 22px 22px, ${PAPEL}`, WebkitBackgroundClip: 'text', backgroundClip: 'text', opacity: 0.9}}>{k + 1}</div>;
})}</>;
const Bocadillo: React.FC<{s: number}> = ({s}) => {
  const at = kw(5, 'americanos') - 0.2; if (s < at) return null;
  const p = pop(s, at, 0.35), [hx, hy] = pantalla(s, [S4[1][0], 1.15, S4[1][1]]);
  return <div style={{position: 'absolute', left: 90, top: hy - 470, width: 900, transform: `scale(${p})`, transformOrigin: `${hx - 90}px 420px`}}>
    <div style={{background: PAPEL, border: `8px solid ${MARINO}`, borderRadius: 46, padding: '26px 36px', boxShadow: `12px 12px 0 ${COBALTO}`, fontFamily: 'Bagel Fat One', fontSize: 70, lineHeight: 1.05, color: MARINO, textAlign: 'center'}}>
      «LOS AMERICANOS SON <span style={{color: ROJO}}>MUY FUERTES</span>»
    </div>
    <svg width={140} height={120} style={{position: 'absolute', left: Math.min(760, Math.max(60, hx - 90 - 40)), top: 'calc(100% - 10px)'}}>
      <path d="M10 0 L110 0 L40 110 Z" fill={PAPEL} stroke={MARINO} strokeWidth={8} strokeLinejoin="round" /><rect x={14} y={-6} width={92} height={12} fill={PAPEL} />
    </svg>
  </div>;
};
const Estallido: React.FC<{s: number}> = ({s}) => {
  const at = kw(4, 'manos') - 0.05, hasta = fin(4) + 0.05; if (s < at || s > T(5) + 0.4) return null;
  const p = pop(s, at, 0.3), [x, y] = pantalla(s, [-2.4, 2.1, -3.1]), pts = [];
  for (let k = 0; k < 24; k++) {const a = k / 24 * Math.PI * 2, r = k % 2 ? 70 : 125; pts.push(`${Math.cos(a) * r},${Math.sin(a) * r}`);}
  return <svg width={320} height={320} style={{position: 'absolute', left: x - 160, top: y - 210, transform: `scale(${p}) rotate(${Math.sin(s * 10) * 4}deg)`}} viewBox="-160 -160 320 320">
    <polygon points={pts.join(' ')} fill={AMAR} stroke={MARINO} strokeWidth={8} strokeLinejoin="round" />
    <text x={0} y={30} textAnchor="middle" fontFamily="Bagel Fat One" fontSize={96} fill={MARINO}>?!</text>
  </svg>;
};
const Tablero: React.FC<{s: number}> = ({s}) => {
  const t20 = kw(6, '20') - 0.25, tU = kw(6, 'ultimo') - 0.1, tR = kw(6, 'rin');
  const z = 1 + 0.75 * rampa(s, tR - 0.15, tR + 0.3), cx = 540, cy = 880;
  const cards = Array.from({length: 20}, (_, j) => {const c = j % 4, r = Math.floor(j / 4); return [105 + c * 232 + (hash(j) - 0.5) * 20, 470 + r * 165 + (hash(j, 1) - 0.5) * 24, (hash(j, 2) - 0.5) * 9];});
  const hilo = rampa(s, t20 + 0.2, t20 + 1.6), len = 19 * 290, river = rampa(s, tR - 0.2, tR + 0.6);
  return <div style={{position: 'absolute', inset: 0, transform: `scale(${z})`, transformOrigin: `${cx}px ${cy}px`}}>
    <div style={{position: 'absolute', left: 60, top: 400, width: 960, height: 880, background: COBALTO, borderRadius: 18, boxShadow: `12px 12px 0 ${MARINO}`}} />
    <Puntos dens={(x, y) => x > 60 && x < 1020 && y > 400 && y < 1280 ? 0.35 : 0} color={MARINO} paso={22} ang={30} />
    {cards.map(([x, y, r], j) => {const p = pop(s, t20 + j * 0.045, 0.3); if (p <= 0) return null;
      return <div key={j} style={{position: 'absolute', left: x, top: y, width: 182, height: 130, background: PAPEL, border: `5px solid ${MARINO}`, borderRadius: 8, transform: `rotate(${r}deg) scale(${p})`,
        fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 26, color: MARINO, padding: '26px 14px 0', boxSizing: 'border-box'}}>
        Nº {String(j + 1).padStart(2, '0')}<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 22, color: ROJO, marginTop: 6}}>ENGAÑO ✓</div>
        <div style={{position: 'absolute', left: 76, top: -14, width: 26, height: 26, borderRadius: 13, background: ROJO, border: `4px solid ${MARINO}`}} />
      </div>;})}
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <polyline points={cards.map(([x, y]) => `${x + 88},${y - 1}`).join(' ')} fill="none" stroke={ROJO} strokeWidth={5} strokeDasharray={len} strokeDashoffset={len * (1 - hilo)} />
    </svg>
    {s >= tU && <div style={{position: 'absolute', left: 150, top: 700 + (1 - pop(s, tU, 0.4)) * 900, width: 780, height: 380, background: PAPEL, border: `8px solid ${MARINO}`, borderRadius: 14,
      transform: 'rotate(-3deg)', boxShadow: `14px 14px 0 ${MARINO}`, overflow: 'hidden'}}>
      <div style={{background: MARINO, color: PAPEL, fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 34, padding: '12px 26px'}}>OPERACIÓN VIERSEN · LA ÚLTIMA</div>
      <div style={{fontFamily: 'Alfa Slab One', fontSize: 130, color: MARINO, padding: '6px 26px 0', textShadow: `7px 7px 0 ${COBALTO}`}}>RIN</div>
      <div style={{fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 38, color: ROJO, padding: '0 30px'}}>MARZO 1945</div>
      <svg width={780} height={380} style={{position: 'absolute', left: 0, top: 0}}>
        <path d="M430 340 C 500 250, 560 330, 610 230 S 700 150, 760 70" fill="none" stroke={COBALTO} strokeWidth={34} strokeLinecap="round" strokeDasharray={700} strokeDashoffset={700 * (1 - river)} />
      </svg>
      <div style={{position: 'absolute', left: 370, top: -2, width: 34, height: 34, borderRadius: 17, background: ROJO, border: `5px solid ${MARINO}`}} />
    </div>}
  </div>;
};
const Informe: React.FC<{s: number}> = ({s}) => {
  const tC = kw(10, 'contarlo'), t50 = kw(10, '50');
  const lineas = ['UNIDAD: 23.º CUARTEL GENERAL', '  DE TROPAS ESPECIALES', 'EFECTIVOS: 1.100 HOMBRES', 'MATERIAL: TANQUES HINCHABLES,', '  ALTAVOCES Y RADIO FALSA', 'OPERACIONES: MÁS DE 20', 'ÚLTIMA: VIERSEN (RIN), 1945', 'VIDAS: 15.000 - 30.000'];
  const año = Math.round(interpolate(s, [t50 - 0.25, t50 + 0.8], [1945, 1996], cl));
  return <>
    <div style={{position: 'absolute', left: 95, top: 330, width: 890, height: 900, background: PAPEL, borderRadius: 10, transform: 'rotate(-2deg)', boxShadow: `16px 16px 0 ${COBALTO}`, overflow: 'hidden'}}>
      <div style={{background: MARINO, color: PAPEL, fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 36, padding: '18px 34px', letterSpacing: 2}}>INFORME · <span style={{color: ROJO}}>ALTO SECRETO</span></div>
      {lineas.map((ln, j) => {const k = rampa(s, tC - 0.6 + j * 0.11, tC - 0.6 + j * 0.11 + 0.14);
        return <div key={j} style={{position: 'relative', fontFamily: 'JetBrains Mono', fontWeight: 800, fontSize: 34, color: MARINO, padding: '0 34px', marginTop: j ? 26 : 40, whiteSpace: 'pre'}}>
          {ln}<div style={{position: 'absolute', left: 26, top: -4, height: 50, width: 820, background: MARINO, transform: `scaleX(${k})`, transformOrigin: 'left'}} /></div>;})}
    </div>
    <Cifra s={s} t={String(año)} at={t50 - 0.25} x={0} y={1010} size={190} align="center" />
  </>;
};

// halo de puntos detrás del sujeto, por escena
const Fondo: React.FC<{s: number; e: number}> = ({s, e}) => {
  const pulso = 1 + Math.sin(s * Math.PI * 2 * 104 / 60) * 0.006;
  const H0 = {0: [540, 640, 620, COBALTO, 0.5], 1: [540, 520, 640, COBALTO, 0.3], 2: [540, 860, 700, COBALTO, 0.45], 4: [520, 560, 580, COBALTO, 0.5],
    7: [540, 470, 620, COBALTO, 0.5], 11: [540, 760, 560, COBALTO, 0.55], 12: [540, 600, 640, COBALTO, 0.5]}[e];
  let halo = null;
  if (e === 3) {const [x] = pantalla(s, [Math.round((camara(s).l[0]) / 7) * 7, 0, 0]); halo = <Puntos dens={radial(x, 900, 560 * pulso, 0.5)} color={COBALTO} />;}
  else if (H0) {const k = e === 7 && frase(s) === 9 ? 1 + 0.4 * rampa(s, kw(9, 'vidas') - 0.4, kw(9, 'vidas') + 0.4) : 1;
    halo = <Puntos dens={radial(H0[0], H0[1], H0[2] * pulso * k, H0[4])} color={e === 7 && frase(s) === 9 ? AMAR : H0[3]} />;}
  return <>
    {halo}
    {NOCHE(e) && <Puntos dens={borde(170, 0.36)} color={COBALTO} paso={24} ang={45} />}
    {e === 11 && <Puntos dens={radial(540, 470, 520 * pulso, 0.4)} color={AMAR} paso={20} ang={60} />}
    {e === 2 && <Regla s={s} />}
    {e === 3 && <Numeros s={s} />}
  </>;
};
// ondas de sonido del altavoz (cómic): arcos que salen de la boca de la bocina
const Ondas: React.FC<{s: number}> = ({s}) => {
  const tA = kw(3, 'altavoces'); if (s < tA - 0.05 || s > kw(3, 'mensajes') - 0.25) return null;
  const [x, y] = pantalla(s, [-0.17, 2.04, 0.18]), dir = -2.6;
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    {[0, 1, 2, 3].map(k => {
      const e = s - tA - k * 0.16; if (e < 0) return null;
      const f = (e / 0.8) % 1, r = 60 + f * 200, op = f < 0.12 ? f / 0.12 : f > 0.7 ? (1 - f) / 0.3 : 1, P = (a: number) => [x + Math.cos(a) * r, y + Math.sin(a) * r];
      const [x0, y0] = P(dir - 0.6), [x1, y1] = P(dir + 0.6), d = `M ${x0} ${y0} A ${r} ${r} 0 0 1 ${x1} ${y1}`;
      return <g key={k} opacity={op}><path d={d} stroke={MARINO} strokeWidth={34} fill="none" strokeLinecap="round" /><path d={d} stroke={AMAR} strokeWidth={18} fill="none" strokeLinecap="round" /></g>;
    })}
  </svg>;
};
// mensaje en morse que sale de la antena de la radio
const MORSE = '·—·· —·—— ·—· ·· —·— ·—·';
const Morse: React.FC<{s: number}> = ({s}) => {
  const tM = kw(3, 'mensajes'); if (s < tM - 0.05) return null;
  const [x, y] = pantalla(s, [7.72, 2.41, 0.06]), dir = Math.PI - 0.15, ux = Math.cos(dir), uy = Math.sin(dir), nx = -uy, ny = ux, out = [];
  [...MORSE].forEach((c, k) => {
    if (c === ' ') return;
    const e = s - tM - k * 0.13; if (e < 0) return;
    const d = 50 + e * 520, w = Math.sin(e * 8 + k) * 12, px = x + ux * d + nx * w, py = y + uy * d + ny * w, op = d > 820 ? 0 : d > 620 ? (820 - d) / 200 : 1, q = Math.min(1, e / 0.1);
    out.push(c === '·' ? <circle key={k} cx={px} cy={py} r={14 * q} fill={MARINO} stroke={PAPEL} strokeWidth={6} opacity={op} />
      : <rect key={k} x={px - 28 * q} y={py - 11 * q} width={56 * q} height={22 * q} rx={11 * q} fill={MARINO} stroke={PAPEL} strokeWidth={6} opacity={op} transform={`rotate(${dir * 180 / Math.PI} ${px} ${py})`} />);
  });
  const pul = (s * 3) % 1;
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    {[1, -1].map(j => [0, 1].map(k => {const r = 30 + k * 24 + pul * 8, a0 = (j > 0 ? 0 : Math.PI) - 0.6, a1 = a0 + 1.2, P = (a: number) => [x + Math.cos(a) * r, y + Math.sin(a) * r], [x0, y0] = P(a0), [x1, y1] = P(a1);
      return <path key={`${j}${k}`} d={`M ${x0} ${y0} A ${r} ${r} 0 0 1 ${x1} ${y1}`} stroke={ROJO} strokeWidth={7} fill="none" strokeLinecap="round" opacity={1 - pul * 0.5} />;}))}
    {out}
  </svg>;
};

const Textos: React.FC<{s: number; e: number}> = ({s, e}) => {
  const i = frase(s), Z = (k: number) => fin(k) - 0.02;
  return <>
    {e === 0 && <>
      <Titular s={s} t={'PRUEBA\nNº 1'} at={-1} hasta={kw(0, '42') - 0.12} y={300} size={124} />
      <Cifra s={s} t="42 KG" at={kw(0, '42')} hasta={kw(0, 'cientos') - 0.1} x={60} y={300} size={210} />
      <Titular s={s} t="DE GOMA" at={kw(0, 'goma')} hasta={kw(0, 'cientos') - 0.1} y={540} size={130} />
      <Titular s={s} t={'CIENTOS\nCOMO ÉL'} at={kw(0, 'cientos')} hasta={kw(0, 'nazis') - 0.12} y={300} size={116} />
    </>}
    {e === 1 && <>
      <Cifra s={s} t="1944" at={T(1) - 0.1} hasta={kw(1, 'fantasma') - 0.1} x={0} y={300} size={220} fill={PAPEL} align="center" />
      <Titular s={s} t={'EJÉRCITO\nFANTASMA'} at={kw(1, 'fantasma') - 0.1} hasta={Z(1)} y={300} size={124} color={PAPEL} />
      <Cifra s={s} t="1.100" at={kw(1, '1.100') - 0.05} hasta={Z(1)} x={0} y={1000} size={230} align="center" />
    </>}
    {e === 2 && <><Titular s={s} t="ARTISTAS" at={kw(2, 'artistas') - 0.05} hasta={Z(2)} y={330} size={140} align="center" /><Placas s={s} /></>}
    {e === 3 && <>
      <Titular s={s} t="HINCHABLES" at={kw(3, 'hinchables') - 0.1} hasta={kw(3, 'altavoces') - 0.3} y={320} size={118} align="center" />
      <Titular s={s} t="ALTAVOCES" at={kw(3, 'altavoces') - 0.1} hasta={kw(3, 'mensajes') - 0.3} y={320} size={118} align="center" />
      <Titular s={s} t="RADIO FALSA" at={kw(3, 'mensajes') - 0.1} hasta={Z(3)} y={320} size={118} align="center" />
      <Ondas s={s} />
      <Morse s={s} />
    </>}
    {e === 4 && <>
      <Titular s={s} t={'2 TESTIGOS'} at={kw(4, 'franceses') - 0.1} hasta={kw(4, 'levantar') - 0.2} y={330} size={112} />
      <Estallido s={s} />
      {i === 5 && <Bocadillo s={s} />}
    </>}
    {e === 6 && <><Tablero s={s} /><Cifra s={s} t="+20" at={kw(6, '20') - 0.1} hasta={kw(6, 'ultimo') - 0.15} x={0} y={560} size={330} align="center" rot={-6} /></>}
    {e === 7 && <>
      {i === 7 && <Cifra s={s} t="600" at={kw(7, '600') - 0.05} hasta={Z(7)} x={0} y={300} size={260} align="center" />}
      {i === 7 && <Titular s={s} t={'2 DIVISIONES\nDE GOMA'} at={kw(7, 'divisiones') - 0.1} hasta={Z(7)} y={1010} size={100} align="center" color={PAPEL} sombra={MARINO} />}
      {i === 8 && <Titular s={s} t={'POR OTRO\nSITIO'} at={kw(8, 'otro') - 0.1} hasta={Z(8)} y={300} size={120} align="center" />}
      {i === 8 && (() => {const [x2, y2] = pantalla(s, [-26, 3, -20]), [x3, y3] = pantalla(s, [34, 3, 2]);
        return <>
          <Etiqueta s={s} t="ALEMANES" at={kw(8, 'alemanes') - 0.1} hasta={kw(8, 'mientras')} x={x2} y={y2} fondo={ROJO} />
          <Etiqueta s={s} t="CRUCE REAL" at={kw(8, 'verdad') - 0.1} x={x3} y={y3} fondo={AMAR} color={MARINO} />
        </>;})()}
      {i === 9 && <>
        <Cifra s={s} t="15.000" at={kw(9, '15.000') - 0.05} x={0} y={290} size={190} align="center" />
        <Cifra s={s} t="30.000" at={kw(9, '30.000') - 0.05} x={0} y={500} size={190} align="center" />
        <Titular s={s} t="VIDAS" at={kw(9, 'vidas') - 0.05} y={1040} size={150} align="center" />
      </>}
    </>}
    {e === 10 && <Informe s={s} />}
    {e === 11 && <>
      <Cifra s={s} t="2024" at={T(11) - 0.1} hasta={kw(11, 'medalla') - 0.1} x={0} y={290} size={200} align="center" />
      <Titular s={s} t={'MEDALLA\nDE ORO'} at={kw(11, 'medalla') - 0.1} hasta={kw(11, 'casi') - 0.1} y={300} size={124} align="center" />
      <Cifra s={s} t={'7 DE 1.100'} at={kw(11, 'vivo') - 0.05} hasta={Z(11)} x={0} y={300} size={150} align="center" />
    </>}
    {SELLOS.filter(x => x.e === e).map((x, k) => <Sello key={k} s={s} {...x} />)}
  </>;
};

const useFuentes = () => {
  const [h] = useState(() => delayRender('fuentes'));
  useLayoutEffect(() => {
    Promise.all(['900 60px Montserrat', '100px "Alfa Slab One"', '100px "Bagel Fat One"', '800 30px "JetBrains Mono"'].map(f => document.fonts.load(f, 'ÁÉÍÓÚÑáéíóúñ¿?«»º0123456789')))
      .then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
};

const Filtros = () => <svg width={0} height={0} style={{position: 'absolute'}}><defs>
  <filter id="tinta" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves={2} seed={4} result="r" />
    <feDisplacementMap in="SourceGraphic" in2="r" scale={7} result="d" />
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={1} seed={9} result="g" />
    <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -6 4.1" result="m" />
    <feComposite in="d" in2="m" operator="in" />
  </filter>
</defs></svg>;

const Pagina: React.FC<{s: number; portada?: boolean}> = ({s, portada = false}) => {
  const e = ESC[frase(s)], noche = NOCHE(e), [dx, dy] = portada ? [0, 0] : sacudida(s), f = Math.round(s * FPS);
  const fl = portada ? 0 : FLASHES().reduce((a, [t, m]) => Math.max(a, s >= t && s < t + 0.25 ? m * (1 - (s - t) / 0.25) : 0), 0);
  return <AbsoluteFill style={{background: noche ? MARINO : PAPEL, overflow: 'hidden'}}>
    <Filtros />
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px)`}}>
      <Fondo s={s} e={e} />
      {e !== 6 && e !== 10 && <ThreeCanvas width={W} height={H} shadows flat gl={{antialias: true, alpha: true}}><Escena s={s} /></ThreeCanvas>}
      {!portada && <Textos s={s} e={e} />}
    </AbsoluteFill>
    {!portada && <HUD s={s} noche={noche} />}
    {!portada && <Barra s={s} noche={noche} />}
    {fl > 0 && <AbsoluteFill style={{background: '#FFFFFF', opacity: fl}} />}
    {!portada && <Cortinilla s={s} />}
    <Grano f={f} />
    <Img src={staticFile('fantasma/papel.jpg')} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, mixBlendMode: 'multiply'}} />
  </AbsoluteFill>;
};

export const FantasmaTres: React.FC<{audio?: boolean}> = ({audio = true}) => {
  useFuentes();
  const s = useCurrentFrame() / FPS;
  return <>
    <Pagina s={s} />
    {audio && D.audio && <Audio src={staticFile(D.audio)} />}
  </>;
};

// portada: el tanque de goma como «prueba nº 1», con titular de 2 líneas y sello
export const FantasmaPortada: React.FC = () => {
  useFuentes();
  const s = 1.2;
  return <AbsoluteFill>
    <Pagina s={s} portada />
    <div style={{position: 'absolute', left: 0, top: 230, width: W, textAlign: 'center', fontFamily: 'Alfa Slab One', lineHeight: 1.0}}>
      <div style={{fontSize: 132, color: MARINO, textShadow: `9px 9px 0 ${COBALTO}`}}>TANQUES</div>
      <div style={{fontSize: 150, color: MARINO, textShadow: `9px 9px 0 ${COBALTO}`}}>DE <span style={{color: AMAR, WebkitTextStroke: `6px ${MARINO}`, paintOrder: 'stroke fill'}}>GOMA</span></div>
    </div>
    <Sello s={9} t="CONTRA LOS NAZIS" at={0} x={540} y={1330} rot={-6} size={78} />
    <Img src={staticFile('fantasma/papel.jpg')} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, mixBlendMode: 'multiply'}} />
  </AbsoluteFill>;
};
