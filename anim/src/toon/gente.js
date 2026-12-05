// Reparto del vídeo 22 (Capgras), dibujado con el motor toon.js.
// Construcción del cuerpo, manos y caras adaptada de Lemo-Opuscar, styles/midcentury-toon/demo/engine/chars.js
// (licencia MIT, Copyright (c) 2026 SecondFirst Pty Ltd, trading as LemoLab; aviso completo en toon.js).
// Cuerpos quietos (dibujos fijos); solo brazos, manos, ojos y boca se mueven.
import {PAL, shape, ink, ellipse, spline, xform, move, rrect, rect, TAU, reg, path} from './toon.js';

export const NAVY = '#3B4766', NAVYD = '#2A3350';

// vestuario: {top, topD, bottom, bottomD, dress, coat, hair, style:'bob'|'bun'|'short'|'bald', band, tie, glasses,
//             mustache, beard, necklace, bandage, male, nose, cheeks}
export const REPARTO = {
  tu: {top: PAL.mustard, topD: PAL.mustardD, bottom: NAVY, bottomD: NAVYD, hair: PAL.hair, style: 'short', male: true},
  mama: {top: PAL.coral, topD: PAL.coralD, bottom: PAL.coral, bottomD: PAL.coralD, dress: true, hair: '#6B3F2A', style: 'bun', necklace: true},
  madame: {top: PAL.plum, topD: '#4E3350', bottom: PAL.plum, bottomD: '#4E3350', dress: true, hair: '#2E2320', style: 'bun', cheeks: true},
  marido: {top: NAVY, topD: NAVYD, bottom: NAVY, bottomD: NAVYD, hair: '#2E2320', style: 'short', tie: PAL.coral, mustache: true, male: true, jacket: true},
  doc1: {top: PAL.white, topD: PAL.paperD, bottom: '#5B5048', bottomD: '#463d37', coat: true, hair: '#4A3A30', style: 'bald', glasses: true, beard: true, male: true},
  doc2: {top: PAL.white, topD: PAL.paperD, bottom: NAVY, bottomD: NAVYD, coat: true, hair: '#2E2320', style: 'short', glasses: true, mustache: true, male: true, tie: PAL.teal},
  joven: {top: PAL.teal, topD: PAL.tealD, bottom: '#5B5048', bottomD: '#463d37', hair: '#3A2621', style: 'short', male: true, bandage: true},
  padre: {top: PAL.avocado, topD: PAL.avocadoD, bottom: '#5B5048', bottomD: '#463d37', hair: '#8C8276', style: 'bald', glasses: true, male: true, mustache: true},
  madre: {top: PAL.blue, topD: PAL.blueD, bottom: PAL.blue, bottomD: PAL.blueD, dress: true, hair: '#8C8276', style: 'bun', glasses: true},
};

const UA = 100, FA = 92;
export function armJoints(pose, which) {
  const view = pose.view || 'q', c = pose.c || REPARTO.tu, w = c.male ? 8 : 0;
  const sh = view === 'front' || view === 'back' ? [which === 'F' ? 46 + w : -46 - w, -384] : (which === 'F' ? [40, -384] : [-36, -386]);
  const rest = view === 'front' || view === 'back' ? (which === 'F' ? {a1: 1.36, a2: 1.5} : {a1: 1.78, a2: 1.64}) : (which === 'F' ? {a1: 1.3, a2: 1.52} : {a1: 1.86, a2: 1.7});
  const arm = pose[which === 'F' ? 'armF' : 'armB'] || rest;
  const el = [sh[0] + Math.cos(arm.a1) * UA, sh[1] + Math.sin(arm.a1) * UA];
  const ha = [el[0] + Math.cos(arm.a2) * FA, el[1] + Math.sin(arm.a2) * FA];
  return {sh, el, ha, a2: arm.a2};
}
export function toScreen(pose, p) { const s = pose.s ?? 1, d = pose.dir ?? 1; return [pose.x + p[0] * s * d, pose.y + p[1] * s]; }

// mano de guante de cuatro dedos. kind: 'open' | 'flat' | 'point' | 'grip'
export function drawHand(ctx, x, y, a, kind = 'open', side = 1, k = 1, skin = PAL.skin) {
  const parts = [], seps = [];
  const E = (cx, cy, rx, ry, rot = 0) => parts.push(ellipse(cx, cy, rx, ry, 18, 0, TAU, rot));
  E(12, 0, 15, 13.5);
  if (kind === 'open') {
    [-0.62, 0, 0.62].forEach(r => E(12 + Math.cos(r) * 25, Math.sin(r) * 25, 12, 5, r));
    E(4, -15 * side, 10, 5, -1.35 * side);
  } else if (kind === 'flat') {
    [-10, 0, 10].forEach((dy, i) => E(34 + (i === 1 ? 3 : 0), dy, 13, 4.8));
    E(10, -15 * side, 9, 5, -0.9 * side);
    seps.push([[24, -5], [40, -5]], [[24, 5], [40, 5]]);
  } else if (kind === 'point') {
    E(38, -5 * side, 19, 4.8); E(25, 5 * side, 7, 6); E(20, 11 * side, 6, 5.5); E(8, -14 * side, 8.5, 5, -1.0 * side);
  } else { E(26, -8, 6.5, 6.5); E(28, 1, 6.5, 6.5); E(25, 10, 6, 6); E(12, -14 * side, 9, 5.5, -0.4 * side); seps.push([[22, -3.5], [30, -3.5]], [[22, 5.5], [29, 5.5]]); }
  const P = parts.map(p => xform(p, x, y, a, k));
  ctx.save(); ctx.strokeStyle = PAL.ink; ctx.lineWidth = 6 * k; ctx.lineJoin = 'round';
  for (const p of P) { path(ctx, p); ctx.stroke(); }
  const o = reg(77, 0.6); ctx.fillStyle = skin;
  for (const p of P) { path(ctx, move(p, o[0] * 0.5, o[1] * 0.5)); ctx.fill(); }
  ctx.lineWidth = 2.4 * k; ctx.lineCap = 'round';
  for (const s2 of seps) { const q = xform(s2, x, y, a, k); ctx.beginPath(); ctx.moveTo(...q[0]); ctx.lineTo(...q[1]); ctx.stroke(); }
  ctx.restore();
}

function sleeve(ctx, J, seed, col, colD) {
  const P = spline([J.sh, [(J.sh[0] + J.el[0]) / 2, (J.sh[1] + J.el[1]) / 2], J.el, [(J.el[0] + J.ha[0]) / 2, (J.el[1] + J.ha[1]) / 2], J.ha], false, 6);
  ink(ctx, P, 26, {seed, taper: false, wob: 0.08});
  const o = reg(seed, 1);
  ink(ctx, move(P, o[0] * 0.6, o[1] * 0.6), 17, {seed: seed + 1, taper: false, wob: 0.05, color: col});
  const a = J.a2, cx = J.ha[0] - Math.cos(a) * 8, cy = J.ha[1] - Math.sin(a) * 8;
  ink(ctx, [[cx + Math.cos(a + 1.57) * 12, cy + Math.sin(a + 1.57) * 12], [cx - Math.cos(a + 1.57) * 12, cy - Math.sin(a + 1.57) * 12]], 3, {seed: seed + 2, taper: false, color: colD});
}
function drawArm(ctx, pose, which, seed) {
  const c = pose.c || REPARTO.tu, J = armJoints(pose, which);
  const prop = pose.prop && (pose.prop.hand || 'F') === which ? pose.prop : null;
  if (prop && prop.behind) drawProp(ctx, prop, J);
  sleeve(ctx, J, seed, c.top, c.topD);
  const hk = pose[which === 'F' ? 'handF' : 'handB'] || 'open';
  drawHand(ctx, J.ha[0], J.ha[1], J.a2, hk, which === 'F' ? -1 : 1);
  if (prop && !prop.behind) drawProp(ctx, prop, J);
  return J;
}

// persona entera. pose: {x, y, s, dir, view:'q'|'front'|'side'|'back', c, face, armB, armF, handB, handF, blink, look, prop}
export function drawPerson(ctx, pose, t = 0) {
  const view = pose.view || 'q', face = pose.face || 'neutral', c = pose.c || REPARTO.tu;
  ctx.save(); ctx.translate(pose.x, pose.y); ctx.scale((pose.s ?? 1) * (pose.dir ?? 1), pose.s ?? 1);
  if (pose.shadow !== false) { ctx.save(); ctx.globalAlpha = 0.16; ctx.fillStyle = PAL.ink; ctx.beginPath(); ctx.ellipse(6, 2, 86, 10, 0, 0, TAU); ctx.fill(); ctx.restore(); }
  const front = view === 'front' || view === 'back', m = c.male ? 8 : 0;
  if (view !== 'back') drawArm(ctx, pose, 'B', 70);
  // piernas / falda
  const legTop = c.dress ? -128 : c.coat ? -160 : -286;
  const legs = front ? [[[-44, legTop], [-2, legTop], [-8, -26], [-34, -26]], [[2, legTop], [44, legTop], [34, -26], [8, -26]]]
    : [[[-40, legTop], [4, legTop], [-4, -26], [-30, -26]], [[-2, legTop], [44, legTop], [34, -26], [10, -26]]];
  legs.forEach((L, i) => {
    const ax = (L[2][0] + L[3][0]) / 2;
    if (c.dress) {
      shape(ctx, rect(ax - 8, legTop, 16, legTop * -1 - 12), {fill: PAL.skin, line: 3, seed: 40 + i, grain: 0, breaks: 0.2});
    } else {
      shape(ctx, rect(ax - 7, -30, 14, 18), {fill: PAL.skin, line: 0, seed: 40 + i, grain: 0});
      shape(ctx, L, {fill: c.bottom, line: 3.8, seed: 42 + i, grain: 0.3, breaks: 0.15, shade: i === 1 && !front ? [{pts: [[26, -290], [60, -290], [60, 0], [22, 0]], color: c.bottomD, alpha: 0.7}] : null});
    }
    const fx = ax, sh = front ? ellipse(fx, -7, 17, 8, 16) : spline([[fx - 16, -12], [fx + 6, -15], [fx + 28, -6], [fx + 24, 0], [fx - 16, 0]], true, 4);
    shape(ctx, sh, {fill: PAL.ink, line: 0, off: [0, 0], grain: 0});
  });
  // falda del vestido o faldón de la bata
  if (c.dress) shape(ctx, [[-46, -292], [46, -292], [80, -124], [-80, -124]], {fill: c.bottom, line: 4, seed: 48, grain: 0.35, breaks: 0.18,
    shade: front ? null : [{pts: [[24, -300], [90, -300], [90, -110], [40, -110]], color: c.bottomD, alpha: 0.55}]});
  if (c.coat) shape(ctx, [[-56 - m, -292], [56 + m, -292], [66 + m, -158], [-66 - m, -158]], {fill: c.top, line: 4, seed: 49, grain: 0.3, breaks: 0.18,
    shade: [{pts: [[22, -300], [90, -300], [90, -150], [30, -150]], color: c.topD, alpha: 0.7}]});
  // torso
  const torso = spline([[-52 - m, -380], [-40 - m, -398], [40 + m, -398], [52 + m, -380], [44 + m, -310], [46 + m, -282], [-44 - m, -282], [-46 - m, -310]], true, 6);
  shape(ctx, torso, {fill: c.top, line: 4.2, seed: 50, grain: 0.35, breaks: 0.2,
    shade: view === 'back' || front ? null : [{pts: [[22, -400], [70, -400], [70, -270], [26, -270]], color: c.topD, alpha: 0.5}]});
  if (!c.dress && !c.coat) shape(ctx, rrect(-45 - m, -298, 91 + 2 * m, 14, 5), {fill: c.male ? PAL.ink : PAL.mustard, line: 2.8, seed: 51, grain: 0.2, breaks: 0.3});
  // cuello
  if (view !== 'back') {
    shape(ctx, rrect(-15, -428, 30, 36, 8), {fill: PAL.skin, line: 3.2, seed: 52, grain: 0.1, breaks: 0.2});
    if (c.tie || c.coat || c.jacket) {
      shape(ctx, [[-24, -400], [0, -400], [-4, -360]], {fill: PAL.white, line: 2.6, seed: 54, grain: 0, breaks: 0.1});
      shape(ctx, [[24, -400], [0, -400], [4, -360]], {fill: PAL.white, line: 2.6, seed: 55, grain: 0, breaks: 0.1});
      if (c.tie) shape(ctx, [[-6, -398], [6, -398], [10, -330], [0, -318], [-10, -330]], {fill: c.tie, line: 2.6, seed: 56, grain: 0.1, breaks: 0.1});
    }
    if (c.coat || c.jacket) { ink(ctx, [[-30, -398], [-6, -330], [-6, -290]], 3, {seed: 57}); ink(ctx, [[30, -398], [6, -330], [6, -290]], 3, {seed: 58}); }
    if (c.necklace) for (let i = 0; i < 7; i++) { const a = Math.PI * (0.2 + i * 0.1); shape(ctx, ellipse(Math.cos(a) * 26, -404 + Math.sin(a) * 16, 4.5, 4.5, 8), {fill: PAL.white, line: 1.8, seed: 59 + i, grain: 0, off: [0, 0]}); }
  }
  drawHead(ctx, pose, view, face, c);
  if (view === 'back') drawArm(ctx, pose, 'B', 70);
  drawArm(ctx, pose, 'F', 60);
  ctx.restore();
}

// ---------- cabezas ----------
function hairFront(ctx, c) {
  if (c.style === 'bun') {
    shape(ctx, ellipse(0, -566, 30, 26, 24), {fill: c.hair, line: 3, seed: 160, grain: 0.3, breaks: 0.3});
    shape(ctx, spline([[-58, -486], [-50, -538], [0, -556], [50, -538], [58, -486], [40, -510], [0, -522], [-40, -510]], true, 6), {fill: c.hair, line: 0, seed: 161, grain: 0.3});
  } else if (c.style === 'short') {
    shape(ctx, spline([[-56, -488], [-54, -538], [0, -560], [52, -540], [56, -490], [46, -508], [10, -522], [-30, -516], [-48, -506]], true, 6), {fill: c.hair, line: 0, seed: 162, grain: 0.3});
  } else if (c.style === 'bald') {
    shape(ctx, ellipse(-54, -486, 11, 22, 14), {fill: c.hair, line: 0, seed: 163, grain: 0.3});
    shape(ctx, ellipse(54, -486, 11, 22, 14), {fill: c.hair, line: 0, seed: 164, grain: 0.3});
  } else {
    shape(ctx, spline([[-58, -500], [-44, -548], [16, -560], [60, -508], [30, -518], [-6, -510], [-32, -518]], true, 6), {fill: c.hair, line: 0, seed: 62, grain: 0.3});
  }
}
function hairQ(ctx, c) {
  if (c.style === 'bun') {
    shape(ctx, ellipse(-40, -548, 30, 27, 24), {fill: c.hair, line: 3, seed: 165, grain: 0.3, breaks: 0.3});
    shape(ctx, spline([[-62, -470], [-60, -526], [-20, -556], [30, -552], [50, -522], [24, -520], [-4, -512], [-34, -500], [-48, -464]], true, 6), {fill: c.hair, line: 0, seed: 166, grain: 0.3});
  } else if (c.style === 'short') {
    shape(ctx, spline([[-62, -470], [-60, -530], [-20, -560], [32, -556], [52, -524], [28, -522], [0, -514], [-30, -500], [-46, -466]], true, 6), {fill: c.hair, line: 0, seed: 167, grain: 0.3});
  } else if (c.style === 'bald') {
    shape(ctx, spline([[-62, -470], [-60, -506], [-40, -512], [-34, -480], [-44, -456]], true, 6), {fill: c.hair, line: 0, seed: 168, grain: 0.3});
  } else {
    shape(ctx, spline([[-8, -566], [-54, -546], [-74, -500], [-72, -452], [-90, -432], [-74, -424], [-50, -440], [-36, -490], [-8, -514], [28, -516], [54, -512], [60, -530], [34, -560]], true, 6), {fill: c.hair, line: 0, seed: 65, grain: 0.3});
  }
}
function drawHead(ctx, pose, view, face, c) {
  const blink = pose.blink ?? 0, look = pose.look || [0, 0];
  if (view === 'back') {
    shape(ctx, ellipse(0, -478, 56, 66, 36), {fill: PAL.skin, line: 4, seed: 61, grain: 0.15, breaks: 0.25});
    if (c.style === 'bun') shape(ctx, ellipse(0, -556, 30, 26, 24), {fill: c.hair, line: 3, seed: 160, grain: 0.3, breaks: 0.3});
    if (c.style !== 'bald') shape(ctx, spline([[-58, -470], [-56, -530], [0, -548], [56, -530], [58, -470], [30, -448], [0, -444], [-30, -448]], true, 6), {fill: c.hair, line: 3, seed: 169, grain: 0.3, breaks: 0.35});
    else hairFront(ctx, c);
    shape(ctx, ellipse(-58, -480, 9, 16, 12), {fill: PAL.skin, line: 3, seed: 170, grain: 0});
    shape(ctx, ellipse(58, -480, 9, 16, 12), {fill: PAL.skin, line: 3, seed: 171, grain: 0});
    return;
  }
  if (view === 'front') {
    if (c.style === 'bob') shape(ctx, spline([[-64, -524], [0, -566], [64, -524], [70, -454], [92, -432], [70, -426], [0, -440], [-70, -426], [-92, -432], [-70, -454]], true, 6), {fill: c.hair, line: 0, seed: 60, grain: 0.3});
    shape(ctx, ellipse(0, -478, 54, 64, 36), {fill: PAL.skin, line: 4, seed: 61, grain: 0.15, breaks: 0.25});
    if (c.beard) shape(ctx, spline([[-50, -470], [-40, -430], [0, -408], [40, -430], [50, -470], [30, -448], [0, -442], [-30, -448]], true, 6), {fill: c.hair, line: 3, seed: 172, grain: 0.3, breaks: 0.3});
    hairFront(ctx, c);
    if (c.band) ink(ctx, spline([[-58, -516], [-20, -552], [26, -552], [60, -516]], false, 6), 10, {color: c.band, seed: 63, taper: false});
    [-21, 21].forEach((x, i) => eye(ctx, x + look[0], -484 + look[1], face, blink, i));
    if (c.glasses) [-21, 21].forEach((x, i) => ink(ctx, ellipse(x, -484, 17, 15, 20), 3.2, {closed: true, seed: 173 + i, breaks: 0.1}));
    ink(ctx, spline([[2, -482], [-7, -458], [5, -455]], false, 4), 3.4, {seed: 64});
    if (c.mustache) shape(ctx, spline([[-20, -446], [0, -452], [20, -446], [12, -440], [0, -444], [-12, -440]], true, 4), {fill: c.hair, line: 0, seed: 175, grain: 0.2, off: [0, 0]});
    mouth(ctx, 0, -432, face);
    if (!c.male || c.cheeks) cheeks(ctx, [[-34, -458], [34, -458]]);
    if (c.bandage) { shape(ctx, rrect(-56, -530, 112, 22, 8), {fill: PAL.white, line: 3, seed: 176, grain: 0.1, breaks: 0.1}); ink(ctx, [[-20, -528], [-20, -510]], 2, {seed: 177, color: PAL.paperDD}); }
    return;
  }
  // 3/4 y perfil (mirando a +x): UN solo contorno que baja por la frente, sale a la punta de la nariz y vuelve
  hairQ(ctx, c);
  const side = view === 'side', nose = c.nose ?? (side ? 94 : 88);
  const chain = side ? [[48, -490], [46, -512], [30, -540], [-8, -552], [-46, -536], [-60, -496], [-56, -454], [-36, -424], [-4, -410], [24, -412], [40, -424], [44, -442], [50, -458]]
    : [[52, -488], [50, -512], [34, -538], [-6, -552], [-44, -536], [-60, -496], [-56, -454], [-38, -424], [-8, -410], [22, -412], [38, -424], [44, -442], [52, -458]];
  const head = [...spline(chain, false, 6), [nose, -470]];
  shape(ctx, head, {fill: PAL.skin, line: 4, seed: 66, grain: 0.15, breaks: 0.12});
  if (c.beard) shape(ctx, spline([[-40, -460], [-30, -424], [0, -406], [36, -420], [46, -448], [20, -440], [-10, -446]], true, 6), {fill: c.hair, line: 3, seed: 178, grain: 0.3, breaks: 0.3});
  // flequillo / pelo sobre la frente
  if (c.style === 'bun' || c.style === 'short') shape(ctx, spline([[-40, -520], [-8, -556], [36, -548], [54, -520], [34, -516], [6, -514], [-20, -506]], true, 6), {fill: c.hair, line: 0, seed: 68, grain: 0.3});
  else if (c.style === 'bob') shape(ctx, spline([[-44, -522], [-12, -562], [40, -552], [58, -522], [40, -514], [8, -512], [-20, -506]], true, 6), {fill: c.hair, line: 0, seed: 68, grain: 0.3});
  if (c.band) ink(ctx, spline([[-54, -512], [-24, -552], [22, -560], [52, -536]], false, 6), 10, {color: c.band, seed: 69, taper: false});
  shape(ctx, ellipse(-22, -470, 9, 15, 12), {fill: PAL.skin, line: 3, seed: 179, grain: 0});
  const E = side ? [[30, -492]] : [[6, -490], [38, -493]];
  E.forEach(([x, y], i) => eye(ctx, x + look[0], y + look[1], face, blink, i, i === 1 ? 0.78 : 1));
  if (c.glasses) E.forEach(([x, y], i) => ink(ctx, ellipse(x, y, 15 * (i === 1 ? 0.78 : 1), 14, 20), 3, {closed: true, seed: 180 + i, breaks: 0.1}));
  if (c.mustache) shape(ctx, spline([[14, -452], [40, -456], [52, -446], [30, -442]], true, 4), {fill: c.hair, line: 0, seed: 182, grain: 0.2, off: [0, 0]});
  mouth(ctx, side ? 32 : 28, -432, face);
  if (!c.male || c.cheeks) cheeks(ctx, side ? [[2, -458]] : [[-14, -458]]);
  if (c.bandage) { shape(ctx, spline([[-58, -520], [-30, -540], [20, -540], [50, -520], [48, -500], [10, -514], [-30, -514], [-58, -500]], true, 6), {fill: PAL.white, line: 3, seed: 183, grain: 0.1, breaks: 0.1}); }
}

function eye(ctx, x, y, face, blink, i, sx = 1) {
  if (face === 'happy' || blink > 0.5 || (face === 'wink' && i === 0)) {
    const up = face === 'happy' || face === 'wink';
    ink(ctx, up ? [[x - 8 * sx, y + 3], [x, y - 5], [x + 8 * sx, y + 3]] : [[x - 8 * sx, y], [x + 8 * sx, y]], 4, {seed: 80 + i, taper: false});
  } else {
    const r = face === 'wow' ? 8.5 : 6.8;
    shape(ctx, ellipse(x, y, r * 0.8 * sx, r * 1.3, 14), {fill: PAL.ink, line: 0, grain: 0, off: [0, 0]});
    shape(ctx, ellipse(x + 1.5, y - 3.5, 2.2, 2.6, 8), {fill: PAL.white, line: 0, grain: 0, off: [0, 0]});
  }
  const by = face === 'wow' ? y - 25 : face === 'focus' || face === 'sospecha' ? y - 14 : y - 19;
  const tilt = face === 'focus' ? (i ? -3 : 3) : face === 'sospecha' ? (i ? 5 : -5) : 0;
  ink(ctx, [[x - 9 * sx, by + tilt], [x + 9 * sx, by - tilt - 2]], 3.4, {seed: 90 + i, taper: true});
}
function mouth(ctx, x, y, face) {
  if (face === 'happy') shape(ctx, spline([[x - 16, y - 6], [x + 12, y - 8], [x + 4, y + 11], [x - 10, y + 9]], true, 6), {fill: PAL.coralD, line: 3.2, seed: 95, grain: 0, breaks: 0});
  else if (face === 'wow') shape(ctx, ellipse(x - 2, y + 2, 7, 10, 16), {fill: PAL.coralD, line: 3.2, seed: 96, grain: 0, breaks: 0});
  else if (face === 'focus') { ink(ctx, [[x - 12, y], [x + 8, y - 2]], 3.4, {seed: 97}); }
  else if (face === 'sospecha') ink(ctx, spline([[x - 12, y + 2], [x - 1, y - 2], [x + 10, y + 3]], false, 5), 3.4, {seed: 98});
  else if (face === 'wink') ink(ctx, spline([[x - 16, y - 4], [x - 3, y + 6], [x + 11, y - 6]], false, 5), 3.6, {seed: 99});
  else ink(ctx, spline([[x - 12, y - 2], [x - 1, y + 4], [x + 9, y - 3]], false, 5), 3.4, {seed: 100});
}
function cheeks(ctx, pts) { pts.forEach(([x, y], i) => shape(ctx, ellipse(x, y, 11, 7.5, 14), {fill: PAL.pink, line: 0, grain: 0, seed: 101 + i, alpha: 0.85})); }

// objetos en la mano. J = articulaciones del brazo (unidades locales).
function drawProp(ctx, prop, J) {
  const [hx, hy] = J.ha;
  if (prop.kind === 'libreta') {
    ctx.save(); ctx.translate(hx + (prop.dx ?? 10), hy + (prop.dy ?? -40)); ctx.rotate(prop.rot ?? -0.15);
    shape(ctx, rrect(-34, -46, 68, 92, 6), {fill: PAL.mustardL, line: 3.4, seed: 130, grain: 0.2});
    for (let i = 0; i < 5; i++) ink(ctx, [[-22, -26 + i * 14], [22, -26 + i * 14]], 2, {seed: 131 + i, color: PAL.inkSoft, taper: false});
    ctx.restore();
  } else if (prop.kind === 'auricular') {
    ctx.save(); ctx.translate(hx + (prop.dx ?? 10), hy + (prop.dy ?? -10)); ctx.rotate(prop.rot ?? -1.2);
    shape(ctx, spline([[-60, -14], [-40, -22], [40, -22], [60, -14], [64, 12], [44, 14], [36, 0], [-36, 0], [-44, 14], [-64, 12]], true, 6), {fill: prop.color || PAL.ink, line: 3.4, seed: 136, grain: 0.2});
    ctx.restore();
  } else if (prop.kind === 'lapiz') {
    ctx.save(); ctx.translate(hx + 12, hy - 6); ctx.rotate(prop.rot ?? -0.9);
    shape(ctx, [[-6, -50], [6, -50], [6, 18], [0, 30], [-6, 18]], {fill: PAL.mustard, line: 3, seed: 137, grain: 0.1});
    ctx.restore();
  }
}
