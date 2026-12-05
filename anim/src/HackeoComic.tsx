// @ts-nocheck
// Vídeo 23 — El primer hackeo (1903). Estilo elegido por él: «comic-history» (Lemo-Opuscar) en lienzo 2D de Remotion.
// Toda la película es una página de cómic sobre una mesa: una viñeta por frase y la cámara viaja entre viñetas (desliz, caída,
// látigo, alejamiento final). Muñecos de cartulina con remaches de latón (cabezas grandes, poses «a dos» = 12 por segundo),
// mapa impreso (Natural Earth, dominio público) con ondas de costa, retícula, nombres en versalitas grabadas y escala;
// cada cambio es una acción de papel (cortar por la línea de puntos, sellar, pegar, rasgar). Bocadillos solo para lo que dicen.
import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Audio, Img, continueRender, delayRender, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import '@fontsource/im-fell-english-sc/400.css';
import '@fontsource/im-fell-english/400.css';
import '@fontsource/im-fell-english/400-italic.css';
import '@fontsource/old-standard-tt/400.css';
import '@fontsource/old-standard-tt/700.css';
import '@fontsource/lilita-one/400.css';
import D from './hackeo.json';
import MJ from './hackeo_mapa.json';

const FPS = 30, W = 1080, H = 1920;
const F = D.frases;
const PAL = {paper: '#F1E8D2', ink: '#2B2219', A: '#6E93D6', A2: '#3E5C96', B: '#5D6672', B2: '#363C45', sea: '#A6CCD3', red: '#C8463A', brass: '#D9B158',
  cap: '#F5E9C4', table: '#7B6A57', sand: '#D8C49A', sage: '#A9B58E', brick: '#B5654A', ochre: '#CFA64A', cream: '#FBF4E2', skin: '#F2C7A2', amar: '#FFD23F'};
const SC = (px: number) => `${px}px "IM Fell English SC"`, ROM = (px: number, it = false) => `${it ? 'italic ' : ''}${px}px "IM Fell English"`;
const NUM = (px: number, w = 700) => `${w} ${px}px "Old Standard TT"`, SHOUT = (px: number) => `${px}px "Lilita One"`;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const EIO = Easing.bezier(0.65, 0, 0.35, 1), BACK = Easing.bezier(0.34, 1.7, 0.64, 1);
const rampa = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], {...cl, easing: EIO});
const pop = (t: number, a: number, d = 0.36) => t <= a ? 0 : interpolate(t, [a, a + d], [0, 1], {...cl, easing: BACK});
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const hash = (a: number, b = 0) => {const x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x);};
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a;
const kwN = (i: number, w: string, n: number) => F[i].words.filter(p => nz(p.w).includes(nz(w)))[n]?.a ?? F[i].a;
const T = (i: number) => F[i].a;
const corte = (i: number) => i === 0 ? -99 : F[i].a - 0.15;
const fin = (i: number) => i + 1 < F.length ? corte(i + 1) : D.total;
const frase = (t: number) => {let i = 0; for (let k = 1; k < F.length; k++) if (t >= corte(k)) i = k; return i;};
const dos = (t: number) => Math.floor(t * 12) / 12; // muñecos «a dos»

// ---------- papel ----------
const rr = (c, x, y, w, h, r) => {c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath();};
// pieza de cartulina: sombra pequeña, canto crema y una línea de tinta muy fina por fuera
const carta = (c, path, fill, o: any = {}) => {
  const {sombra = 4, edge = 9, linea = true} = o;
  if (sombra) {c.save(); c.translate(sombra * 0.75, sombra); c.beginPath(); path(c); c.fillStyle = `rgba(43,34,25,${o.sa ?? 0.28})`; c.fill(); c.restore();}
  c.beginPath(); path(c); c.lineJoin = 'round'; c.lineCap = 'round';
  if (linea) {c.lineWidth = edge + 2.5; c.strokeStyle = 'rgba(43,34,25,0.55)'; c.stroke();}
  c.lineWidth = edge; c.strokeStyle = PAL.cream; c.stroke();
  c.fillStyle = fill; c.fill();
};
const texto = (c, s: string, x: number, y: number, font: string, fill = PAL.ink, align = 'center', track = 0) => {
  c.save(); c.font = font; c.fillStyle = fill; c.textAlign = align; c.textBaseline = 'middle'; try {c.letterSpacing = `${track}px`;} catch (e) {} c.fillText(s, x, y); c.restore();
};
const ancho = (c, s: string, font: string, track = 0) => {c.save(); c.font = font; try {c.letterSpacing = `${track}px`;} catch (e) {} const w = c.measureText(s).width; c.restore(); return w;};
// golpe de papel: cae desde arriba (sombra grande) y se aplasta con rebote
const golpe = (t: number, at: number) => {const k = t - at; if (k < 0) return null; const d = 0.13;
  return k < d ? {sc: lerp(1.28, 1, k / d), sh: lerp(38, 4, k / d)} : {sc: 1 + Math.exp(-(k - d) * 14) * Math.sin((k - d) * 38) * 0.035, sh: 4};};
const tira = (c, lineas: string[], x: number, y: number, t: number, at: number, o: any = {}) => {
  const g = golpe(t, at); if (!g) return;
  const {font = SC(60), fill = PAL.cap, color = PAL.ink, rot = 0, pad = 30, track = 3, lh = 1.15} = o;
  const px = parseFloat(font.match(/(\d+)px/)[1]), w = Math.max(...lineas.map(l => ancho(c, l, font, track))) + pad * 2, h = lineas.length * px * lh + pad * 1.3;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(g.sc, g.sc);
  carta(c, k => rr(k, -w / 2, -h / 2, w, h, 6), fill, {sombra: g.sh, sa: g.sh > 6 ? 0.22 : 0.28});
  c.save(); c.setLineDash([10, 8]); c.lineWidth = 2; c.strokeStyle = 'rgba(43,34,25,0.35)'; c.beginPath(); rr(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 4); c.stroke(); c.restore();
  lineas.forEach((l, j) => texto(c, l, 0, -h / 2 + pad * 0.65 + px * lh * (j + 0.5), font, color, 'center', track));
  c.restore();
};
const etiquetaAño = (c, s: string, t: number, at = -9, x = 60, y = 140) => {
  const g = golpe(t, at); if (!g) return;
  const w = ancho(c, s, NUM(70), 1) + 56;
  c.save(); c.translate(x + w / 2, y + 55); c.rotate(-0.02); c.scale(g.sc, g.sc);
  carta(c, k => rr(k, -w / 2, -55, w, 110, 4), PAL.cream, {sombra: g.sh});
  texto(c, s, 0, -8, NUM(70), PAL.ink, 'center', 1);
  c.fillStyle = PAL.ink; c.fillRect(-w / 2 + 22, 34, w - 44, 4);
  c.restore();
};
const sello = (c, s: string, x: number, y: number, rot: number, size: number, t: number, at: number) => {
  const k = t - at; if (k < 0) return;
  const sc = k < 0.09 ? lerp(2.5, 1, k / 0.09) : 1 + Math.exp(-(k - 0.09) * 12) * Math.sin((k - 0.09) * 40) * 0.05;
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); c.globalAlpha = 0.9;
  const w = ancho(c, s, NUM(size), 6) + 70, h = size * 1.5;
  c.lineWidth = 11; c.strokeStyle = PAL.red; c.beginPath(); rr(c, -w / 2, -h / 2, w, h, 18); c.stroke();
  c.lineWidth = 4; c.beginPath(); rr(c, -w / 2 + 15, -h / 2 + 15, w - 30, h - 30, 10); c.stroke();
  texto(c, s, 0, 4, NUM(size), PAL.red, 'center', 6);
  c.globalCompositeOperation = 'destination-out';
  for (let j = 0; j < 90; j++) {c.beginPath(); c.arc((hash(j, 3) - 0.5) * w, (hash(j, 4) - 0.5) * h, 1.5 + hash(j, 5) * 3.5, 0, 7); c.fillStyle = 'rgba(0,0,0,0.6)'; c.fill();}
  c.restore();
};
// bocadillo de papel (dentado si grita), con la cola hasta la boca
const bocadillo = (c, lineas: string[], x: number, y: number, tx: number, ty: number, t: number, at: number, o: any = {}) => {
  const p = pop(t, at, 0.32); if (p <= 0) return;
  const {size = 70, grito = false, hasta = 999} = o; if (t > hasta) return;
  const font = SHOUT(size), w = Math.max(...lineas.map(l => ancho(c, l, font, 1))) + 110, h = lineas.length * size * 1.08 + 90;
  const dx = tx - x, dy = ty - y, L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
  c.save(); c.translate(x, y); c.scale(p, p);
  const forma = k => {
    if (grito) {const n = 22; for (let j = 0; j <= n; j++) {const a = j / n * Math.PI * 2, r = j % 2 ? 0.86 : 1.06 + hash(j, 9) * 0.06; const px = Math.cos(a) * w / 2 * r * 1.08, py = Math.sin(a) * h / 2 * r * 1.12; j ? k.lineTo(px, py) : k.moveTo(px, py);} k.closePath();}
    else k.ellipse(0, 0, w / 2 * 1.06, h / 2 * 1.08, 0, 0, Math.PI * 2);
    const bx = ux * w * 0.3, by = uy * h * 0.4, nx = -uy, ny = ux;
    k.moveTo(bx + nx * 38, by + ny * 38); k.lineTo(dx - ux * 40, dy - uy * 40); k.lineTo(bx - nx * 38, by - ny * 38);
  };
  carta(c, forma, PAL.cream, {sombra: 6});
  lineas.forEach((l, j) => texto(c, l, 0, (j - (lineas.length - 1) / 2) * size * 1.08 + 4, font, PAL.ink, 'center', 1));
  c.restore();
};
const nubes = (c, x: number, y: number, t: number) => {[0, 1].forEach(j => {const ph = (t * 2.2 + j * 0.5) % 1, s = 0.6 + ph * 0.7;
  c.save(); c.translate(x + (j ? 70 : -70) + (j ? 1 : -1) * ph * 40, y - ph * 70); c.scale(s, s); c.globalAlpha = 1 - ph * 0.6;
  carta(c, k => {k.arc(-22, 0, 24, 0, 7); k.moveTo(22, 0); k.arc(10, -14, 26, 0, 7); k.moveTo(40, 0); k.arc(26, 8, 22, 0, 7);}, PAL.cream, {sombra: 3, edge: 6});
  c.restore();});};

// ---------- muñecos de cartulina ----------
const MASK = {coat: PAL.B, pants: PAL.B2, hat: 'copa', hatC: '#22252B', pelo: '#2B2219', bigote: '#2B2219', capa: true, mano: '#FFFFFF', lazo: PAL.red};
const MARC = {coat: PAL.A, pants: PAL.A2, pelo: '#3A2A1E', bigote: '#3A2A1E', mano: PAL.skin, lazo: PAL.ink};
const FLEM = {coat: PAL.sage, pants: '#5B5A4E', calvo: '#C9C2B5', bigote: '#C9C2B5', mano: PAL.skin, lazo: PAL.ink, gafas: true};
const JEFE = {coat: PAL.brick, pants: '#4A3A30', hat: 'bombin', hatC: '#3A2A1E', patillas: '#6B4A30', mano: PAL.skin, lazo: PAL.ink};
const remache = (c, x: number, y: number) => {c.beginPath(); c.arc(x, y, 9, 0, 7); c.fillStyle = PAL.brass; c.fill(); c.lineWidth = 2; c.strokeStyle = 'rgba(43,34,25,0.6)'; c.stroke(); c.beginPath(); c.arc(x, y, 3, 0, 7); c.fillStyle = PAL.ink; c.fill();};
const brazo = (c, lado: number, a1: number, a2: number, b, prop) => {
  c.save(); c.translate(lado * 80, -382); c.rotate(-lado * a1);
  carta(c, k => rr(k, -21, -20, 42, 132, 20), b.coat);
  remache(c, 0, 0);
  c.translate(0, 112); c.rotate(-lado * a2);
  carta(c, k => rr(k, -19, -18, 38, 118, 18), b.coat);
  carta(c, k => rr(k, -20, 84, 40, 16, 4), PAL.cream, {sombra: 0, edge: 4});
  remache(c, 0, 0);
  c.translate(0, 108);
  if (prop) {c.save(); c.scale(lado, 1); prop(c); c.restore();}
  carta(c, k => k.arc(0, 0, 27, 0, 7), b.mano);
  c.restore();
};
const pierna = (c, lado: number, a: number, b) => {
  c.save(); c.translate(lado * 36, -205); c.rotate(-lado * a);
  carta(c, k => rr(k, -24, -14, 48, 212, 14), b.pants);
  carta(c, k => k.ellipse(lado * 18, 200, 42, 20, 0, 0, 7), PAL.ink, {edge: 6});
  remache(c, 0, 0);
  c.restore();
};
const cara = (c, expr: string, b, t: number) => {
  const ojoY = -8, sorpresa = expr === 'sorpresa', enfado = expr === 'enfado' || expr === 'grito';
  [-1, 1].forEach(j => {
    c.save(); c.translate(j * 32, ojoY);
    c.beginPath(); c.ellipse(0, 0, 13, sorpresa ? 20 : 16, 0, 0, 7); c.fillStyle = PAL.ink; c.fill();
    c.beginPath(); c.arc(4, -6, 4.5, 0, 7); c.fillStyle = '#FFFFFF'; c.fill();
    c.lineWidth = 7; c.lineCap = 'round'; c.strokeStyle = b.calvo ? '#8E877A' : PAL.ink; c.beginPath();
    const by = sorpresa ? -40 : -30;
    if (enfado) {c.moveTo(-18 * j * -1 - 2, by - 8); c.lineTo(16 * j * -1, by + 6);} else if (expr === 'listo' && j > 0) {c.moveTo(-16, by - 10); c.quadraticCurveTo(0, by - 22, 16, by - 8);} else {c.moveTo(-16, by); c.quadraticCurveTo(0, by - 10, 16, by);}
    c.stroke(); c.restore();
  });
  if (b.gafas) {c.lineWidth = 4; c.strokeStyle = PAL.ink; [-1, 1].forEach(j => {c.beginPath(); c.arc(j * 32, ojoY, 24, 0, 7); c.stroke();}); c.beginPath(); c.moveTo(-8, ojoY); c.lineTo(8, ojoY); c.stroke();}
  [-1, 1].forEach(j => {c.beginPath(); c.arc(j * 50, 26, 15, 0, 7); c.fillStyle = 'rgba(214,110,90,0.35)'; c.fill();});
  c.beginPath(); c.arc(0, 18, 14, 0, 7); c.fillStyle = '#E3A985'; c.fill();
  c.lineWidth = 6; c.strokeStyle = PAL.ink; c.lineCap = 'round'; c.beginPath();
  if (expr === 'grito') {c.save(); c.beginPath(); c.ellipse(0, 54, 30, 24, 0, 0, 7); c.fillStyle = PAL.ink; c.fill(); c.beginPath(); c.ellipse(0, 66, 16, 9, 0, 0, 7); c.fillStyle = PAL.red; c.fill(); c.restore();}
  else if (sorpresa) {c.beginPath(); c.ellipse(0, 54, 13, 16, 0, 0, 7); c.fillStyle = PAL.ink; c.fill();}
  else if (enfado) {c.moveTo(-24, 58); c.quadraticCurveTo(0, 42, 24, 58); c.stroke();}
  else if (expr === 'listo') {c.moveTo(-26, 46); c.quadraticCurveTo(6, 66, 30, 38); c.stroke();}
  else {c.moveTo(-22, 46); c.quadraticCurveTo(0, 62, 22, 46); c.stroke();}
  if (b.bigote) {c.save(); c.fillStyle = b.bigote; [-1, 1].forEach(j => {c.beginPath(); c.moveTo(0, 32); c.bezierCurveTo(j * 20, 24, j * 46, 26, j * 54, 40); c.bezierCurveTo(j * 44, 36, j * 26, 46, 0, 40); c.fill();}); c.restore();}
};
const cabeza = (c, b, expr: string, t: number, o: any = {}) => {
  const {pop: hp = 1, sombrero = 0} = o;
  c.save(); c.translate(0, -500); c.scale(hp, hp);
  if (b.capa) {}
  carta(c, k => k.arc(0, 0, 94, 0, 7), PAL.skin);
  if (b.calvo) {c.fillStyle = b.calvo; [-1, 1].forEach(j => {c.beginPath(); c.ellipse(j * 86, -6, 18, 36, 0, 0, 7); c.fill();});}
  if (b.pelo && !b.hat) carta(c, k => {k.moveTo(-96, -6); k.bezierCurveTo(-100, -90, -20, -122, 20, -100); k.bezierCurveTo(70, -112, 104, -60, 96, -6); k.bezierCurveTo(70, -52, 20, -64, -14, -50); k.bezierCurveTo(-50, -52, -80, -40, -96, -6);}, b.pelo, {sombra: 2, edge: 5});
  if (b.patillas) {[-1, 1].forEach(j => carta(c, k => k.ellipse(j * 84, 20, 18, 44, 0, 0, 7), b.patillas, {sombra: 2, edge: 4}));}
  cara(c, expr, b, t);
  if (b.hat) {
    c.save(); c.translate(0, -sombrero); c.rotate(sombrero * 0.004);
    if (b.hat === 'copa') {
      carta(c, k => rr(k, -122, -82, 244, 26, 12), b.hatC);
      carta(c, k => rr(k, -74, -250, 148, 180, 10), b.hatC);
      carta(c, k => rr(k, -74, -112, 148, 26, 2), PAL.red, {sombra: 0, edge: 3});
    } else {
      carta(c, k => {k.ellipse(0, -70, 112, 20, 0, 0, 7);}, b.hatC);
      carta(c, k => {k.arc(0, -78, 80, Math.PI, 0);}, b.hatC);
    }
    c.restore();
  }
  c.restore();
};
// m = {x, y, s, cara, hop, inclina, bD:[a1,a2], bI:[a1,a2], pD, pI(props), pierna:[d,i], sombrero, popCabeza, aplasta, nubes}
const muneco = (c, b, m, t: number) => {
  const {x, y, s = 1, mira = 1, hop = 0, inclina = 0, expr = 'normal', bD = [0.15, 0.1], bI = [0.15, 0.1], pD = null, pI = null, pierna: pg = [0.06, 0.06], aplasta = 0} = m;
  c.save(); c.fillStyle = 'rgba(43,34,25,0.22)'; c.beginPath(); c.ellipse(x + 16 * s, y + 4, (120 - Math.min(80, hop * 0.3)) * s, 24 * s, 0, 0, 7); c.fill(); c.restore();
  c.save(); c.translate(x, y - hop); c.scale(mira * s * (1 + aplasta * 0.07), s * (1 - aplasta * 0.09)); c.rotate(inclina);
  if (b.capa) carta(c, k => {k.moveTo(-74, -398); k.lineTo(74, -398); k.lineTo(118, -150); k.quadraticCurveTo(0, -120, -118, -150); k.closePath();}, PAL.red);
  brazo(c, -1, bI[0], bI[1], b, pI);
  pierna(c, -1, pg[1], b); pierna(c, 1, pg[0], b);
  carta(c, k => {k.moveTo(-74, -400); k.lineTo(74, -400); k.lineTo(88, -190); k.lineTo(-88, -190); k.closePath();}, b.coat);
  c.beginPath(); c.moveTo(-30, -400); c.lineTo(30, -400); c.lineTo(0, -300); c.closePath(); c.fillStyle = PAL.cream; c.fill();
  c.beginPath(); c.moveTo(-26, -398); c.lineTo(0, -382); c.lineTo(-26, -366); c.closePath(); c.moveTo(26, -398); c.lineTo(0, -382); c.lineTo(26, -366); c.closePath(); c.fillStyle = b.lazo; c.fill();
  [-330, -270].forEach(yy => {c.beginPath(); c.arc(0, yy, 6, 0, 7); c.fillStyle = PAL.ink; c.fill();});
  remache(c, 0, -405);
  cabeza(c, b, expr, t, {pop: m.popCabeza ?? 1, sombrero: m.sombrero ?? 0});
  brazo(c, 1, bD[0], bD[1], b, pD);
  c.restore();
  if (m.nubes) nubes(c, x, y - hop - 700 * s, t);
};
// entrada saltando de lado; devuelve x, hop y aplastamiento
const salto = (t: number, at: number, x0: number, x1: number, d = 0.5) => {
  const k = Math.min(1, Math.max(0, (t - at) / d)), x = lerp(x0, x1, EIO(k)), hop = Math.sin(k * Math.PI) * 160;
  const ap = t > at + d ? Math.max(0, Math.exp(-(t - at - d) * 10) * Math.cos((t - at - d) * 22)) : 0;
  return {x, hop, aplasta: ap, sombrero: ap * 60, llegado: k >= 1};
};
const boca = (x: number, s: number, lado = 1) => [x + 112 * s * lado, SUELO - 452 * s];
const popCab = (t: number, at: number) => t >= at && t < at + 0.12 ? 1.09 : 1;

// ---------- accesorios ----------
const tijeras = (abre: number) => c => {
  c.save(); c.rotate(Math.PI);
  [-1, 1].forEach(j => {c.save(); c.rotate(j * abre * 0.35);
    carta(c, k => {k.moveTo(-8, -10); k.lineTo(8, -10); k.lineTo(2, -150); k.lineTo(-4, -150); k.closePath();}, '#C9CED6', {sombra: 3, edge: 4});
    c.beginPath(); c.lineWidth = 12; c.strokeStyle = PAL.red; c.arc(j * 18, 30, 20, 0, 7); c.stroke();
    c.restore();});
  remache(c, 0, -8); c.restore();
};
const hoja = (txt: string) => c => {c.save(); c.translate(0, 70); c.rotate(-0.15); carta(c, k => rr(k, -70, -90, 140, 180, 4), PAL.cream); for (let j = 0; j < 6; j++) {c.fillStyle = 'rgba(43,34,25,0.4)'; c.fillRect(-48, -60 + j * 22, 70 + hash(j) * 26, 6);} if (txt) texto(c, txt, 0, -70, SC(22), PAL.ink); c.restore();};
const periodicoProp = c => {c.save(); c.translate(-10, 40); c.rotate(-0.1); carta(c, k => rr(k, -170, -230, 340, 300, 4), PAL.cream);
  texto(c, 'THE TIMES', 0, -190, ROM(52), PAL.ink); c.fillStyle = PAL.ink; c.fillRect(-150, -160, 300, 4);
  for (let j = 0; j < 7; j++) for (let k2 = 0; k2 < 2; k2++) {c.fillStyle = 'rgba(43,34,25,0.4)'; c.fillRect(-150 + k2 * 155, -130 + j * 26, 135, 7);} c.restore();};
const varita = c => {c.save(); c.rotate(Math.PI - 0.3); carta(c, k => rr(k, -7, -10, 14, 170, 4), PAL.ink, {sombra: 3, edge: 4}); carta(c, k => rr(k, -8, 140, 16, 34, 3), '#FFFFFF', {sombra: 0, edge: 3}); c.restore();};
const receptor = (c, x: number, y: number, s: number, t: number, activo = 0) => {
  const tic = activo ? Math.sin(dos(t) * 60) * 4 : 0;
  c.save(); c.translate(x, y + tic * 0.4); c.scale(s, s);
  carta(c, k => rr(k, -170, -40, 340, 70, 8), PAL.brick);
  [-90, -40].forEach(xx => carta(c, k => rr(k, xx - 22, -150, 44, 112, 8), PAL.brass));
  [-90, -40].forEach(xx => {for (let j = 0; j < 5; j++) {c.fillStyle = 'rgba(43,34,25,0.35)'; c.fillRect(xx - 22, -140 + j * 20, 44, 4);}});
  c.save(); c.translate(-65, -170); c.rotate(tic * 0.02); carta(c, k => rr(k, -80, -10, 190, 20, 6), PAL.ink); c.restore();
  c.save(); c.translate(80, -110); c.rotate(activo ? dos(t) * 3 : 0); carta(c, k => k.arc(0, 0, 70, 0, 7), PAL.cream); remache(c, 0, 0); c.restore();
  remache(c, -65, -170);
  c.restore();
};
const candado = (c, x: number, y: number, s: number, col: string, rotura = 0) => {
  const parte = (lado: number) => {
    c.save(); if (rotura > 0) {c.translate(lado * rotura * 160, rotura * 40 - rotura * rotura * 30); c.rotate(lado * rotura * 0.5);}
    c.beginPath(); if (rotura > 0) {c.rect(lado > 0 ? 0 : -200, -260, 200, 420);} else c.rect(-200, -260, 400, 420); c.clip();
    carta(c, k => {k.arc(0, -70, 82, Math.PI, 0); k.lineTo(52, -70); k.arc(0, -70, 52, 0, Math.PI, true); k.closePath();}, '#B8BCC9');
    carta(c, k => rr(k, -120, -78, 240, 190, 22), col);
    c.beginPath(); c.arc(0, 0, 20, 0, 7); c.fillStyle = PAL.ink; c.fill(); c.fillRect(-8, 0, 16, 50);
    c.restore();
  };
  c.save(); c.translate(x, y); c.scale(s, s);
  if (rotura > 0) {parte(-1); parte(1);
    c.save(); c.strokeStyle = PAL.cream; c.lineWidth = 4; for (let j = 0; j < 12; j++) {const yy = -140 + j * 24; c.beginPath(); c.moveTo(-rotura * 150, yy); c.lineTo(-rotura * 150 + 14 + hash(j) * 14, yy + 8); c.moveTo(rotura * 150, yy + 10); c.lineTo(rotura * 150 - 14 - hash(j, 2) * 14, yy + 18); c.stroke();} c.restore();
  } else parte(1);
  c.restore();
};
// cinta de papel que se escribe sola: recta de (x0,y0) con ángulo ang; texto tecleado por segmentos
const cinta = (c, x0: number, y0: number, ang: number, largo: number, txt: string, o: any = {}) => {
  const {size = 46, rojo = false} = o;
  c.save(); c.translate(x0, y0); c.rotate(ang);
  carta(c, k => rr(k, 0, -36, largo, 72, 3), PAL.cream, {edge: 5});
  c.beginPath(); c.rect(0, -36, largo, 72); c.clip();
  const w = ancho(c, txt, NUM(size), 3), x = Math.min(24, largo - w - 24);
  texto(c, txt, x, 2, NUM(size), rojo ? PAL.red : PAL.ink, 'left', 3);
  c.restore();
};
const tecleo = (t: number, segs: [number, string][], rate = 14) => {let s = ''; for (const [a, x] of segs) if (t >= a) s += x.slice(0, Math.floor((t - a) * rate) + 1); return s;};

// ---------- mapa impreso ----------
const TIERRAS = [['Ireland', PAL.sage, '#C9D1B3'], ['United Kingdom', PAL.sand, '#E8DBBD'], ['Isle of Man', PAL.sand, '#E8DBBD'], ['France', PAL.ochre, '#E3C98C'], ['Belgium', PAL.sage, '#C9D1B3'],
  ['Netherlands', PAL.brick, '#D49A84'], ['Jersey', PAL.sand, '#E8DBBD'], ['Guernsey', PAL.sand, '#E8DBBD']];
const proy = v => (lon: number, lat: number) => [v.cx + (lon - v.lon) * v.k * Math.cos(v.lat * Math.PI / 180), v.cy - (lat - v.lat) * v.k];
const mapa = (c, v, o: any = {}) => {
  const {w = W, h = H} = o, P = proy(v);
  c.fillStyle = PAL.sea; c.fillRect(0, 0, w, h);
  c.save(); c.setLineDash([6, 10]); c.lineWidth = 2; c.strokeStyle = 'rgba(43,34,25,0.28)';
  for (let lo = -12; lo <= 4; lo++) {const [x] = P(lo, v.lat); c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke();}
  for (let la = 46; la <= 60; la++) {const [, y] = P(v.lon, la); c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke();}
  c.restore();
  const camino = (rings) => {c.beginPath(); for (const r of rings) r.forEach(([lo, la], j) => {const [x, y] = P(lo, la); j ? c.lineTo(x, y) : c.moveTo(x, y);}); c.closePath();};
  const paso = Math.max(10, v.k * 0.012);
  for (let k = 6; k >= 1; k--) for (const [n] of TIERRAS) {if (!MJ[n]) continue; camino(MJ[n]); c.lineJoin = 'round'; c.lineWidth = k * paso * 2; c.strokeStyle = '#87AFB9'; c.stroke(); c.lineWidth = k * paso * 2 - 3; c.strokeStyle = PAL.sea; c.stroke();}
  for (const [n, col, claro] of TIERRAS) {if (!MJ[n]) continue; camino(MJ[n]); c.fillStyle = col; c.fill(); c.save(); camino(MJ[n]); c.clip(); c.lineWidth = Math.max(26, v.k * 0.05); c.strokeStyle = claro; c.stroke(); c.restore(); camino(MJ[n]); c.lineWidth = 2.5; c.strokeStyle = PAL.ink; c.stroke();}
  return P;
};
const rosa = (c, x: number, y: number, r = 70) => {c.save(); c.translate(x, y);
  for (let j = 0; j < 8; j++) {const a = j * Math.PI / 4, L = j % 2 ? r * 0.55 : r; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a - 0.18) * L * 0.3, Math.sin(a - 0.18) * L * 0.3); c.lineTo(Math.cos(a) * L, Math.sin(a) * L); c.lineTo(Math.cos(a + 0.18) * L * 0.3, Math.sin(a + 0.18) * L * 0.3); c.closePath(); c.fillStyle = j % 2 ? PAL.cream : PAL.ink; c.fill(); c.lineWidth = 2; c.strokeStyle = PAL.ink; c.stroke();}
  texto(c, 'N', 0, -r - 24, SC(34)); c.restore();};
const escala = (c, x: number, y: number, k: number, km = 100) => {const L = km * k / 111.32; c.save();
  for (let j = 0; j < 4; j++) {c.fillStyle = j % 2 ? PAL.cream : PAL.ink; c.fillRect(x + j * L / 4, y, L / 4, 12);} c.lineWidth = 2; c.strokeStyle = PAL.ink; c.strokeRect(x, y, L, 12);
  texto(c, '0', x, y + 36, NUM(26, 400)); texto(c, `${km} km`, x + L, y + 36, NUM(26, 400)); c.restore();};
const alfiler = (c, x: number, y: number, col: string, t: number, at: number) => {const g = golpe(t, at); if (!g) return;
  c.save(); c.translate(x, y); c.lineWidth = 5; c.strokeStyle = PAL.ink; c.beginPath(); c.moveTo(0, 0); c.lineTo(8, -60 * g.sc); c.stroke();
  c.translate(8, -60 * g.sc); carta(c, k => k.arc(0, 0, 22, 0, 7), col, {sombra: g.sh}); c.restore();};
const lugar = (c, s: string, x: number, y: number, size = 40, it = false) => texto(c, s, x, y, it ? ROM(size, true) : SC(size), PAL.ink, 'center', it ? 1 : 5);
const anillosImpresos = (c, x: number, y: number, rmax: number, t: number, col = PAL.A, n = 5, vel = 0.5) => {
  c.save(); c.lineWidth = 9; c.strokeStyle = col; c.setLineDash([26, 14]);
  for (let j = 0; j < n; j++) {const r = ((j / n + t * vel) % 1) * rmax; c.globalAlpha = 1 - r / rmax; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();}
  c.restore();
};

// ---------- viñetas ----------
const PW = 1080, PH = 1920, G = 70;
const VIN = Array.from({length: 13}, (_, i) => ({x: G + (i % 3) * (PW + G), y: G + Math.floor(i / 3) * (PH + G), w: PW, h: PH}));
VIN.push({x: G + (PW + G), y: G + 4 * (PH + G), w: 2 * PW + G, h: PH});
const PAG = {w: 3 * PW + 4 * G, h: 5 * PH + 6 * G};
const SUELO = 1480;

const V0 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  c.save(); c.strokeStyle = 'rgba(43,34,25,0.12)'; c.lineWidth = 2; for (let y = 640; y < 1200; y += 26) {c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke();} c.restore();
  carta(c, k => rr(k, -20, 1170, W + 40, 60, 4), PAL.brick); [120, 960].forEach(x => carta(c, k => rr(k, x - 18, 1225, 36, 255, 4), '#6B4A30'));
  const tM = kw(0, 'mago'), tI = kw(0, 'informatico'), j = salto(t, tM - 0.25, 1350, 760);
  receptor(c, 270, 1150, 1.15, t, 1);
  const txt = tecleo(t, [[-4, 'RATS · RATS · RATS · RATS · '], [tM, 'RATS · RATS · ']], 12);
  cinta(c, 450, 1035, -0.08, 700, txt, {size: 50});
  if (t > tI - 0.12 && t < tM - 0.05) {tira(c, ['¿UN INFORMÁTICO?'], 540, 760, t, tI - 0.12, {font: SC(64), rot: -0.04});
    if (t > tI + 0.45) {const k = rampa(t, tI + 0.45, tI + 0.75); c.save(); c.lineWidth = 22; c.lineCap = 'round'; c.strokeStyle = PAL.red; c.beginPath(); c.moveTo(250, 690); c.lineTo(250 + 580 * k, 690 + 140 * k); c.stroke(); if (k > 0.5) {const k2 = (k - 0.5) * 2; c.beginPath(); c.moveTo(830, 690); c.lineTo(830 - 580 * k2, 690 + 140 * k2); c.stroke();} c.restore();}}
  if (t > tM - 0.25) {const ab = Math.abs(Math.sin(dos(t) * 9));
    muneco(c, MASK, {x: j.x, y: SUELO, s: 1.3, mira: -1, hop: j.hop, aplasta: j.aplasta, sombrero: j.sombrero, expr: 'listo', bD: [1.25, 0.5], pD: tijeras(ab), bI: [0.2, 0.2], popCabeza: popCab(t, tM + 0.25)}, t);}
  tira(c, ['EL PRIMER', 'HACKEO'], 540, 330, t, -9, {font: SC(132), track: 6, rot: -0.025});
  etiquetaAño(c, '1903', t, -9, 60, 640);
  sello(c, '1903', 820, 560, -0.15, 70, t, kw(0, '1903'));
};
const V1 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  c.save(); c.fillStyle = 'rgba(110,147,214,0.12)'; c.fillRect(0, 0, W, SUELO); c.restore();
  const tE = kw(1, 'espiar'), tP = kw(1, 'presumia');
  carta(c, k => rr(k, 600, 1130, 400, 40, 4), PAL.brick); [630, 950].forEach(x => carta(c, k => rr(k, x - 14, 1165, 28, 315, 4), '#6B4A30'));
  carta(c, k => rr(k, 650, 960, 300, 175, 10), PAL.ochre); [720, 880].forEach(x => carta(c, k => k.arc(x, 945, 26, 0, 7), PAL.brass));
  c.save(); c.lineWidth = 8; c.strokeStyle = PAL.ink; c.beginPath(); c.moveTo(880, 945); c.lineTo(900, 560); c.stroke(); c.restore();
  carta(c, k => k.arc(900, 545, 26, 0, 7), PAL.red);
  anillosImpresos(c, 900, 545, 520, t, PAL.A, 5, 0.6);
  if (t > tE - 0.1) {const g = golpe(t, tE - 0.1); c.save(); c.translate(800, 1060); c.scale(g.sc, g.sc); candado(c, 0, 0, 0.42, PAL.A); c.restore();}
  const habla = t > tP && t < fin(1) - 0.3 && Math.floor(t * 8) % 2 === 0;
  muneco(c, MARC, {x: 360, y: SUELO, s: 1.35, expr: habla ? 'grito' : (t > tE ? 'listo' : 'normal'), bD: [0.9 + Math.sin(dos(t) * 4) * 0.08, 0.6], bI: [0.12, 0.3], popCabeza: popCab(t, tP)}, t);
  bocadillo(c, ['¡NADIE PUEDE', 'ESPIAR MIS', 'MENSAJES!'], 640, 420, ...boca(360, 1.35), t, tP - 0.1, {grito: true, size: 70});
  etiquetaAño(c, 'FEB. 1903', t);
  tira(c, ['G. MARCONI'], 260, 1560 - 90, t, T(1) + 0.1, {font: SC(42), rot: 0.03, pad: 22});
};
const V2 = (c, t) => {
  const v = {lon: -4.6, lat: 49.35, k: 420, cx: 540, cy: 960}, P = mapa(c, v);
  const pc = P(-5.65, 50.04);
  c.save(); c.setLineDash([18, 12]); c.lineWidth = 7; c.strokeStyle = PAL.brick;
  [[-9.5, 48.2], [-8.5, 47.5], [-6.5, 47.3], [-10, 49.7], [-9.5, 51.2]].forEach(([lo, la], j) => {const k = rampa(t, kw(2, 'telegrafos') - 0.3 + j * 0.08, kw(2, 'telegrafos') + 0.6 + j * 0.08), [x, y] = P(lo, la); c.beginPath(); c.moveTo(pc[0], pc[1]); c.lineTo(lerp(pc[0], x, k), lerp(pc[1], y, k)); c.stroke();});
  c.restore();
  lugar(c, 'CORNUALLES', ...P(-4.9, 50.55), 46); lugar(c, 'GALES', ...P(-3.7, 51.9), 46); lugar(c, 'Océano Atlántico', ...P(-7.6, 48.7), 40, true); lugar(c, 'FRANCIA', ...P(-2.6, 48.25), 46);
  alfiler(c, pc[0], pc[1], PAL.brick, t, T(2) - 0.05);
  tira(c, ['EASTERN', 'TELEGRAPH CO.'], 760, 980, t, kw(2, 'telegrafos'), {font: SC(44), rot: -0.05, pad: 22});
  rosa(c, 900, 260); escala(c, 640, 380, v.k);
  const tC = kw(2, 'contrato'), tMk = kw(2, 'maskelyne'), j = salto(t, tMk - 0.35, 1350, 790);
  const da = rampa(t, tC - 0.2, tC + 0.2);
  muneco(c, JEFE, {x: 300, y: SUELO, s: 1.25, expr: t > tMk ? 'listo' : 'enfado', bD: [0.4 + 1.0 * da, 0.2], pD: t < tMk + 0.2 ? hoja('CONTRATO') : null, bI: [0.15, 0.2]}, t);
  if (t > tMk - 0.35) muneco(c, MASK, {x: j.x, y: SUELO, s: 1.25, mira: -1, hop: j.hop, aplasta: j.aplasta, sombrero: j.sombrero, expr: 'listo', bD: [j.llegado ? 1.2 : 0.4, 0.3], pD: j.llegado && t > tMk + 0.2 ? hoja('CONTRATO') : null, bI: [0.2, 0.2]}, t);
  bocadillo(c, ['¡ESPÍE A', 'MARCONI!'], 560, 640, ...boca(300, 1.25), t, tC - 0.1, {size: 68, hasta: tMk + 0.25});
  sello(c, 'CONTRATADO', 640, 1130, -0.12, 64, t, tMk + 0.45);
  etiquetaAño(c, '1903', t);
};
const V3 = (c, t) => {
  const t50 = kw(3, '50'), tE = kw(3, 'espio'), tA = kw(3, 'antena');
  const v = {lon: -5.36, lat: 50.12 - 0.08 * rampa(t, T(3), fin(3)), k: 1150 + 120 * rampa(t, T(3), fin(3)), cx: 540, cy: 960}, P = mapa(c, v);
  const po = P(-5.26, 50.03), pc = P(-5.68, 50.045);
  c.save(); c.beginPath(); c.rect(0, 0, W, H); c.clip(); anillosImpresos(c, po[0], po[1], 760, t, PAL.A, 6, 0.35); c.restore();
  alfiler(c, po[0], po[1], PAL.A, t, T(3) - 0.05);
  lugar(c, 'POLDHU', po[0] + 80, po[1] + 70, 40); lugar(c, 'PORTHCURNO', pc[0] - 20, pc[1] + 70, 40); lugar(c, 'CORNUALLES', ...P(-5.0, 50.4), 52);
  tira(c, ['MARCONI'], po[0] + 120, po[1] - 120, t, T(3) + 0.25, {font: SC(38), fill: PAL.A, pad: 18, rot: 0.04});
  // mástil de 50 m de cartulina (celosía) que crece en Porthcurno
  const cre = pop(t, t50 - 0.45, 0.6), hM = 620 * cre;
  if (hM > 4) {c.save(); c.translate(pc[0], pc[1]);
    carta(c, k => {k.moveTo(-26, 0); k.lineTo(26, 0); k.lineTo(6, -hM); k.lineTo(-6, -hM); k.closePath();}, PAL.B);
    c.lineWidth = 3; c.strokeStyle = PAL.cream; for (let y = 0; y < hM - 30; y += 46) {const w0 = 26 - 20 * y / Math.max(1, hM), w1 = 26 - 20 * (y + 46) / Math.max(1, hM); c.beginPath(); c.moveTo(-w0, -y); c.lineTo(w1, -y - 46); c.moveTo(w0, -y); c.lineTo(-w1, -y - 46); c.stroke();}
    carta(c, k => k.arc(0, -hM, 18, 0, 7), PAL.red); c.restore();
    if (t > t50) tira(c, ['50 M'], pc[0] + 210, pc[1] - hM + 80, t, t50, {font: NUM(110), pad: 22, rot: -0.04, track: 2});}
  // cortar por la línea de puntos: una cuña de las ondas azules se recorta y sube a la mano del mago
  const cx = pc[0] + 140, cy = pc[1] - 380, kc = rampa(t, tE - 0.9, tE), lev = rampa(t, tE, tE + 0.6);
  if (t > tE - 1.0) {c.save(); c.setLineDash([12, 10]); c.lineWidth = 5; c.strokeStyle = PAL.ink; c.beginPath(); c.arc(cx, cy, 110, -Math.PI, -Math.PI + Math.PI * 2 * kc); c.stroke(); c.restore();}
  if (lev > 0) {c.save(); c.beginPath(); c.arc(cx, cy, 110, 0, 7); c.fillStyle = 'rgba(80,90,100,0.45)'; c.fill(); c.restore();
    c.save(); c.translate(lerp(cx, 700, lev), lerp(cy, 980, lev)); c.rotate(lev * 0.4); carta(c, k => k.arc(0, 0, 110, 0, 7), PAL.A, {sombra: 4 + 36 * Math.sin(lev * Math.PI)});
    c.lineWidth = 7; c.strokeStyle = PAL.cream; c.setLineDash([22, 12]); [40, 80].forEach(r => {c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke();}); c.restore();}
  const ab = t > tE - 1 && t < tE ? Math.abs(Math.sin(dos(t) * 10)) : 0.2;
  muneco(c, MASK, {x: 950, y: SUELO, s: 1.0, mira: -1, expr: t > tE ? 'listo' : 'normal', bD: [t > tE - 1 && t < tE + 0.1 ? 2.2 : 0.6, 0.4], pD: tijeras(ab), bI: [t > tE ? 1.6 : 0.2, 0.3], popCabeza: popCab(t, tE)}, t);
  etiquetaAño(c, '1903', t);
};
const V4 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 1240); c.strokeStyle = PAL.ink; c.fillStyle = PAL.cream;
  carta(c, k => rr(k, -500, -720, 1000, 720, 4), '#EADFC4');
  carta(c, k => rr(k, -520, -790, 1040, 90, 4), '#E2D5B6');
  texto(c, 'ROYAL INSTITUTION', 0, -745, SC(54), PAL.ink, 'center', 8);
  for (let j = 0; j < 14; j++) {const x = -455 + j * 70; carta(c, k => rr(k, x - 20, -690, 40, 660, 6), PAL.cream, {sombra: 3, edge: 4}); c.lineWidth = 2; c.strokeStyle = 'rgba(43,34,25,0.4)'; for (let h2 = -680; h2 < -40; h2 += 30) {c.beginPath(); c.moveTo(x + 6, h2); c.lineTo(x + 6, h2 + 18); c.stroke();}}
  carta(c, k => rr(k, -520, -40, 1040, 50, 4), '#E2D5B6');
  c.restore();
  const tP = kw(4, 'publico');
  for (let j = 0; j < 16; j++) {const x = 60 + j * 66 + (j % 2) * 20, y = 1430 + (j % 2) * 40, g = golpe(t, tP - 0.6 + hash(j) * 0.5); if (!g) continue;
    const col = [PAL.B2, PAL.brick, PAL.A2, PAL.ink][j % 4]; c.save(); c.translate(x, y - (g.sc - 1) * 300); carta(c, k => k.arc(0, 0, 38, 0, 7), PAL.skin, {sombra: g.sh / 3});
    carta(c, k => {k.ellipse(0, -30, 46, 10, 0, 0, 7); k.moveTo(-28, -30); k.lineTo(-24, -70); k.lineTo(24, -70); k.lineTo(28, -30);}, col, {sombra: 0, edge: 4}); c.restore();}
  etiquetaAño(c, 'JUN. 1903', t, kw(4, '1903') - 0.1);
  tira(c, ['LONDRES'], 540, 330, t, kw(4, 'londres') - 0.05, {font: SC(120), track: 10, rot: -0.02});
};
const V5 = (c, t) => {
  const v = {lon: -2.4, lat: 51.35, k: 205, cx: 540, cy: 900}, P = mapa(c, v);
  const A = P(-5.26, 50.03), B = P(-0.14, 51.51), tR = kw(5, 'radio'), t3 = kw(5, '300'), k = rampa(t, tR - 0.2, t3 + 0.4);
  const pt = (u: number) => [lerp(A[0], B[0], u), lerp(A[1], B[1], u) - Math.sin(u * Math.PI) * 170];
  c.save(); c.setLineDash([16, 12]); c.lineWidth = 6; c.strokeStyle = PAL.ink; c.beginPath(); for (let j = 0; j <= 40; j++) {const [x, y] = pt(j / 40); j ? c.lineTo(x, y) : c.moveTo(x, y);} c.stroke(); c.restore();
  lugar(c, 'INGLATERRA', ...P(-1.6, 52.4), 52); lugar(c, 'GALES', ...P(-3.7, 52.2), 44); lugar(c, 'FRANCIA', ...P(0.5, 49.2), 48); lugar(c, 'Canal de la Mancha', ...P(-2.4, 50.2), 36, true); lugar(c, 'Mar Céltico', ...P(-5.3, 51.05), 36, true);
  alfiler(c, A[0], A[1], PAL.A, t, T(5) - 0.05); alfiler(c, B[0], B[1], PAL.red, t, T(5) + 0.15);
  tira(c, ['POLDHU'], A[0] + 20, A[1] + 90, t, T(5), {font: SC(40), pad: 16}); tira(c, ['LONDRES'], B[0], B[1] + 90, t, T(5) + 0.2, {font: SC(40), pad: 16});
  if (k > 0 && k < 1) {const [x, y] = pt(k); c.save(); c.translate(x, y); c.rotate(-0.2 + k * 0.4); carta(c, k2 => rr(k2, -70, -42, 140, 84, 6), PAL.A, {sombra: 30}); c.strokeStyle = PAL.cream; c.lineWidth = 5; c.beginPath(); c.moveTo(-70, -42); c.lineTo(0, 8); c.lineTo(70, -42); c.stroke(); c.restore();}
  rosa(c, 900, 1260); escala(c, 120, 1300, v.k);
  tira(c, ['+300 KM'], 540, 380, t, t3 - 0.05, {font: NUM(130), rot: -0.04, track: 2});
  etiquetaAño(c, 'JUN. 1903', t);
};
const sala = (c, t, receptorActivo: number) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  carta(c, k => rr(k, 160, 330, 760, 420, 8), '#3F4A45'); c.save(); c.strokeStyle = 'rgba(241,232,210,0.7)'; c.lineWidth = 4; c.beginPath(); c.arc(420, 540, 90, 0, 7); c.moveTo(600, 460); c.lineTo(820, 460); c.moveTo(600, 520); c.lineTo(780, 520); c.moveTo(600, 580); c.lineTo(840, 580); c.stroke(); c.restore();
};
const V6 = (c, t) => {
  const tS = kw(6, 'solo'), act = t > tS - 0.1 ? 1 : 0, i = frase(t);
  sala(c, t, act);
  muneco(c, FLEM, {x: 320, y: 1300, s: 1.25, expr: act ? 'sorpresa' : 'normal', bD: [act ? 2.4 : 0.3, act ? 0.3 : 0.2], bI: [act ? 2.4 : 0.2, 0.3], popCabeza: popCab(t, tS), sombrero: 0}, t);
  carta(c, k => rr(k, -20, 1120, W + 40, 60, 4), PAL.brick);
  receptor(c, 680, 1100, 1.0, t, act);
  if (act) cinta(c, 800, 1000, -0.12, 120 + 360 * rampa(t, tS - 0.1, tS + 0.8), tecleo(t, [[tS - 0.1, '·—· ·— — ··· ·—· ·— — ···']], 12), {size: 40});
  for (let j = 0; j < 12; j++) {const x = 40 + j * 92, y = 1440 + (j % 2) * 40; const col = [PAL.B2, PAL.brick, '#3A2A1E', PAL.ink][j % 4];
    c.save(); c.translate(x, y + (act ? -Math.abs(Math.sin(dos(t) * 6 + j)) * 18 : 0)); carta(c, k => k.arc(0, 0, 44, 0, 7), col, {sombra: 3}); c.restore();}
  etiquetaAño(c, 'JUN. 1903', t);
  tira(c, ['PROF. J. A. FLEMING'], 380, 260, t, T(6) + 0.15, {font: SC(40), pad: 18, rot: -0.03});
};
const RATAS = [0, 1, 2].map(n => kwN(7, 'ratas', n));
const rata = (c, x: number, y: number, s: number, t: number) => {c.save(); c.translate(x, y - Math.abs(Math.sin(dos(t) * 14)) * 20); c.scale(s, s);
  carta(c, k => {k.ellipse(0, 0, 70, 38, 0, 0, 7);}, '#8A8FA0'); carta(c, k => k.arc(62, -16, 28, 0, 7), '#8A8FA0'); carta(c, k => k.arc(58, -44, 16, 0, 7), PAL.skin, {edge: 4});
  c.beginPath(); c.arc(76, -20, 5, 0, 7); c.fillStyle = PAL.ink; c.fill(); c.lineWidth = 6; c.strokeStyle = PAL.skin; c.beginPath(); c.moveTo(-66, 4); c.quadraticCurveTo(-130, -10, -150, 30); c.stroke(); c.restore();};
const V7 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  c.save(); c.strokeStyle = 'rgba(43,34,25,0.08)'; c.lineWidth = 3; for (let j = 0; j < 30; j++) {c.beginPath(); c.moveTo(540, 900); c.lineTo(540 + Math.cos(j / 30 * 6.28) * 1400, 900 + Math.sin(j / 30 * 6.28) * 1400); c.stroke();} c.restore();
  carta(c, k => rr(k, -20, 1330, W + 40, 70, 4), PAL.brick);
  muneco(c, FLEM, {x: 860, y: 1330, s: 0.95, mira: -1, expr: 'sorpresa', bD: [2.5, 0.3], bI: [2.5, 0.3], popCabeza: popCab(t, RATAS[0])}, t);
  carta(c, k => rr(k, -20, 1330, W + 40, 70, 4), PAL.brick);
  receptor(c, 260, 1310, 1.4, t, 1);
  cinta(c, 440, 1180, -0.1, 520, tecleo(t, [[T(7) - 0.6, '·—· ·— — ··· ·—· ·— — ··· ·—· ·— — ···']], 12), {size: 40});
  RATAS.forEach((a, n) => {const g = golpe(t, a - 0.06); if (!g) return; const y = [560, 820, 1080][n], rot = [-0.12, 0.08, -0.05][n];
    c.save(); c.translate(540, y); c.rotate(rot); c.scale(g.sc, g.sc); carta(c, k => rr(k, -560, -70, 1120, 140, 3), PAL.cream, {sombra: g.sh, edge: 6});
    texto(c, 'R A T S', 0, 6, NUM(110), n === 2 ? PAL.red : PAL.ink, 'center', 20); c.restore();
    if (t - a < 0.5) for (let j = 0; j < 8; j++) {const e = (t - a) / 0.5, ang = hash(j, n) * 6.28; c.save(); c.translate(540 + Math.cos(ang) * 600 * e, y + Math.sin(ang) * 300 * e - 200 * e + 300 * e * e); c.rotate(e * 6 + j); c.fillStyle = PAL.cream; c.fillRect(-14, -8, 28, 16); c.restore();}});
  RATAS.forEach((a, n) => {if (t < a) return; const x = 1250 - (t - a) * 700; if (x > -200) rata(c, x, 1300 - n * 6, 0.9, t + n);});
  etiquetaAño(c, 'JUN. 1903', t);
};
const POEMA = ['THERE WAS A YOUNG', 'FELLOW OF ITALY,', 'WHO DIDDLED THE', 'PUBLIC QUITE', 'PRETTILY…'];
const V8 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  const tP = kw(8, 'poema'), tI = kw(8, 'italia');
  POEMA.forEach((l, j) => {const a = tP - 0.25 + j * 0.42; if (t < a) return; const n = Math.min(l.length, Math.floor((t - a) * 26) + 1);
    cinta(c, 70 + (j % 2) * 30, 300 + j * 150, (j % 2 ? 0.03 : -0.03), 930, l.slice(0, n), {size: 58});});
  const enf = t > tI - 0.1;
  muneco(c, MARC, {x: 760, y: SUELO, s: 1.3, mira: -1, expr: enf ? 'enfado' : 'sorpresa', bD: [enf ? 2.6 + Math.sin(dos(t) * 10) * 0.15 : 0.3, 0.5], bI: [0.3, 0.6], nubes: enf, popCabeza: popCab(t, tI - 0.1)}, t);
  tira(c, ['ITALIA'], 330, 1180, t, tI, {font: SC(64), pad: 22, rot: -0.06, fill: PAL.A});
  etiquetaAño(c, 'JUN. 1903', t);
};
const V9 = (c, t) => {
  c.fillStyle = '#2E2A2E'; c.fillRect(0, 0, W, H);
  carta(c, k => rr(k, -20, 1200, W + 40, 400, 4), PAL.brick);
  for (let j = 0; j < 4; j++) [-1, 1].forEach(l => carta(c, k => {const x = l < 0 ? 40 + j * 70 : W - 40 - j * 70; k.moveTo(x - 46, 160); k.lineTo(x + 46, 160); k.quadraticCurveTo(x + 60 + l * 20, 800, x + 50, 1210); k.lineTo(x - 50, 1210); k.quadraticCurveTo(x - 40, 700, x - 46, 160);}, j % 2 ? '#B13A30' : PAL.red, {sombra: 5}));
  carta(c, k => rr(k, 20, 280, W - 40, 110, 6), PAL.ochre); texto(c, 'TEATRO', 540, 338, SC(70), PAL.ink, 'center', 14);
  carta(c, k => rr(k, 610, 960, 200, 240, 8), PAL.B2); carta(c, k => rr(k, 660, 820, 100, 150, 30), PAL.brass);
  [[690, 800], [740, 800]].forEach(([x, y]) => carta(c, k => k.arc(x, y, 18, 0, 7), PAL.cream));
  const f = Math.floor(t * 15); c.save(); c.lineWidth = 9; c.strokeStyle = PAL.amar; c.beginPath(); c.moveTo(690, 790); for (let j = 1; j < 6; j++) c.lineTo(690 + j * 10, 790 - 60 * hash(f, j) - 10); c.lineTo(740, 790); c.stroke(); c.restore();
  anillosImpresos(c, 715, 790, 600, t, PAL.amar, 4, 0.8);
  const tM = kw(9, 'maskelyne');
  muneco(c, MASK, {x: 380, y: 1330, s: 1.3, expr: 'listo', bD: [1.1 + (Math.floor(t * 12) % 2) * 0.12, 0.5], bI: [2.5, 0.4], pI: varita, popCabeza: popCab(t, tM)}, t);
  sello(c, 'PILLADO', 540, 1420, -0.1, 90, t, tM);
  etiquetaAño(c, 'JUN. 1903', t);
};
const V10 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  const tV = kw(10, 'vandalismo'), g = golpe(t, T(10) - 0.1);
  muneco(c, FLEM, {x: 420, y: SUELO, s: 1.35, expr: t > tV - 0.1 && t < fin(10) - 0.3 && Math.floor(t * 8) % 2 === 0 ? 'grito' : 'enfado', bD: [1.3, 0.9], pD: periodicoProp, bI: [0.2, 0.3], nubes: t > tV, popCabeza: popCab(t, tV)}, t);
  bocadillo(c, ['¡VANDALISMO', 'CIENTÍFICO!'], 420, 400, ...boca(420, 1.35, -1.6), t, tV - 0.1, {grito: true, size: 76});
  etiquetaAño(c, 'JUN. 1903', t);
};
const V11 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  const tS = kw(11, 'segura'), tR = kw(11, 'respondio'), rot = rampa(t, tS - 0.05, tS + 0.5);
  candado(c, 760, 1050, 1.25, PAL.A, rot);
  muneco(c, MASK, {x: 300, y: SUELO, s: 1.3, expr: 'listo', bD: [t > tS - 0.3 ? 2.0 : 0.5, 0.4], pD: varita, bI: [0.2, 0.2], popCabeza: popCab(t, tS)}, t);
  bocadillo(c, ['¡EL PÚBLICO', 'DEBE SABERLO!'], 640, 420, ...boca(300, 1.3), t, tR, {size: 70});
  etiquetaAño(c, 'JUN. 1903', t);
};
const V12 = (c, t) => {
  c.fillStyle = PAL.paper; c.fillRect(0, 0, W, H);
  for (let j = 0; j < 9; j++) {const x = 40 + j * 120, h = 260 + hash(j, 7) * 420; carta(c, k => rr(k, x, SUELO - h, 100, h, 4), [PAL.B, PAL.sage, PAL.brick][j % 3], {sombra: 3}); for (let r = 0; r < h / 70 - 1; r++) {c.fillStyle = PAL.amar; c.fillRect(x + 20, SUELO - h + 30 + r * 70, 22, 28); c.fillRect(x + 58, SUELO - h + 30 + r * 70, 22, 28);}}
  anillosImpresos(c, 540, 760, 640, t, PAL.A, 5, 0.6);
  c.save(); c.translate(540, 900); c.rotate(Math.sin(t * 1.4) * 0.05); carta(c, k => rr(k, -180, -330, 360, 660, 46), PAL.ink); carta(c, k => rr(k, -150, -280, 300, 560, 20), PAL.A, {sombra: 0, edge: 4});
  candado(c, 0, -20, 0.6, PAL.amar); c.restore();
  etiquetaAño(c, 'HOY', t, T(12) - 0.1);
};
const V13 = (c, t, w: number) => {
  c.fillStyle = PAL.cap; c.fillRect(0, 0, w, H);
  const tE = kw(12, 'existe');
  tira(c, ['¿EXISTE ALGO', 'IMPOSIBLE', 'DE HACKEAR?'], w / 2, 860, t, tE + 0.2, {font: SC(240), track: 10, rot: -0.02, pad: 70});
  if (t > tE + 0.6) sello(c, 'EXPEDIENTE ABIERTO', w / 2, 1500, -0.06, 120, t, tE + 0.9);
};
const VINETAS = [V0, V1, V2, V3, V4, V5, V6, V7, V8, V9, V10, V11, V12];
const vinetaDe = (i: number) => i <= 6 ? i : i <= 8 ? i : i;

// ---------- cámara de página ----------
const centro = (i: number) => [VIN[i].x + VIN[i].w / 2, VIN[i].y + VIN[i].h / 2];
const camara = (t: number) => {
  const i = frase(t), tE = kw(12, 'existe');
  // dentro de la viñeta: empuje lento de 0,93 a 1 (nunca más de 1:1)
  let [cx, cy] = centro(i), z = lerp(0.93, 1, rampa(t, corte(i), fin(i)));
  const prev = i - 1, a = corte(i), d = i === 12 ? 0.22 : 0.32;
  if (i > 0 && t < a + d) {const k = rampa(t, a - d, a + d), [px, py] = centro(prev), fila = Math.floor(prev / 3) !== Math.floor(i / 3);
    cx = lerp(px, cx, k); cy = lerp(py, cy, k); z = lerp(1, 0.93, k) * (1 - (i === 12 ? 0.1 : fila ? 0.32 : 0.2) * Math.sin(k * Math.PI));}
  const sig = i + 1 < F.length ? corte(i + 1) : 999;
  if (t > sig - d) {const k = rampa(t, sig - d, sig + d), [nx, ny] = centro(i + 1), fila = Math.floor(i / 3) !== Math.floor((i + 1) / 3);
    cx = lerp(cx, nx, k); cy = lerp(cy, ny, k); z = lerp(1, 0.93, k) * (1 - (i + 1 === 12 ? 0.1 : fila ? 0.32 : 0.2) * Math.sin(k * Math.PI));}
  if (i === 12 && t > tE - 0.3) {const k = rampa(t, tE - 0.3, tE + 1.3); const fx = (VIN[12].x + VIN[13].x + VIN[13].w) / 2, fy = VIN[12].y + PH / 2 - PH * 0.55;
    cx = lerp(cx, fx, k); cy = lerp(cy, fy, k); z = lerp(z, 0.31, k);}
  return {cx, cy, z};
};

// ---------- subtítulo en cartela de cómic (abajo, al centro) ----------
const CLAVES = F.map(f => f.clave.split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some(c => c && nz(w).startsWith(c));
const TROZOS = F.map(f => {
  const tramos = []; let cur = [];
  f.words.forEach((w, j) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r = [];
  for (const t of tramos) {const largo = t.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(t.length / 4), Math.ceil(largo / 21)), por = Math.ceil(t.length / n); for (let k = 0; k < t.length; k += por) r.push(t.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|hacia)$/i, largo = t => t.map(j => f.words[j].w).join(' ').length;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 5 && largo([r[k][r[k].length - 1], ...r[k + 1]]) <= 24) r[k + 1].unshift(r[k].pop());
  for (let k = r.length - 1; k > 0; k--) {const une = [...r[k - 1], ...r[k]], txt = une.map(j => f.words[j].w).join(' ');
    if (r[k].length === 1 && f.words[r[k][0]].w.length <= 4 && une.length <= 4 && txt.length <= 22 && !/[.:;…?!»]$/.test(f.words[r[k - 1][r[k - 1].length - 1]].w)) r.splice(k - 1, 2, une);}
  return r;
});
const cartela = (c, t: number) => {
  let i = -1; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.12 || k === 0) i = k;
  const fr = F[i], tr = TROZOS[i]; let n = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) n = k;
  if (i < F.length - 1 && t > fr.words[fr.words.length - 1].b + 0.8) return;
  const vis = tr[n].filter(j => t >= fr.words[j].a - 0.04), font = NUM(60), sp = 20;
  if (!vis.length) return;
  const pal = vis.map(j => fr.words[j].w.replace(/[«»]/g, '').toUpperCase()), ws = pal.map(p => ancho(c, p, font, 1)), tot = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1);
  const p = pop(t, fr.words[tr[n][0]].a - 0.04, 0.22), w = tot + 90, h = 112, y = 1640;
  c.save(); c.translate(540, y); c.scale(Math.max(0.001, p), Math.max(0.001, p)); c.rotate(-0.01);
  carta(c, k => rr(k, -w / 2, -h / 2, w, h, 4), PAL.cap, {sombra: 7, edge: 7});
  c.lineWidth = 5; c.strokeStyle = PAL.ink; c.strokeRect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20);
  let X = -tot / 2;
  vis.forEach((j, k) => {const cx = X + ws[k] / 2; if (esClave(i, fr.words[j].w)) {c.fillStyle = PAL.amar; c.save(); c.translate(cx, 4); c.rotate(-0.02); c.fillRect(-ws[k] / 2 - 10, -34, ws[k] + 20, 64); c.restore();}
    texto(c, pal[k], cx, 6, font, PAL.ink, 'center', 1); X += ws[k] + sp;});
  c.restore();
};

// ---------- sacudidas (golpes de papel) ----------
const GOLPES = () => [kw(0, '1903'), kw(2, 'maskelyne') + 0.45, ...RATAS.map(a => a - 0.06), kw(9, 'maskelyne'), kw(11, 'segura'), kw(10, 'vandalismo') - 0.1, kw(0, 'mago') + 0.25];
const sacudida = (t: number) => {let a = 0; for (const g of GOLPES()) {const k = t - g; if (k >= 0 && k < 0.4) a += 16 * Math.pow(1 - k / 0.4, 2);} const f = Math.round(t * FPS); return [(hash(f, 1) - 0.5) * 2 * a, (hash(f, 2) - 0.5) * 2 * a];};

// ---------- cuadro ----------
const cuadro = (c, t: number, o: any = {}) => {
  const {subs = true} = o, cam = o.cam ?? camara(t), [dx, dy] = o.quieto ? [0, 0] : sacudida(t);
  c.fillStyle = PAL.table; c.fillRect(0, 0, W, H);
  c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.scale(cam.z, cam.z); c.translate(-cam.cx, -cam.cy);
  c.save(); c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 40; c.shadowOffsetY = 18; c.fillStyle = PAL.paper; c.fillRect(0, 0, PAG.w, PAG.h); c.restore();
  const vx0 = cam.cx - W / 2 / cam.z, vx1 = cam.cx + W / 2 / cam.z, vy0 = cam.cy - H / 2 / cam.z, vy1 = cam.cy + H / 2 / cam.z;
  VIN.forEach((v, j) => {
    if (v.x > vx1 || v.x + v.w < vx0 || v.y > vy1 || v.y + v.h < vy0) return;
    c.save(); c.translate(v.x, v.y); c.beginPath(); c.rect(0, 0, v.w, v.h); c.clip();
    const tj = j === 13 ? t : Math.min(Math.max(t, corte(j) - 0.4), fin(j) + 0.4);
    if (j === 13) V13(c, t, v.w); else VINETAS[j](c, tj);
    c.restore();
    c.lineWidth = 9; c.strokeStyle = PAL.ink; c.strokeRect(v.x, v.y, v.w, v.h);
  });
  c.restore();
  // líneas de velocidad en el látigo hacia «hoy»
  const a12 = corte(12); if (Math.abs(t - a12) < 0.22) {const k = 1 - Math.abs(t - a12) / 0.22; c.save(); c.globalAlpha = k * 0.8; c.strokeStyle = PAL.ink; c.lineWidth = 6;
    for (let j = 0; j < 26; j++) {const y = hash(j, 3) * H; c.beginPath(); c.moveTo(hash(j, 4) * W * 0.4, y); c.lineTo(W * 0.6 + hash(j, 5) * W * 0.4, y + 40); c.stroke();} c.restore();}
  if (subs) cartela(c, t);
};

// ---------- lienzo ----------
const fuentes = () => Promise.all([SC(60), ROM(40), ROM(40, true), NUM(60), NUM(40, 400), SHOUT(60)].map(f => document.fonts.load(f, 'ÁÉÍÓÚÑáéíóúñ¿?¡!«»º0123456789…·—')));
const Lienzo: React.FC<{t: number; subs?: boolean; extra?: (ctx: any) => void; cam?: any}> = ({t, subs = true, extra, cam}) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const [h] = useState(() => delayRender('fuentes comic'));
  const [ok, setOk] = useState(false);
  const hecho = useRef(false);
  const dpr = typeof window !== 'undefined' ? Math.max(1, window.devicePixelRatio || 1) : 1;
  useEffect(() => {fuentes().then(() => setOk(true)).catch(() => setOk(true));}, []);
  useLayoutEffect(() => {
    if (!ok || !ref.current) return;
    const ctx = ref.current.getContext('2d')!;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, ref.current.width, ref.current.height);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cuadro(ctx, t, {subs, cam, quieto: !!cam});
    if (extra) extra(ctx);
    if (!hecho.current) {hecho.current = true; continueRender(h);}
  }, [ok, t, subs, dpr, extra, h, cam]);
  return <canvas ref={ref} width={W * dpr} height={H * dpr} style={{width: W, height: H, position: 'absolute', left: 0, top: 0}} />;
};
const Papel = () => <Img src={staticFile('hackeo/papel.jpg')} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, mixBlendMode: 'multiply', opacity: 0.55}} />;

export const HackeoComic: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const t = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{background: PAL.table}}>
    <Lienzo t={t} />
    <Papel />
    {audio && D.audio && <Audio src={staticFile(D.audio)} />}
  </AbsoluteFill>;
};

// portada: la viñeta de las ratas con titular de 2 líneas pegado en papel
const portadaExtra = (c: any) => {
  c.save(); c.setTransform(Math.max(1, window.devicePixelRatio || 1), 0, 0, Math.max(1, window.devicePixelRatio || 1), 0, 0);
  tira(c, ['UN MAGO', 'HACKEÓ LA RADIO'], 540, 330, 99, 0, {font: SC(118), track: 4, rot: -0.03, pad: 40});
  sello(c, '1903', 820, 1640, -0.12, 110, 99, 0);
  c.restore();
};
const CAM_PORTADA = {cx: VIN[7].x + PW / 2, cy: VIN[7].y + PH / 2, z: 1};
export const HackeoPortada: React.FC = () => <AbsoluteFill style={{background: PAL.table}}><Lienzo t={RATAS[2] + 0.6} subs={false} extra={portadaExtra} cam={CAM_PORTADA} /><Papel /></AbsoluteFill>;
