// Vídeo 22 — El síndrome de Capgras. Estilo midcentury-toon (dibujos de los 50, Lemo-Opuscar) en un lienzo 2D:
// color impreso unos px desplazado de su línea de tinta rota (se re-tira a 12 fps), cuerpos quietos y manos que actúan,
// salas = plano de color + franja de suelo, medallones, lupas redondas, cortinillas en círculo y en bloque de color.
import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/oleo-script/700.css';
import '@fontsource/alfa-slab-one/400.css';
import '@fontsource/jost/500.css';
import '@fontsource/jost/600.css';
// @ts-ignore
import * as TT from './toon/toon.js';
// @ts-ignore
import {drawPerson, drawHand, REPARTO as RP} from './toon/gente.js';
import D from './capgras.json';

const T: any = TT;
const {PAL, shape, ink, ellipse, spline, xform, move, rrect, rect, TAU, star, sparkle, rays, text, fit, measure, dashed, seg, ss, eo, eio, back, clamp, lerp, twos, setClock, paperFinish, subpath, kidney, pointAt} = T;

const W = 1080, H = 1920, FPS = 30;
const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string, n = 0) => (F[i].words.filter((p: any) => nz(p.w).includes(nz(w)))[n] as any)?.a ?? F[i].a;
const corte = (i: number) => i === 0 ? -99 : F[i].a - 0.15;
const escena = (t: number) => {let i = 0; for (let k = 1; k < F.length; k++) if (t >= corte(k)) i = k; return i;};
const pop = (t: number, t0: number, d = 0.28) => back(seg(t, t0, t0 + d), 1.9);
const wave = (t: number, f = 1, ph = 0) => Math.sin((twos(t) * f + ph) * TAU);

// fuentes
const KICK = (px: number) => `700 ${px}px "Oleo Script"`;
const SLAB = (px: number) => `${px}px "Alfa Slab One"`;
const SANS = (px: number, w = 600) => `${w} ${px}px Jost`;

// paleta de este vídeo: mamá = coral siempre; tú = mostaza; fondos rotan
const TOMATE = '#D8452B', AMAR = '#FFD23F', LAVANDA = '#D9C8E3', LAVANDAD = '#B9A2C8', SALVIA = '#C3D1B5', SALVIAD = '#9DB08C', ARENA = '#E7CFA0', ARENAD = '#CDAE75';

// ---------- utilidades de plano ----------
function cam(ctx: any, cx: number, cy: number, z = 1, r = 0) {ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.rotate(r); ctx.translate(-cx, -cy);}
function bg(ctx: any, col: string) {ctx.fillStyle = col; ctx.fillRect(-6000, -6000, 14000, 14000);}
function sala(ctx: any, pared: string, suelo: string, fy: number, x0 = -3000, x1 = 5000) {
  bg(ctx, pared);
  ctx.fillStyle = suelo; ctx.fillRect(x0, fy, x1 - x0, 4000);
  ink(ctx, [[x0, fy], [x1, fy]], 4, {seed: 11, breaks: 0.28, taper: false, wob: 0.3});
  // motas de suelo (lunares de linóleo)
  for (let i = 0; i < 40; i++) { const x = x0 + ((i * 137) % 61) / 61 * (x1 - x0), y = fy + 40 + ((i * 53) % 17) / 17 * 420; sparkle(ctx, x, y, 7, {fill: PAL.white, alpha: 0.35, rot: i}); }
}
function nube(ctx: any, x: number, y: number, s: number, col: string) {shape(ctx, T.boomerang(x, y, s, 0.1), {fill: col, line: 0, grain: 0.2, off: [0, 0], alpha: 0.55});}

// tarjetas, medallones, sellos, lupas
function tag(ctx: any, t: number, t0: number, str: string, x: number, y: number, o: any = {}) {
  const k = pop(t, t0); if (k <= 0) return null;
  const px = o.px || 44, font = SANS(px, 600);
  const w = measure(ctx, str, font, 1) + (o.icon ? 116 : 70), h = px * 1.75;
  const X = o.align === 'right' ? x - w : o.align === 'center' ? x - w / 2 : x;
  ctx.save(); ctx.translate(X + w / 2, y + h / 2); ctx.scale(k, k); ctx.rotate(o.rot || 0); ctx.translate(-(X + w / 2), -(y + h / 2));
  shape(ctx, rrect(X, y, w, h, 16), {fill: o.fill || PAL.white, line: 4, seed: 710 + (o.seed || 0), grain: 0.15, off: [7, 6]});
  if (o.icon === 'ok') {shape(ctx, ellipse(X + 46, y + h / 2, 26, 26, 24), {fill: PAL.teal, line: 3, seed: 711, grain: 0.1}); ink(ctx, [[X + 33, y + h / 2], [X + 43, y + h / 2 + 11], [X + 61, y + h / 2 - 12]], 6, {seed: 712, taper: false});}
  else if (o.icon === 'no') {shape(ctx, ellipse(X + 46, y + h / 2, 26, 26, 24), {fill: TOMATE, line: 3, seed: 713, grain: 0.1}); ink(ctx, [[X + 35, y + h / 2 - 11], [X + 57, y + h / 2 + 11]], 6, {seed: 714, taper: false}); ink(ctx, [[X + 57, y + h / 2 - 11], [X + 35, y + h / 2 + 11]], 6, {seed: 715, taper: false});}
  else if (o.icon === 'star') star(ctx, X + 44, y + h / 2, 20, {n: 8, inner: 0.42, fill: PAL.mustard, off: [0, 0], rot: t * 0.6});
  text(ctx, str, X + (o.icon ? 86 : 35), y + h / 2 + px * 0.36, {font, fill: o.color || PAL.ink, track: 1});
  ctx.restore();
  return {x: X, y, w, h};
}
function medallon(ctx: any, t: number, t0: number, x: number, y: number, label: string, col: string, r = 92, o: any = {}) {
  const k = pop(t, t0, 0.26); if (k <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(k * (o.pulso || 1), k * (o.pulso || 1)); ctx.rotate((1 - k) * 0.4);
  star(ctx, 0, 0, r * 1.22, {n: 16, inner: 0.84, fill: PAL.white, off: [0, 0], rot: 0.2});
  shape(ctx, ellipse(0, 0, r, r, 64), {fill: col, line: 5, seed: 730 + label.length, grain: 0.3});
  const px = Math.round(r * (label.length > 2 ? 0.62 : 1.1));
  text(ctx, label, 0, px * 0.36, {font: SLAB(px), fill: PAL.ink, plate: PAL.white, off: [5, 5], align: 'center'});
  ctx.restore();
}
function sello(ctx: any, t: number, t0: number, str: string, x: number, y: number, o: any = {}) {
  if (t < t0) return;
  const u = seg(t, t0, t0 + 0.16), k = lerp(1.9, 1, eo(u)), a = Math.min(1, u * 3);
  const px = o.px || 92, font = SLAB(px), w = measure(ctx, str, font, 2) + 70, h = px * 1.45, col = o.col || TOMATE;
  ctx.save(); ctx.globalAlpha = a * 0.93; ctx.translate(x, y); ctx.rotate(o.rot ?? -0.12); ctx.scale(k, k);
  ink(ctx, rrect(-w / 2, -h / 2, w, h, 14), 9, {closed: true, color: col, seed: 740, breaks: 0.2, wob: 0.5});
  ink(ctx, rrect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 8), 3.5, {closed: true, color: col, seed: 741, breaks: 0.3});
  text(ctx, str, 0, px * 0.36, {font, fill: col, align: 'center', track: 2});
  // tinta que no agarró
  ctx.globalCompositeOperation = 'destination-out';
  for (let i = 0; i < 26; i++) {const hx = ((i * 97) % 53) / 53 - 0.5, hy = ((i * 61) % 29) / 29 - 0.5; ctx.beginPath(); ctx.ellipse(hx * w, hy * h, 4 + (i % 5) * 3, 2 + (i % 3), 0.2, 0, TAU); ctx.fill();}
  ctx.restore();
}
function lupa(ctx: any, t: number, t0: number, cx: number, cy: number, r: number, inner: (c: any) => void, fondo: string, guia?: number[], fin = 99) {
  const k = back(seg(t, t0, t0 + 0.32), 1.5) * (1 - ss(seg(t, fin, fin + 0.25))); if (k <= 0.01) return;
  const R = r * k;
  if (guia) {const a = Math.atan2(guia[1] - cy, guia[0] - cx); dashed(ctx, [[cx + Math.cos(a) * (R + 16), cy + Math.sin(a) * (R + 16)], guia], 5, 16, 11, -t * 40, PAL.ink, clamp(k)); shape(ctx, ellipse(guia[0], guia[1], 10, 10, 12), {fill: PAL.ink, line: 0, off: [0, 0], grain: 0});}
  shape(ctx, ellipse(cx, cy, R + 18, R + 18, 72), {fill: PAL.white, line: 5, seed: 720, grain: 0.15, breaks: 0.05});
  ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, R, 0, TAU); ctx.clip();
  ctx.fillStyle = fondo; ctx.fillRect(cx - R, cy - R, 2 * R, 2 * R);
  ctx.translate(cx, cy); ctx.scale(k, k); inner(ctx); ctx.restore();
  ink(ctx, ellipse(cx, cy, R, R, 72), 5, {closed: true, seed: 721, breaks: 0.1});
}
function numero(ctx: any, t: number, t0: number, str: string, x: number, y: number, px: number, o: any = {}) {
  const k = pop(t, t0, 0.3); if (k <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(o.rot || 0);
  if (o.rayos) rays(ctx, 0, -px * 0.35, 28, px * 1.6, PAL.white, {rot: t * 0.15, alpha: 0.35});
  text(ctx, str, 0, 0, {font: SLAB(px), fill: o.fill || PAL.ink, plate: o.plate || PAL.white, off: [8, 8], align: 'center', track: 2});
  ctx.restore();
}
function kicker(ctx: any, t: number, t0: number, str: string, x: number, y: number, px: number, o: any = {}) {
  const u = eo(seg(t, t0, t0 + (o.d || 0.5))); if (u <= 0) return;
  const font = KICK(px), w = measure(ctx, str, font) + 40;
  ctx.save(); ctx.beginPath(); const X = x - w / 2; ctx.rect(X - 20, y - px * 1.2, w * u + 20, px * 1.8); ctx.clip();
  text(ctx, str, x, y, {font, fill: o.fill || PAL.coral, plate: o.plate || PAL.ink, off: [4, 4], align: 'center'});
  ctx.restore();
}
function burbuja(ctx: any, t: number, t0: number, str: string, x: number, y: number, cola: number[], o: any = {}) {
  const k = pop(t, t0); if (k <= 0) return;
  const px = o.px || 66, font = o.font || KICK(px), w = measure(ctx, str, font) + 80, h = px * 1.7;
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y);
  const pts = [...rrect(x - w / 2, y - h / 2, w, h, h / 2)];
  shape(ctx, [[x - 30, y + h / 2 - 6], [cola[0], cola[1]], [x + 20, y + h / 2 - 6]], {fill: PAL.white, line: 4, seed: 750, grain: 0.1, off: [6, 5]});
  shape(ctx, pts, {fill: PAL.white, line: 4.5, seed: 751, grain: 0.1, off: [6, 5]});
  text(ctx, str, x, y + px * 0.34, {font, fill: o.fill || PAL.ink, align: 'center'});
  ctx.restore();
}
const corazonPts = (cx: number, cy: number, r: number) => spline([[0, -0.42], [0.38, -0.92], [0.98, -0.62], [0.88, 0.08], [0, 0.98], [-0.88, 0.08], [-0.98, -0.62], [-0.38, -0.92]].map(([x, y]) => [cx + x * r, cy + y * r]), true, 8);
function corazon(ctx: any, t: number, cx: number, cy: number, r: number, calor: number) {
  if (calor > 0.02) {rays(ctx, cx, cy, 26, r * (1.6 + 0.5 * calor), PAL.mustard, {rot: t * 0.25, alpha: 0.55 * calor, r0: r * 0.6}); for (let i = 0; i < 4; i++) sparkle(ctx, cx + Math.cos(i * 1.7 + 0.4) * r * 1.5, cy + Math.sin(i * 1.7 + 0.4) * r * 1.3, 18 * calor * (0.8 + 0.3 * wave(t, 1.3, i / 4)), {fill: PAL.white, rot: i});}
  const col = calor > 0.5 ? PAL.coral : '#B8ACA0', colD = calor > 0.5 ? PAL.coralD : '#93877C';
  shape(ctx, corazonPts(cx, cy, r), {fill: col, line: 5, seed: 760, grain: 0.3, shade: [{pts: corazonPts(cx + r * 0.22, cy + r * 0.16, r * 0.9), color: colD, alpha: 0.45}]});
  shape(ctx, ellipse(cx - r * 0.45, cy - r * 0.45, r * 0.16, r * 0.1, 10, 0, TAU, -0.6), {fill: PAL.white, line: 0, off: [0, 0], grain: 0, alpha: 0.8});
}
function cerebro(ctx: any, cx: number, cy: number, s: number, col = PAL.pink) {
  shape(ctx, kidney(cx, cy, s, 0.05), {fill: col, line: 4.5, seed: 770, grain: 0.3, shade: [{pts: kidney(cx + s * 0.18, cy + s * 0.14, s * 0.9, 0.05), color: PAL.pinkD, alpha: 0.4}]});
  const g = [[[-0.7, -0.1], [-0.4, -0.3], [-0.2, 0.0]], [[-0.1, -0.35], [0.2, -0.2], [0.3, 0.1]], [[0.4, -0.2], [0.7, -0.05], [0.6, 0.25]], [[-0.6, 0.25], [-0.3, 0.2], [0.0, 0.35]]];
  g.forEach((p, i) => ink(ctx, spline(p.map(([x, y]) => [cx + x * s, cy + y * s]), false, 6), 3.4, {seed: 771 + i}));
}
function tijeras(ctx: any, x: number, y: number, s: number, ab: number, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  [-1, 1].forEach((sg, i) => {
    ctx.save(); ctx.rotate(sg * ab);
    shape(ctx, [[0, -6 * sg], [110, -3 * sg], [118, 0], [0, 6 * sg]], {fill: PAL.chrome, line: 3.5, seed: 780 + i, grain: 0.1});
    shape(ctx, ellipse(-46, 14 * sg, 30, 20, 20, 0, TAU, 0.3 * sg), {fill: TOMATE, line: 3.5, seed: 782 + i, grain: 0.2});
    shape(ctx, ellipse(-46, 14 * sg, 15, 9, 14, 0, TAU, 0.3 * sg), {fill: PAL.white, line: 2.5, seed: 784 + i, grain: 0, off: [0, 0]});
    ctx.restore();
  });
  shape(ctx, ellipse(0, 0, 7, 7, 10), {fill: PAL.ink, line: 0, off: [0, 0], grain: 0});
  ctx.restore();
}
function marco(ctx: any, cx: number, cy: number, rx: number, ry: number, fondo: string, inner: (c: any) => void, k = 1) {
  if (k <= 0) return;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-cx, -cy);
  shape(ctx, ellipse(cx, cy, rx + 22, ry + 22, 60), {fill: PAL.mustard, line: 4.5, seed: 790, grain: 0.35, shade: [{pts: ellipse(cx + 10, cy + 12, rx + 22, ry + 22, 40), color: PAL.mustardD, alpha: 0.5}]});
  ctx.save(); ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, TAU); ctx.clip(); ctx.fillStyle = fondo; ctx.fillRect(cx - rx, cy - ry, rx * 2, ry * 2); inner(ctx); ctx.restore();
  ink(ctx, ellipse(cx, cy, rx, ry, 60), 4, {closed: true, seed: 791, breaks: 0.1});
  ctx.restore();
}
// retrato de busto: la persona dibujada a tamaño natural recortada en el óvalo
const busto = (c: any, face = 'happy', view = 'front', s = 1.25, look = [0, 0]) => (ctx: any, cx: number, cy: number) =>
  drawPerson(ctx, {x: cx, y: cy + 500 * s, s, view, c, face, shadow: false, look, armB: {a1: 1.9, a2: 1.7}, armF: {a1: 1.24, a2: 1.45}});

// puerta con marco (abierta: hoja girada hacia fuera a la derecha)
function puerta(ctx: any, x: number, fy: number, w: number, h: number, abierta: number, o: any = {}) {
  const x0 = x - w / 2, y0 = fy - h;
  shape(ctx, rect(x0 - 34, y0 - 34, w + 68, h + 34), {fill: PAL.white, line: 4.5, seed: 800, grain: 0.25, shade: [{pts: rect(x0 + w, y0 - 34, 34, h + 34), color: PAL.paperD}]});
  if (abierta > 0) {
    shape(ctx, rect(x0, y0, w, h), {fill: o.dentro || '#3B4766', line: 3.5, seed: 801, grain: 0.3, shade: [{pts: rect(x0, y0, w, 60), color: '#2A3350', alpha: 0.8}]});
    const lw = w * 0.42 * abierta;
    shape(ctx, [[x0 + w, y0], [x0 + w + lw, y0 - 40], [x0 + w + lw, fy + 40], [x0 + w, fy]], {fill: PAL.teal, line: 4, seed: 802, grain: 0.35, shade: [{pts: [[x0 + w + lw * 0.55, y0 - 60], [x0 + w + lw + 10, y0 - 60], [x0 + w + lw + 10, fy + 60], [x0 + w + lw * 0.55, fy + 60]], color: PAL.tealD, alpha: 0.6}]});
  } else {
    const sx = o.sacude || 0;
    ctx.save(); ctx.translate(sx, 0);
    shape(ctx, rect(x0, y0, w, h), {fill: PAL.teal, line: 4, seed: 803, grain: 0.35, shade: [{pts: rect(x0 + w * 0.72, y0, w * 0.28, h), color: PAL.tealD, alpha: 0.5}]});
    [[0.12, 0.08, 0.76, 0.36], [0.12, 0.52, 0.76, 0.4]].forEach(([a, b, c2, d], i) => ink(ctx, rrect(x0 + w * a, y0 + h * b, w * c2, h * d, 10), 3.5, {closed: true, seed: 804 + i, breaks: 0.25, color: PAL.tealDD}));
    shape(ctx, ellipse(x0 + w * 0.84, y0 + h * 0.52, 15, 15, 16), {fill: PAL.mustard, line: 3, seed: 806, grain: 0.1});
    if (o.mirilla) {shape(ctx, ellipse(x, o.mirilla, 20, 20, 20), {fill: PAL.mustard, line: 3.5, seed: 807, grain: 0.1}); shape(ctx, ellipse(x, o.mirilla, 9, 9, 14), {fill: PAL.ink, line: 0, seed: 808, grain: 0, off: [0, 0]});}
    ctx.restore();
  }
}

// cabeza grande de perfil (tú, mostaza) para el diagrama: puntos a escala k pero con la línea a tamaño natural
const HX = 400, HY = 2620, HK = 4;
const P = (x: number, y: number) => [HX + x * HK, HY + y * HK];
const OREJA = P(-22, -470), OJO = P(30, -492), M1 = P(-26, -526), M2 = P(-2, -470);
function cabezaGrande(ctx: any, t: number, o: any = {}) {
  const c = RP.tu;
  shape(ctx, [P(-34, -428), P(26, -428), P(30, -372), P(-40, -372)], {fill: PAL.skin, line: 4.5, seed: 810, grain: 0.15, breaks: 0.2});
  shape(ctx, [P(-70, -380), P(40, -380), P(60, -360), P(-90, -360)], {fill: c.top, line: 4.5, seed: 811, grain: 0.3});
  const chain = [[48, -490], [46, -512], [30, -540], [-8, -552], [-46, -536], [-60, -496], [-56, -454], [-36, -424], [-4, -410], [24, -412], [40, -424], [44, -442], [50, -458]];
  shape(ctx, [...spline(chain.map(([x, y]) => P(x, y)), false, 8), P(94, -470)], {fill: PAL.skin, line: 5, seed: 812, grain: 0.15, breaks: 0.12});
  shape(ctx, spline([[-62, -470], [-60, -530], [-20, -560], [32, -556], [52, -524], [28, -522], [0, -514], [-30, -500], [-46, -466]].map(([x, y]) => P(x, y)), true, 8), {fill: c.hair, line: 0, seed: 813, grain: 0.3});
  shape(ctx, ellipse(OREJA[0], OREJA[1], 9 * HK, 15 * HK, 20), {fill: PAL.skin, line: 4.5, seed: 814, grain: 0.1});
  ink(ctx, spline([P(-24, -478), P(-18, -470), P(-24, -462)], false, 6), 3.5, {seed: 815});
  const bl = o.blink ? 1 : 0;
  if (bl) ink(ctx, [[OJO[0] - 24, OJO[1]], [OJO[0] + 24, OJO[1]]], 5, {seed: 816, taper: false});
  else {shape(ctx, ellipse(OJO[0], OJO[1], 20, 32, 16), {fill: PAL.ink, line: 0, grain: 0, off: [0, 0]}); shape(ctx, ellipse(OJO[0] + 5, OJO[1] - 11, 6, 8, 10), {fill: PAL.white, line: 0, grain: 0, off: [0, 0]});}
  ink(ctx, [[OJO[0] - 32, OJO[1] - 64], [OJO[0] + 32, OJO[1] - 72]], 5, {seed: 817});
  ink(ctx, spline([P(20, -434), P(32, -428), P(42, -436)], false, 6), 4.5, {seed: 818});
  // ventana al cerebro
  cerebro(ctx, HX - 20, HY - 512 * HK, 150, o.cerebroCol || PAL.pink);
}

// ---------- coche de los 50, teléfono de disco, mesita, torre ----------
function coche(ctx: any, x: number, fy: number, s: number, col: string, conductor?: (c: any) => void) {
  ctx.save(); ctx.translate(x, fy); ctx.scale(s, s);
  shape(ctx, spline([[-230, -40], [-220, -110], [-120, -120], [-70, -190], [90, -190], [140, -120], [230, -100], [240, -40], [200, -30], [-200, -30]], true, 6), {fill: col, line: 4.5, seed: 820, grain: 0.35, shade: [{pts: rect(-260, -80, 520, 60), color: PAL.blueD, alpha: 0.5}]});
  shape(ctx, spline([[-55, -125], [-40, -175], [20, -175], [20, -125]], true, 4), {fill: PAL.blueL, line: 3.5, seed: 821, grain: 0.1});
  const vent = spline([[40, -125], [40, -175], [80, -175], [120, -125]], true, 4);
  shape(ctx, vent, {fill: PAL.blueL, line: 3.5, seed: 822, grain: 0.1});
  if (conductor) {ctx.save(); T.path(ctx, vent); ctx.clip(); conductor(ctx); ctx.restore(); ink(ctx, vent, 3.5, {closed: true, seed: 829, breaks: 0.1});}
  ink(ctx, [[-230, -62], [240, -62]], 6, {seed: 823, color: PAL.chromeD, taper: false});
  [-140, 140].forEach((wx, i) => {shape(ctx, ellipse(wx, -30, 46, 46, 30), {fill: PAL.ink, line: 0, seed: 824 + i, grain: 0.1, off: [0, 0]}); shape(ctx, ellipse(wx, -30, 20, 20, 20), {fill: PAL.chrome, line: 3, seed: 826 + i, grain: 0});});
  shape(ctx, ellipse(226, -90, 12, 10, 12), {fill: PAL.mustardL, line: 3, seed: 828, grain: 0});
  ctx.restore();
}
function farola(ctx: any, x: number, fy: number) {
  shape(ctx, rect(x - 9, fy - 520, 18, 520), {fill: PAL.ink, line: 0, seed: 830, grain: 0.2, off: [0, 0]});
  shape(ctx, spline([[x - 50, fy - 520], [x, fy - 580], [x + 50, fy - 520]], true, 6), {fill: PAL.mustard, line: 4, seed: 831, grain: 0.3});
}
function telefono(ctx: any, x: number, y: number, s: number, descolgado: number, temblor: number) {
  ctx.save(); ctx.translate(x + temblor, y); ctx.scale(s, s);
  shape(ctx, spline([[-120, 0], [-100, -110], [-60, -130], [60, -130], [100, -110], [120, 0]], true, 6), {fill: PAL.coral, line: 4.5, seed: 840, grain: 0.35, shade: [{pts: rect(30, -140, 110, 150), color: PAL.coralD, alpha: 0.5}]});
  shape(ctx, ellipse(0, -60, 58, 44, 40), {fill: PAL.white, line: 4, seed: 841, grain: 0.1});
  for (let i = 0; i < 10; i++) {const a = -2.5 + i * 0.5; shape(ctx, ellipse(Math.cos(a) * 38, -60 + Math.sin(a) * 28, 7, 6, 10), {fill: PAL.ink, line: 0, seed: 842 + i, grain: 0, off: [0, 0]});}
  shape(ctx, ellipse(0, -60, 14, 11, 14), {fill: PAL.coral, line: 2.5, seed: 853, grain: 0});
  if (descolgado < 1) {
    ctx.save(); ctx.translate(0, -150 - descolgado * 40); ctx.rotate(descolgado * 0.3);
    shape(ctx, spline([[-130, -10], [-100, -30], [100, -30], [130, -10], [136, 20], [96, 22], [86, 4], [-86, 4], [-96, 22], [-136, 20]], true, 6), {fill: PAL.coral, line: 4.5, seed: 854, grain: 0.3});
    ctx.restore();
  }
  ctx.restore();
}
function mesita(ctx: any, x: number, fy: number) {
  [[-70, 14], [0, 0], [70, -14]].forEach(([dx, a], i) => ink(ctx, [[x + dx * 0.8, fy - 250], [x + dx * 1.15, fy]], 7, {seed: 860 + i, taper: false}));
  shape(ctx, T.kidney(x, fy - 262, 150, 0), {fill: PAL.tealD, line: 4.5, seed: 863, grain: 0.3});
}
function torre(ctx: any, x: number, fy: number, h: number, col: string) {
  const L = spline([[x - h * 0.32, fy], [x - h * 0.12, fy - h * 0.45], [x - h * 0.03, fy - h * 0.86], [x, fy - h]], false, 8);
  const R = L.map(([px, py]: number[]) => [2 * x - px, py]);
  shape(ctx, [...L, ...R.reverse()], {fill: col, line: 0, grain: 0.25, off: [0, 0], alpha: 0.75});
  shape(ctx, spline([[x - h * 0.2, fy], [x, fy - h * 0.2], [x + h * 0.2, fy]], false, 8), {fill: '#00000000', line: 0});
  ctx.save(); ctx.globalCompositeOperation = 'destination-out'; ctx.beginPath(); ctx.ellipse(x, fy, h * 0.16, h * 0.2, 0, Math.PI, TAU); ctx.fill(); ctx.restore();
  [0.32, 0.6].forEach((f, i) => shape(ctx, rect(x - h * (0.26 - f * 0.2), fy - h * f - 10, h * (0.52 - f * 0.4), 18), {fill: col, line: 0, seed: 870 + i, grain: 0.2, off: [0, 0]}));
}

// ---------- personas en escena (poses en dos) ----------
const parpadeo = (t: number, seed = 0) => {const u = (t + seed * 1.37) % 3.1; return u > 2.95 ? 1 : 0;};

// ================== ESCENAS ==================
// 0 — gancho: la puerta, mamá saluda; «es una impostora»
function e0(ctx: any, t: number) {
  const z = lerp(1.0, 1.07, ss(seg(t, 0, corte(1)))), fy = 1230;
  ctx.save(); cam(ctx, 560, 990, z);
  sala(ctx, PAL.blueL, PAL.blue, fy);
  nube(ctx, 150, 420, 90, PAL.white); nube(ctx, 960, 330, 70, PAL.white);
  puerta(ctx, 650, fy, 330, 640, 1);
  const saluda = t < kw(0, 'seguro');
  drawPerson(ctx, {x: 650, y: fy, s: 1.02, view: 'front', c: RP.mama, face: t > kw(0, 'impostora') ? 'sospecha' : 'happy', blink: parpadeo(t),
    armF: saluda ? {a1: -0.75 + 0.18 * wave(t, 1.6), a2: -1.45 + 0.25 * wave(t, 1.6, 0.25)} : {a1: 1.36, a2: 1.5}, handF: 'open'});
  drawPerson(ctx, {x: 300, y: 1560, s: 1.45, view: 'back', c: RP.tu, armB: {a1: 1.9, a2: 1.75}, armF: t > kw(0, 'idéntica') ? {a1: 1.0, a2: 0.6} : {a1: 1.3, a2: 1.55}});
  ctx.restore();
  kicker(ctx, t, -1, 'Imagina…', 540, 330, 104, {d: 0.01});
  burbuja(ctx, t, kw(0, 'madre') - 0.1, '¿Mamá?', 300, 560, [330, 700], {px: 72});
  const faceMama = busto(RP.mama, t > kw(0, 'impostora') ? 'sospecha' : 'happy', 'front', 2.4);
  lupa(ctx, t, kw(0, 'seguro'), 800, 600, 170, (c: any) => faceMama(c, 0, -50), PAL.tealDD, [660, 760]);
  if (t > kw(0, 'seguro')) [[-1, 0], [1, 0.4], [0.2, 1]].forEach(([a, d], i) => {const k = pop(t, kw(0, 'seguro') + 0.3 + i * 0.12); if (k > 0) text(ctx, '?', 800 + Math.cos(a * 2) * 210, 440 + d * 60 + i * 40, {font: SLAB(80 * k), fill: PAL.ink, plate: PAL.white, off: [4, 4], align: 'center', rot: a * 0.3});});
  if (t < kw(0, 'impostora')) tag(ctx, t, kw(0, 'idéntica'), 'IDÉNTICA', 790, 820, {icon: 'ok', align: 'center', px: 46});
  if (t > kw(0, 'impostora') - 0.05) {const k = pop(t, kw(0, 'impostora') - 0.05, 0.2); star(ctx, 800, 600, 260 * k, {n: 14, inner: 0.7, fill: AMAR, off: [0, 0], rot: 0.1, alpha: 0.9});
    lupa(ctx, 99, 0, 800, 600, 170, (c: any) => faceMama(c, 0, -50), PAL.tealDD);}
  sello(ctx, t, kw(0, 'impostora'), 'IMPOSTORA', 690, 850, {px: 78, rot: -0.14});
}

// 1 — título: síndrome de Capgras
function e1(ctx: any, t: number) {
  const fy = 1240;
  sala(ctx, PAL.mustard, PAL.mustardD, fy);
  rays(ctx, 540, 760, 30, 1500, PAL.white, {rot: t * 0.06, alpha: 0.22});
  const gente = [RP.madre, RP.padre, RP.joven, RP.madame, RP.marido, RP.doc2, RP.tu];
  gente.forEach((c: any, i: number) => {const k = pop(t, kw(1, 'personas') - 0.25 + i * 0.07); if (k <= 0) return;
    ctx.save(); const x = 110 + i * 143; ctx.translate(x, fy); ctx.scale(1, k); ctx.translate(-x, -fy);
    drawPerson(ctx, {x, y: fy, s: 0.42, view: 'front', c, face: i === 3 ? 'sospecha' : 'neutral', blink: parpadeo(t, i)}); ctx.restore();});
  tag(ctx, t, kw(1, 'verdad'), 'PASA DE VERDAD', 540, 470, {icon: 'star', align: 'center', px: 46, rot: -0.03});
  kicker(ctx, t, kw(1, 'llama') - 0.1, 'Se llama…', 540, 640, 92, {fill: PAL.coral});
  numero(ctx, t, kw(1, 'sindrome'), 'SÍNDROME', 540, 800, 128, {plate: PAL.white});
  numero(ctx, t, kw(1, 'capgras'), 'DE CAPGRAS', 540, 960, 120, {plate: PAL.coral});
  for (let i = 0; i < 5; i++) {const k = pop(t, kw(1, 'capgras') + 0.1 + i * 0.06); if (k > 0) sparkle(ctx, [120, 960, 200, 880, 540][i], [700, 690, 1040, 1060, 560][i], 34 * k * (0.8 + 0.2 * wave(t, 1.2, i / 5)), {fill: PAL.white, rot: i});}
  medallon(ctx, t, corte(2) - 0.42, 540, 1110, '1923', PAL.teal, 100);
}

// 2 — 1923, dos psiquiatras franceses, caso nº 1: Madame M.
function e2(ctx: any, t: number) {
  const fy = 1240, z = lerp(1.04, 1.0, ss(seg(t, corte(2), corte(2) + 2)));
  ctx.save(); cam(ctx, 540, 960, z);
  sala(ctx, PAL.tealL, PAL.teal, fy);
  nube(ctx, 180, 560, 80, PAL.white); nube(ctx, 820, 470, 60, PAL.white);
  const escribe = t > kw(2, 'describieron');
  drawPerson(ctx, {x: 190, y: fy, s: 0.98, view: 'q', c: RP.doc1, face: 'focus', blink: parpadeo(t, 1),
    armF: t > kw(2, 'caso') ? {a1: -0.35, a2: -0.2} : {a1: 1.3, a2: 1.52}, handF: t > kw(2, 'caso') ? 'point' : 'open'});
  drawPerson(ctx, {x: 410, y: fy, s: 1.0, view: 'q', c: RP.doc2, face: 'neutral', blink: parpadeo(t, 2),
    armB: {a1: 0.9, a2: -0.9}, handB: 'grip', prop: {kind: 'libreta', hand: 'B', dx: 28, dy: -20, rot: -0.25},
    armF: escribe ? {a1: 1.0, a2: -0.6 + 0.25 * wave(t, 2.2)} : {a1: 1.3, a2: 1.52}, handF: 'grip'});
  ctx.restore();
  numero(ctx, t, kw(2, '1923') - 0.05, '1923', 540, 520, 200, {plate: PAL.white, rayos: true});
  tag(ctx, t, kw(2, 'psiquiatras'), '2 PSIQUIATRAS', 60, 620, {icon: 'star', px: 42});
  tag(ctx, t, kw(2, 'franceses'), 'PARÍS', 60, 712, {icon: 'star', px: 42, rot: 0.02});
  // ficha del caso nº 1
  const k = pop(t, kw(2, 'caso') - 0.05, 0.3);
  if (k > 0) {
    ctx.save(); ctx.translate(800, 860); ctx.scale(k, k); ctx.rotate(0.04); ctx.translate(-800, -860);
    shape(ctx, rect(600, 640, 400, 470), {fill: PAL.white, line: 4.5, seed: 880, grain: 0.2, off: [9, 8]});
    shape(ctx, rect(600, 610, 160, 40), {fill: PAL.mustardL, line: 4, seed: 881, grain: 0.2});
    text(ctx, 'CASO Nº 1', 800, 712, {font: SLAB(56), fill: PAL.ink, plate: PAL.coralL, off: [4, 4], align: 'center'});
    marco(ctx, 800, 880, 110, 130, PAL.blueL, (c: any) => busto(RP.madame, 'sospecha', 'front', 1.0)(c, 800, 870), pop(t, kw(2, 'madame') - 0.05));
    if (t > kw(2, 'madame')) text(ctx, 'MADAME M.', 800, 1080, {font: SANS(46, 600), fill: PAL.ink, align: 'center', track: 3});
    ctx.restore();
  }
}

// 3 — los dobles sustituyen a su marido… y a otras personas
function e3(ctx: any, t: number) {
  const fy = 1240, t0 = kw(3, 'dobles');
  ctx.save(); cam(ctx, 540, 960, lerp(1.03, 1.0, ss(seg(t, corte(3), corte(4)))));
  sala(ctx, PAL.pink, PAL.pinkD, fy);
  // retratos de otras personas en la pared
  const otras = [RP.madre, RP.padre, RP.joven];
  otras.forEach((c: any, i: number) => {const kk = pop(t, kw(3, 'personas') - 0.1 + i * 0.12); const x = 470 + i * 220;
    marco(ctx, x, 540, 70, 84, PAL.white, (g: any) => busto(c, 'neutral', 'front', 0.75)(g, x, 545), kk);
    if (t > kw(3, 'conocia') - 0.1) sello(ctx, t, kw(3, 'conocia') - 0.1 + i * 0.1, 'DOBLE', x, 612, {px: 38, rot: -0.2});});
  drawPerson(ctx, {x: 130, y: fy, s: 0.98, view: 'q', c: RP.madame, face: 'sospecha', blink: parpadeo(t),
    armF: t > t0 ? {a1: -0.25, a2: -0.12} : {a1: 1.3, a2: 1.52}, handF: 'point'});
  for (let i = 0; i < 4; i++) {
    const x = 400 + i * 190, k = i === 0 ? 1 : pop(t, t0 + 0.05 + i * 0.16, 0.24); if (k <= 0) continue;
    ctx.save(); ctx.translate(x, fy); ctx.scale(k, k); ctx.translate(-x, -fy);
    drawPerson(ctx, {x, y: fy, s: 0.86, view: 'front', c: RP.marido, face: 'neutral', blink: parpadeo(t, i * 0.3)});
    ctx.restore();
    if (i > 0 && k > 0) {const q = pop(t, t0 + 0.2 + i * 0.16); if (q > 0) text(ctx, '?', x, 715, {font: SLAB(64 * q), fill: PAL.ink, plate: PAL.white, off: [4, 4], align: 'center'});}
  }
  ctx.restore();
  tag(ctx, t, kw(3, 'marido') - 0.1, '¿SU MARIDO?', 690, 1090, {icon: 'star', align: 'center', px: 46, rot: -0.03});
  kicker(ctx, t, kw(3, 'dobles') - 0.15, 'Unos dobles…', 540, 400, 88, {fill: PAL.plum});
}

// 4–7 y 10 — el diagrama: cara → paso 1 (es mamá) y paso 2 (cariño)
const CARD1 = [60, 1110], HEART = [850, 1185];
const CABLE1 = spline([M1, [170, 640], [100, 900], [180, 1110]], false, 10);
const CABLE2 = spline([M2, [470, 860], [620, 1040], [780, 1150]], false, 10);
const VOZ = spline([OREJA, [250, 880], [300, 1050], [520, 1080], [700, 1140], [790, 1190]], false, 12);
const CORTE = 0.55; // punto del cable 2 donde lo cortan
function tablero(ctx: any, t: number, i: number) {
  sala(ctx, LAVANDA, LAVANDAD, 1600);
  for (let k = 0; k < 9; k++) sparkle(ctx, 80 + (k * 211) % 920, 360 + (k * 137) % 1100, 14, {fill: PAL.white, alpha: 0.6, rot: k});
  // retrato de mamá que mira la cabeza
  const kp = i === 4 ? pop(t, kw(4, 'cara') - 0.1) : 1;
  marco(ctx, 880, 470, 110, 135, PAL.blueL, (c: any) => busto(RP.mama, 'happy', 'front', 1.05)(c, 880, 460), kp);
  if (kp > 0) dashed(ctx, [[OJO[0] + 30, OJO[1] - 10], [760, 500]], 5, 14, 10, -t * 50, PAL.ink, clamp(kp));
  cabezaGrande(ctx, t, {blink: parpadeo(t, 3)});
  const tc1 = i >= 5 ? kw(5, 'una') : 99, tc2 = i >= 5 ? kw(5, 'otra') : 99;
  const cortado = i >= 6 ? t > kw(6, 'no') : false, desde10 = i >= 10;
  // cable 1 (reconocer la cara)
  const u1 = i >= 6 ? 1 : eo(seg(t, tc1, tc1 + 0.6));
  if (u1 > 0) {ink(ctx, subpath(CABLE1, u1), 11, {seed: 900, taper: false, wob: 0.1}); ink(ctx, subpath(CABLE1, u1), 5, {seed: 901, taper: false, wob: 0.1, color: PAL.teal});}
  // cable 2 (el cariño): cortado en el Capgras
  const u2 = i >= 6 ? 1 : eo(seg(t, tc2, tc2 + 0.6));
  if (u2 > 0) {
    if (!cortado) {ink(ctx, subpath(CABLE2, u2), 11, {seed: 902, taper: false, wob: 0.1}); ink(ctx, subpath(CABLE2, u2), 5, {seed: 903, taper: false, wob: 0.1, color: PAL.coral});}
    else {const sep = 0.03 + 0.02 * eo(seg(t, kw(6, 'no'), kw(6, 'no') + 0.3));
      ink(ctx, subpath(CABLE2, CORTE - sep), 11, {seed: 902, taper: false, wob: 0.1}); ink(ctx, subpath(CABLE2, CORTE - sep), 5, {seed: 903, taper: false, wob: 0.1, color: PAL.coral});
      const resto = subpath([...CABLE2].reverse(), 1 - CORTE - sep); ink(ctx, resto, 11, {seed: 904, taper: false, wob: 0.1}); ink(ctx, resto, 5, {seed: 905, taper: false, wob: 0.1, color: '#B8ACA0'});}
  }
  // camino de la voz (escena 10): se dibuja por otro carril, con estrellas y puntos
  if (desde10) {
    const uv = eo(seg(t, kw(10, 'voz') - 0.1, kw(10, 'camino') + 0.1));
    dashed(ctx, VOZ, 9, 26, 14, -t * 60, PAL.ink, uv);
    for (let k = 1; k < 9; k++) {const f = k / 9; if (uv < f) break; const p = pointAt(VOZ, f); sparkle(ctx, p.x + Math.sin(k * 2.1) * 34, p.y + Math.cos(k * 1.7) * 30, 16, {fill: k % 2 ? PAL.white : PAL.mustard, rot: k});}
    if (uv > 0.02) {const p = pointAt(VOZ, uv); shape(ctx, ellipse(p.x, p.y, 15, 15, 14), {fill: PAL.mustard, line: 3.5, seed: 906, grain: 0});}
    for (let k = 0; k < 3; k++) {const r = 40 + ((twos(t) * 70 + k * 30) % 90); ink(ctx, ellipse(OREJA[0] - 40, OREJA[1], r, r * 1.2, 30, 2.2, 4.1), 4, {seed: 907 + k, alpha: 1 - r / 130});}
  }
  // tarjeta 1 y corazón 2
  if (i >= 5) {
    const ok1 = i >= 6 && t > kw(6, 'funciona');
    tag(ctx, t, i === 5 ? kw(5, 'mama') - 0.1 : -1, 'ES MAMÁ', CARD1[0], CARD1[1], {icon: ok1 || i >= 7 ? 'ok' : 'star', px: 48, fill: PAL.white});
    if (i === 6) tag(ctx, t, kw(6, 'funciona'), 'FUNCIONA', 120, 1000, {px: 36, rot: -0.06, fill: PAL.tealL});
    const calor = desde10 ? eo(seg(t, kw(10, 'camino') - 0.1, kw(10, 'camino') + 0.4)) : i === 5 ? eo(seg(t, kw(5, 'calorcito') - 0.1, kw(5, 'calorcito') + 0.4)) : cortado ? 1 - eo(seg(t, kw(6, 'llega') - 0.1, kw(6, 'llega') + 0.4)) : 1;
    const kh = i === 5 ? pop(t, kw(5, 'otra') + 0.35) : 1;
    if (kh > 0) {ctx.save(); ctx.translate(HEART[0], HEART[1]); ctx.scale(kh, kh); ctx.translate(-HEART[0], -HEART[1]); corazon(ctx, t, HEART[0], HEART[1], 86, desde10 ? calor : Math.max(0, calor)); ctx.restore();}
    if (i === 5) tag(ctx, t, kw(5, 'carino') - 0.05, 'CARIÑO', 960, 1000, {icon: 'star', px: 44, align: 'right'});
    if (i === 6) tag(ctx, t, kw(6, 'llega'), 'NO LLEGA', 1010, 1000, {icon: 'no', px: 44, align: 'right', rot: 0.04});
    if (desde10) tag(ctx, t, kw(10, 'camino'), 'OTRO CAMINO', 1010, 990, {icon: 'ok', px: 44, align: 'right'});
  }
  // medallones ① ② sobre el cerebro
  const tm = i === 4 ? kw(4, 'partes') - 0.3 : -1;
  const p1 = i === 5 && t > tc1 && t < tc1 + 0.5 ? 1 + 0.12 * Math.sin((t - tc1) * 12) : 1, p2 = i === 5 && t > tc2 && t < tc2 + 0.5 ? 1 + 0.12 * Math.sin((t - tc2) * 12) : 1;
  medallon(ctx, t, tm, M1[0], M1[1], '1', PAL.teal, 54, {pulso: p1});
  medallon(ctx, t, tm + 0.25, M2[0], M2[1], '2', PAL.coral, 54, {pulso: p2});
  // tijeras que cortan el cable 2
  if (i === 6) {
    const tn = kw(6, 'no'), p = pointAt(CABLE2, CORTE), ent = eo(seg(t, kw(6, 'segunda') - 0.2, tn - 0.25)), ab = t < tn - 0.12 ? 0.45 * (0.6 + 0.4 * Math.abs(wave(t, 1.5))) : lerp(0.45, 0.02, eo(seg(t, tn - 0.12, tn)));
    if (ent > 0) tijeras(ctx, p.x + (1 - ent) * 400, p.y - 10, 1.7, ab, -0.5);
    if (t > tn) {const k = pop(t, tn, 0.18) * (1 - seg(t, tn + 0.3, tn + 0.6)); if (k > 0) star(ctx, p.x, p.y, 70 * k, {n: 10, inner: 0.5, fill: AMAR, off: [0, 0]});}
  }
  if (i === 4 && t > kw(4, 'falla') - 0.1) {const k = pop(t, kw(4, 'falla') - 0.1) * (1 - seg(t, kw(4, 'partes') - 0.6, kw(4, 'partes') - 0.3));
    if (k > 0) text(ctx, '?', HX - 20, HY - 470 * HK, {font: SLAB(170 * k), fill: PAL.ink, plate: PAL.white, off: [6, 6], align: 'center', rot: 0.1 * wave(t, 1)});}
}
function e4a7(i: number) {
  return (ctx: any, t: number) => {
    let cx = 540, cy = 900, z = 1;
    if (i === 4) {const u = eo(seg(t, corte(4), corte(4) + 1.6)); z = lerp(1.35, 1.0, u); cx = lerp(380, 540, u); cy = lerp(620, 900, u);}
    if (i === 6) {const u = eio(seg(t, kw(6, 'segunda') - 0.4, kw(6, 'segunda') + 0.3)); z = lerp(1.0, 1.05, u); cx = lerp(540, 580, u); cy = lerp(900, 930, u);}
    if (i === 10) {const u = eio(seg(t, corte(10), corte(10) + 1.4)); z = lerp(2.6, 1.0, u); cx = lerp(OREJA[0], 540, u); cy = lerp(OREJA[1], 900, u);
      ctx.save(); cam(ctx, cx, cy, z, lerp(-0.1, 0, u)); tablero(ctx, t, i); ctx.restore(); return;}
    ctx.save(); cam(ctx, cx, cy, z); tablero(ctx, t, i); ctx.restore();
    if (i === 4) kicker(ctx, t, kw(4, 'partes') - 0.4, '¡2 partes!', 560, 1250, 100, {fill: PAL.coral});
  };
}

// 7 — la ecuación: se parece + no siento nada = impostor
function e7(ctx: any, t: number) {
  bg(ctx, PAL.mustardL);
  rays(ctx, 540, 1180, 30, 1400, PAL.white, {rot: t * 0.05, alpha: 0.25});
  const ti = kw(7, 'impostor');
  if (t > ti - 0.05) star(ctx, 540, 1215, 250 * pop(t, ti - 0.05, 0.2), {n: 16, inner: 0.72, fill: PAL.white, off: [0, 0], rot: 0.1});
  kicker(ctx, t, corte(7) + 0.15, 'El cerebro concluye:', 540, 410, 72, {fill: PAL.coral});
  const k1 = pop(t, kw(7, 'parece') - 0.1);
  marco(ctx, 300, 610, 105, 125, PAL.blueL, (c: any) => busto(RP.mama, 'happy', 'front', 1.0)(c, 300, 600), k1);
  tag(ctx, t, kw(7, 'parece'), 'SE PARECE', 470, 570, {icon: 'ok', px: 48});
  if (t > kw(7, 'pero') - 0.1) text(ctx, '+', 540, 830, {font: SLAB(110 * pop(t, kw(7, 'pero') - 0.1)), fill: PAL.ink, plate: PAL.white, off: [5, 5], align: 'center'});
  const k2 = pop(t, kw(7, 'siento') - 0.1);
  if (k2 > 0) {ctx.save(); ctx.translate(300, 950); ctx.scale(k2, k2); ctx.translate(-300, -950); corazon(ctx, t, 300, 950, 85, 0); ctx.restore();}
  tag(ctx, t, kw(7, 'nada'), 'NO SIENTO NADA', 440, 910, {icon: 'no', px: 44});
  if (t > kw(7, 'es') - 0.1) text(ctx, '=', 540, 1095, {font: SLAB(110 * pop(t, kw(7, 'es') - 0.1)), fill: PAL.ink, plate: PAL.white, off: [5, 5], align: 'center'});
  sello(ctx, t, ti, '¡IMPOSTOR!', 540, 1215, {px: 92, rot: -0.08});
}

// 8 — 1997: un joven, accidente de coche, cree que sus padres son impostores
function e8(ctx: any, t: number) {
  const fy = 1240, ta = kw(8, 'accidente'), tc = kw(8, 'creia'), S = 1.3;
  const cx = lerp(540, 1600, eio(seg(t, tc - 0.35, tc + 0.35)));
  ctx.save(); cam(ctx, cx, 960, 1);
  sala(ctx, PAL.avocadoL, PAL.avocado, fy);
  nube(ctx, 200, 640, 80, PAL.white); nube(ctx, 1450, 520, 90, PAL.white);
  numero(ctx, t, kw(8, '1997') - 0.05, '1997', 540, 560, 200, {plate: PAL.white, rayos: true});
  farola(ctx, 860, fy);
  const xc = lerp(-300, 539, eo(seg(t, ta - 0.7, ta + 0.02))), golpe = t > ta + 0.02;
  const sac = golpe ? 7 * wave(t, 3) * (1 - seg(t, ta + 0.02, ta + 0.5)) : 0;
  coche(ctx, xc + sac, fy, S, PAL.blue, (c: any) => drawPerson(c, {x: 82, y: -2, s: 0.3, view: 'q', c: {...RP.joven, bandage: false}, face: golpe ? 'wow' : 'neutral', shadow: false}));
  if (golpe) {const k = pop(t, ta + 0.02, 0.2); star(ctx, 870, fy - 190, 130 * k * (1 - 0.3 * seg(t, ta + 0.4, ta + 1.5)), {n: 12, inner: 0.45, fill: AMAR, off: [0, 0], rot: 0.2}); for (let i = 0; i < 3; i++) sparkle(ctx, 820 + i * 60, fy - 360 + i * 40, 32 * k, {fill: PAL.white, rot: i});}
  tag(ctx, t, kw(8, 'joven') - 0.05, 'UN JOVEN', 380, 900, {icon: 'star', px: 44, rot: -0.04});
  // la familia
  drawPerson(ctx, {x: 1290, y: fy, s: 1.0, view: 'q', c: RP.joven, face: 'sospecha', blink: parpadeo(t, 1),
    armF: t > tc + 0.2 ? {a1: -0.3, a2: -0.15} : {a1: 1.3, a2: 1.52}, handF: 'point'});
  drawPerson(ctx, {x: 1620, y: fy, s: 1.0, view: 'front', c: RP.padre, face: 'happy', blink: parpadeo(t, 2), armF: {a1: -0.6, a2: -1.3 + 0.25 * wave(t, 1.6)}});
  drawPerson(ctx, {x: 1880, y: fy, s: 0.96, view: 'front', c: RP.madre, face: 'happy', blink: parpadeo(t, 3)});
  ctx.restore();
  if (t > tc) {const ox = 540 - cx;
    tag(ctx, t, kw(8, 'padres') - 0.05, 'SUS PADRES', 1750 + ox, 560, {icon: 'star', px: 46, align: 'center'});
    sello(ctx, t, kw(8, 'impostores') - 0.05, 'IMPOSTOR', 1620 + ox, 900, {px: 42, rot: -0.15});
    sello(ctx, t, kw(8, 'impostores') + 0.12, 'IMPOSTORA', 1880 + ox, 980, {px: 40, rot: 0.1});}
}

// 9 — pero por teléfono los reconocía
function e9(ctx: any, t: number) {
  const fy = 1240, tt = kw(9, 'telefono'), tr = kw(9, 'reconocia'), z = lerp(1.0, 1.06, ss(seg(t, corte(9), corte(10))));
  ctx.save(); cam(ctx, 560, 960, z);
  sala(ctx, ARENA, ARENAD, fy);
  nube(ctx, 860, 480, 80, PAL.white);
  mesita(ctx, 780, fy);
  const coge = eo(seg(twos(t), tt - 0.15, tt + 0.2)), suena = t < tt - 0.1;
  telefono(ctx, 780, fy - 270, 0.85, coge, suena ? 5 * wave(t, 6) : 0);
  if (suena) for (let k = 0; k < 3; k++) {const r = 120 + ((twos(t) * 160 + k * 50) % 150); ink(ctx, ellipse(780, fy - 360, r, r * 0.8, 30, -2.6, -0.5), 5, {seed: 920 + k, alpha: 1 - (r - 120) / 150});}
  const brazo = coge > 0.5 ? {a1: -2.74, a2: -0.86} : {a1: lerp(1.78, -2.74, coge * 2), a2: lerp(1.64, -0.86, coge * 2)};
  drawPerson(ctx, {x: 330, y: fy, s: 1.12, view: 'front', c: RP.joven, face: t > tr ? 'happy' : 'neutral', blink: parpadeo(t), look: [6, 0],
    armB: brazo, handB: 'grip', prop: coge > 0.5 ? {kind: 'auricular', hand: 'B', dx: -4, dy: -6, rot: -1.75, color: PAL.coral} : null});
  // cable rizado del auricular
  if (coge > 0.5) {const a = [236, 770], b = [690, fy - 300], pts = []; for (let i = 0; i <= 80; i++) {const u = i / 80; pts.push([lerp(a[0], b[0], u) + Math.sin(u * 60) * 9, lerp(a[1], b[1], u) + Math.cos(u * 60) * 9 + Math.sin(u * Math.PI) * 120]);} ink(ctx, pts, 4, {seed: 925, taper: false});}
  ctx.restore();
  if (coge > 0.5) for (let k = 0; k < 3; k++) {const r = 50 + ((twos(t) * 90 + k * 30) % 90); ink(ctx, ellipse(236, 690, r, r * 1.2, 24, 2.3, 4.0), 5, {seed: 930 + k, alpha: 1 - r / 140});}
  burbuja(ctx, t, tt + 0.35, '¡Hola, hijo!', 600, 470, [330, 610], {px: 64});
  tag(ctx, t, tr, 'LOS RECONOCE', 540, 1110, {icon: 'ok', align: 'center', px: 48});
}

// 11 — 6 de cada 100 enfermos de alzhéimer
const REJ = Array.from({length: 100}, (_, i) => [130 + (i % 10) * 91, 700 + Math.floor(i / 10) * 63]);
const SEIS = [12, 37, 45, 68, 81, 96];
function cabecita(ctx: any, x: number, y: number, r: number, c: any, on: number, seed: number) {
  if (on > 0) star(ctx, x, y, r * 1.9 * on, {n: 10, inner: 0.55, fill: AMAR, off: [0, 0], rot: seed});
  shape(ctx, ellipse(x, y, r * 0.82, r, 16), {fill: on > 0.5 ? PAL.skin : '#E2D5C3', line: 3, seed, grain: 0.1, breaks: 0.15});
  shape(ctx, spline([[x - r * 0.85, y - r * 0.1], [x - r * 0.7, y - r * 0.85], [x, y - r * 1.05], [x + r * 0.7, y - r * 0.85], [x + r * 0.85, y - r * 0.1], [x + r * 0.4, y - r * 0.45], [x - r * 0.4, y - r * 0.45]], true, 4), {fill: on > 0.5 ? c : '#A99C8E', line: 0, seed: seed + 1, grain: 0.2});
  if (on > 0.5) {ink(ctx, [[x - r * 0.3, y], [x - r * 0.3, y + 2]], 4, {seed: seed + 2}); ink(ctx, [[x + r * 0.3, y], [x + r * 0.3, y + 2]], 4, {seed: seed + 3});}
}
function e11(ctx: any, t: number) {
  bg(ctx, SALVIA);
  const t6 = kw(11, '6');
  REJ.forEach(([x, y], i) => {const k = pop(t, corte(11) + 0.1 + ((i % 10) + Math.floor(i / 10)) * 0.025, 0.25); if (k <= 0) return;
    const on = SEIS.indexOf(i) >= 0 ? pop(t, t6 - 0.05 + SEIS.indexOf(i) * 0.12, 0.2) : 0;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y);
    cabecita(ctx, x, y, 25, ['#3A2621', '#8C8276', '#6B3F2A', '#2E2320'][i % 4], on, 940 + i * 4); ctx.restore();});
  tag(ctx, t, kw(11, 'raro') - 0.05, 'ES RARO', 60, 330, {icon: 'star', px: 42, rot: -0.03});
  tag(ctx, t, kw(11, 'alzheimer') - 0.05, 'ALZHÉIMER', 1020, 330, {icon: 'star', px: 42, align: 'right', rot: 0.03});
  numero(ctx, t, t6 - 0.05, '6', 200, 625, 230, {fill: PAL.coral, plate: PAL.ink});
  numero(ctx, t, kw(11, '100') - 0.05, 'DE CADA 100', 640, 590, 84, {});
}

// 12 — si alguien idéntico a tu madre llamara a tu puerta… ¿qué le preguntarías?
function e12(ctx: any, t: number) {
  const fy = 1270, tl = kw(12, 'llamara'), tp = kw(12, 'preguntarias');
  const golpes = [tl + 0.05, tl + 0.3, tl + 0.55], sac = golpes.reduce((a, g) => a + (t > g && t < g + 0.12 ? 7 : 0), 0) * (Math.floor(t * 30) % 2 ? 1 : -1);
  const z = lerp(1.0, 1.05, ss(seg(t, corte(12), D.total)));
  ctx.save(); cam(ctx, 540, 960, z);
  sala(ctx, PAL.blueL, PAL.blue, fy);
  nube(ctx, 150, 420, 90, PAL.white); nube(ctx, 960, 330, 70, PAL.white);
  puerta(ctx, 540, fy, 380, 660, 0, {mirilla: 880, sacude: sac});
  // felpudo
  shape(ctx, rrect(380, fy + 20, 320, 46, 12), {fill: PAL.coralL, line: 3.5, seed: 960, grain: 0.4});
  ctx.restore();
  golpes.forEach((g, i) => {if (t > g && t < g + 0.4) {const k = pop(t, g, 0.12); [-1, 1].forEach(s => ink(ctx, [[540 + s * 230, 980 + i * 50], [540 + s * (230 + 50 * k), 960 + i * 50]], 6, {seed: 965 + i}));}});
  const faceMama = busto(RP.mama, 'happy', 'front', 2.4);
  lupa(ctx, t, kw(12, 'puerta') - 0.05, 540, 470, 190, (c: any) => {faceMama(c, 0, -50); c.save(); c.globalAlpha = 0.18; c.fillStyle = PAL.ink; c.beginPath(); c.arc(0, 0, 190, 0, TAU); c.arc(0, 0, 150, 0, TAU, true); c.fill(); c.restore();}, PAL.tealDD, [540, 880]);
  tag(ctx, t, kw(12, 'identico') - 0.05, 'IDÉNTICA', 540, 1010, {icon: 'ok', align: 'center', px: 44});
  if (t > tp - 0.1) {const k = pop(t, tp - 0.1, 0.3); ctx.save(); ctx.translate(800, 760); ctx.scale(k, k); ctx.rotate(0.08 * wave(t, 0.8));
    star(ctx, 0, 0, 150, {n: 16, inner: 0.78, fill: AMAR, off: [0, 0]}); text(ctx, '?', 0, 70, {font: SLAB(200), fill: PAL.ink, plate: PAL.white, off: [7, 7], align: 'center'}); ctx.restore();}
  kicker(ctx, t, tp - 0.3, '¿Qué le preguntarías?', 540, 1190, 74, {fill: PAL.coral, d: 0.7});
}

const ESCENAS: ((ctx: any, t: number) => void)[] = [e0, e1, e2, e3, e4a7(4), e4a7(5), e4a7(6), e7, e8, e9, e4a7(10), e11, e12];
// transición de entrada a cada escena: [tipo, duración, foco del iris en la saliente]
const TRANS: any[] = [null, ['lado', 0.34], ['iris', 0.5, [540, 1110]], ['sube', 0.34], ['iris', 0.5, [170, 760]], null, null, ['lado', 0.34], ['sube', 0.34], ['iris', 0.5, [1340, 700]], ['iris', 0.5, [560, 650]], ['lado', 0.34], ['iris', 0.5, [130 + 2 * 91, 600 + 74]]];

function dibujaEscena(ctx: any, i: number, t: number) {ctx.save(); ESCENAS[i](ctx, t); ctx.restore();}
function cuadro(ctx: any, t: number, subs = true) {
  setClock(t);
  const i = escena(t), tr = TRANS[i], t0 = corte(i);
  if (tr && t < t0 + tr[1]) {
    const k = eio(seg(t, t0, t0 + tr[1]));
    dibujaEscena(ctx, i - 1, t);
    ctx.save(); ctx.beginPath();
    if (tr[0] === 'iris') {const f = tr[2], cx = lerp(f[0], W / 2, k), cy = lerp(f[1], H / 2, k), r = lerp(60, 1250, k * k); ctx.arc(cx, cy, r, 0, TAU); ctx.clip(); dibujaEscena(ctx, i, t); ctx.restore(); ink(ctx, ellipse(cx, cy, r, r, 90), 8, {closed: true, seed: 980});}
    else if (tr[0] === 'lado') {ctx.rect(W * (1 - k), 0, W, H); ctx.clip(); dibujaEscena(ctx, i, t); ctx.restore(); ink(ctx, [[W * (1 - k), -10], [W * (1 - k), H + 10]], 7, {seed: 981});}
    else {ctx.rect(0, H * (1 - k), W, H); ctx.clip(); dibujaEscena(ctx, i, t); ctx.restore(); ink(ctx, [[-10, H * (1 - k)], [W + 10, H * (1 - k)]], 7, {seed: 982});}
  } else dibujaEscena(ctx, i, t);
  // cierre: iris que se cierra sobre la mirilla / la lupa
  const tf = F[12].b + 0.35;
  if (t > tf) {const k = eio(seg(t, tf, tf + 0.6)), r = lerp(1300, 250, k);
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(540, 470, r, 0, TAU, true); ctx.fillStyle = PAL.ink; ctx.fill('evenodd'); ctx.restore();
    ink(ctx, ellipse(540, 470, r, r, 90), 8, {closed: true, seed: 983, color: PAL.mustard});
    if (k > 0.6) kicker(ctx, t, tf + 0.45, '¿Qué le preguntarías?', 540, 1030, 80, {fill: PAL.mustard, plate: PAL.coralD, d: 0.6});}
  paperFinish(ctx, W, H, 1);
  if (subs) {cabecera(ctx, t); subtitulo(ctx, t);}
}

// ---------- cabecera de capítulo (película de clase) ----------
const CAPS: [number, number, string, string][] = [[2, 3, '1', 'EL PRIMER CASO'], [4, 7, '2', 'CÓMO RECONOCES UNA CARA'], [8, 10, '3', 'EL CASO DEL TELÉFONO'], [11, 11, '4', '¿ES FRECUENTE?']];
function cabecera(ctx: any, t: number) {
  const i = escena(t), cap = CAPS.find(c => i >= c[0] && i <= c[1]); if (!cap) return;
  const t0 = corte(cap[0]) + 0.2, k = eo(seg(twos(t), t0, t0 + 0.35)); if (k <= 0) return;
  ctx.save(); ctx.translate(-(1 - k) * 700, 0);
  shape(ctx, ellipse(100, 232, 44, 44, 40), {fill: PAL.ink, line: 0, seed: 990, grain: 0.1, off: [0, 0]});
  text(ctx, cap[2], 100, 252, {font: SLAB(54), fill: PAL.white, align: 'center'});
  text(ctx, `PARTE ${cap[2]} DE 4`, 162, 214, {font: SANS(24, 600), fill: PAL.ink, track: 6});
  const f = fit(ctx, cap[3], '{px}px "Alfa Slab One"', 46, 820, 1, 30);
  text(ctx, f.lines[0], 160, 266, {font: f.font, fill: PAL.ink, plate: PAL.white, off: [4, 4]});
  ctx.restore();
}

// ---------- subtítulos: tarjeta de tinta con placa mostaza desplazada; palabras al decirse; clave en amarillo ----------
const CLAVES = F.map((f: any) => f.clave.split('|').map(nz));
const esClave = (i: number, w: string) => CLAVES[i].some((c: string) => c && nz(w).startsWith(c));
const TROZOS = F.map((f: any) => {
  const tramos: number[][] = []; let cur: number[] = [];
  f.words.forEach((w: any, j: number) => {cur.push(j); if (/[.:;…?!»,]$/.test(w.w)) {tramos.push(cur); cur = [];}});
  if (cur.length) tramos.push(cur);
  const r: number[][] = [];
  for (const tt of tramos) {const largo = tt.map(k => f.words[k].w).join(' ').length, n = Math.max(Math.ceil(tt.length / 4), Math.ceil(largo / 20)), por = Math.ceil(tt.length / n); for (let k = 0; k < tt.length; k += por) r.push(tt.slice(k, k + por));}
  const FUN = /^(el|la|los|las|de|del|y|en|por|a|al|un|una|que|con|sus|se|su|tu|le|lo|si|es|pero|tras)$/i, largo = (x: number[]) => x.map(j => f.words[j].w).join(' ').length;
  for (let k = 0; k < r.length - 1; k++) while (r[k].length > 1 && FUN.test(f.words[r[k][r[k].length - 1]].w) && r[k + 1].length < 5 && largo([r[k][r[k].length - 1], ...r[k + 1]]) <= 22) r[k + 1].unshift(r[k].pop() as number);
  for (let k = r.length - 1; k > 0; k--) {const une = [...r[k - 1], ...r[k]], txt = une.map(j => f.words[j].w).join(' ');
    if (r[k].length === 1 && f.words[r[k][0]].w.length <= 4 && une.length <= 4 && txt.length <= 21 && !/[.:;…?!»]$/.test(f.words[r[k - 1][r[k - 1].length - 1]].w)) r.splice(k - 1, 2, une);}
  return r;
});
const limpia = (w: string) => w.replace(/[«»]/g, '').toUpperCase();
function subtitulo(ctx: any, t: number) {
  let i = -1; for (let k = 0; k < F.length; k++) if (t >= F[k].words[0].a - 0.12 || k === 0) i = k;
  const fr: any = F[i], tr = TROZOS[i];
  let c = 0; for (let k = 0; k < tr.length; k++) if (t >= fr.words[tr[k][0]].a - 0.04) c = k;
  if (i < F.length - 1 && t > fr.words[fr.words.length - 1].b + 0.8) return;
  if (i === F.length - 1 && t > fr.b + 0.6) return;
  const px = 64, font = SANS(px, 600), sp = 20, vis = tr[c].filter((j: number) => t >= fr.words[j].a - 0.04), ws = vis.map((j: number) => measure(ctx, limpia(fr.words[j].w), font, 1));
  if (!vis.length) return;
  const tw = ws.reduce((a: number, b: number) => a + b, 0) + sp * (ws.length - 1), w = tw + 130, h = 108, x = W / 2 - w / 2, y = 1338;
  const a0 = fr.words[tr[c][0]].a - 0.04, k = pop(t, a0, 0.2);
  ctx.save(); ctx.translate(W / 2, y + h / 2); ctx.scale(Math.max(0.001, k), Math.max(0.001, k)); ctx.translate(-W / 2, -(y + h / 2));
  shape(ctx, rrect(x, y, w, h, h / 2), {fill: PAL.ink, line: 0, grain: 0.1, off: [0, 0]});
  shape(ctx, rrect(x, y, w, h, h / 2), {fill: null, line: 4, seed: 995, breaks: 0.1});
  ctx.save(); ctx.globalCompositeOperation = 'destination-over'; shape(ctx, rrect(x + 10, y + 10, w, h, h / 2), {fill: PAL.mustard, line: 0, grain: 0.2, off: [0, 0]}); ctx.restore();
  star(ctx, x + 36, y + h / 2, 15, {n: 8, inner: 0.42, fill: PAL.mustard, off: [0, 0], rot: t * 0.8});
  star(ctx, x + w - 36, y + h / 2, 15, {n: 8, inner: 0.42, fill: PAL.mustard, off: [0, 0], rot: -t * 0.8});
  let X = W / 2 - tw / 2;
  vis.forEach((j: number, n: number) => {const wd = fr.words[j]; if (t >= wd.a - 0.04) {const q = pop(t, wd.a - 0.04, 0.2), cx = X + ws[n] / 2;
    ctx.save(); ctx.translate(cx, y + h / 2); ctx.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q); text(ctx, limpia(wd.w), 0, px * 0.36, {font, fill: esClave(i, wd.w) ? AMAR : PAL.white, align: 'center', track: 1}); ctx.restore();}
    X += ws[n] + sp;});
  ctx.restore();
}

// ---------- lienzo ----------
const fuentes = () => Promise.all([KICK(60), SLAB(60), SANS(60, 600), SANS(60, 500)].map(f => document.fonts.load(f, 'ÁÉÍÓÚÑáéíóúñ¿?¡!«»º0123456789…')));
const Lienzo: React.FC<{t: number; subs?: boolean; extra?: (ctx: any) => void}> = ({t, subs = true, extra}) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const [h] = useState(() => delayRender('fuentes toon'));
  const [ok, setOk] = useState(false);
  const hecho = useRef(false);
  const dpr = typeof window !== 'undefined' ? Math.max(1, window.devicePixelRatio || 1) : 1;
  useEffect(() => {fuentes().then(() => setOk(true)).catch(() => setOk(true));}, []);
  useLayoutEffect(() => {
    if (!ok || !ref.current) return;
    const ctx = ref.current.getContext('2d')!;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, ref.current.width, ref.current.height);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cuadro(ctx, t, subs);
    if (extra) extra(ctx);
    if (!hecho.current) {hecho.current = true; continueRender(h);}
  }, [ok, t, subs, dpr, extra, h]);
  return <canvas ref={ref} width={W * dpr} height={H * dpr} style={{width: W, height: H, position: 'absolute', left: 0, top: 0}} />;
};

export const CapgrasToon: React.FC<{audio?: boolean}> = ({audio = true}) => {
  const t = useCurrentFrame() / FPS;
  return <AbsoluteFill style={{background: PAL.paper}}>
    <Lienzo t={t} />
    {audio && D.audio && <Audio src={staticFile(D.audio)} />}
  </AbsoluteFill>;
};

// portada: la madre en la puerta con el sello IMPOSTORA y titular de 2 líneas
const portadaExtra = (ctx: any) => {
  ctx.save(); ctx.setTransform(Math.max(1, window.devicePixelRatio || 1), 0, 0, Math.max(1, window.devicePixelRatio || 1), 0, 0);
  ctx.fillStyle = PAL.mustard; ctx.fillRect(0, 0, W, 430);
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, 430); ctx.clip(); rays(ctx, 540, 430, 30, 900, PAL.white, {alpha: 0.25, rot: 0.05}); ctx.restore();
  ink(ctx, [[-10, 430], [W + 10, 430]], 8, {seed: 999, taper: false});
  text(ctx, '¿Y SI TU MADRE', 540, 215, {font: SLAB(96), fill: PAL.ink, plate: PAL.white, off: [7, 7], align: 'center'});
  text(ctx, 'FUERA OTRA?', 540, 355, {font: SLAB(118), fill: PAL.coral, plate: PAL.ink, off: [8, 8], align: 'center'});
  ctx.restore();
};
export const CapgrasPortada: React.FC = () => <AbsoluteFill style={{background: PAL.paper}}><Lienzo t={6.72} subs={false} extra={portadaExtra} /></AbsoluteFill>;
