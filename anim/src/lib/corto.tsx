// @ts-nocheck
// Piezas del estilo documental de los largos (lib/doc.tsx) adaptadas a Shorts verticales 1080x1920 (2026-12-20):
// cámara virtual con varios encuadres por plano, whip pan entre planos, rótulo con barra ámbar, barra de progreso,
// partículas, leyenda de piezas, barras comparativas y línea de tiempo vertical. Todo animado, nada fijo.
import React from 'react';
import {AbsoluteFill, interpolate, spring, Easing, Img, staticFile} from 'remotion';
export const C = {bg: '#0B1220', txt: '#F8FAFC', sec: '#94A3B8', amb: '#F59E0B', cel: '#38BDF8', card: 'rgba(11,18,32,0.82)', line: '#1E2A44'};
const FPS = 24, W = 1080, H = 1920, F = 'Montserrat';
const cl = (x: number) => Math.max(0, Math.min(1, x));
const EO = Easing.bezier(0.22, 1, 0.36, 1);
const ap = (f: number, d: number, dur = 10) => EO(cl((f - d) / dur));
const sp = (f: number, d: number) => spring({frame: f - d, fps: FPS, config: {damping: 200}});
const rnd = (i: number) => {const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x);};

/** Cámara virtual: un plano fijo de Blender se convierte en 2–3 encuadres (general → medio → detalle) con empujes rápidos,
 *  y deriva lenta en cada uno. Los planos animados solo llevan la deriva (su movimiento ya es real). `foco` = [x, y] en 0–1. */
export const CamVirtual: React.FC<{f: number; dur: number; anim?: boolean; foco?: [number, number]; semilla?: number; children: React.ReactNode}> = ({f, dur, anim, foco = [0.5, 0.5], semilla = 0, children}) => {
  const t = f / FPS, dir = semilla % 2 ? 1 : -1;
  let s = 1.04, dx = 0, dy = 0;
  if (anim) {s = 1.03 + 0.04 * cl(t / dur); dx = dir * 20 * cl(t / dur);}
  else {
    const n = dur > 4.2 ? 3 : dur > 2.4 ? 2 : 1, tramo = dur / n, k = Math.min(n - 1, Math.floor(t / tramo));
    const esc = [[1.04, 1.12], [1.22, 1.3], [1.42, 1.5]][semilla % 2 ? (k === 0 ? 1 : k === 1 ? 0 : 2) : k];
    const loc = cl((t - k * tramo) / tramo), golpe = k > 0 ? sp(f, Math.round(k * tramo * FPS)) : 1;
    const prev = k > 0 ? [[1.04, 1.12], [1.22, 1.3], [1.42, 1.5]][semilla % 2 ? (k - 1 === 0 ? 1 : 0) : k - 1][1] : esc[0];
    s = interpolate(golpe, [0, 1], [prev, esc[0]]) + (esc[1] - esc[0]) * Easing.inOut(Easing.sin)(loc);
    dx = dir * (k % 2 ? -1 : 1) * 30 * loc; dy = -12 * loc;
  }
  return <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(${s})`, transformOrigin: `${foco[0] * 100}% ${foco[1] * 100}%`}}>{children}</AbsoluteFill>;
};

/** Whip pan de entrada (7 frames, freno spring sin rebote, desenfoque de movimiento). */
export const Whip: React.FC<{f: number; lado?: number; children: React.ReactNode}> = ({f, lado = 1, children}) => {
  const a = spring({frame: f, fps: FPS, config: {damping: 200}, durationInFrames: 8});
  const x = (1 - a) * W * 0.9 * lado, blur = (1 - a) * 28;
  return <AbsoluteFill style={{transform: `translateX(${x}px)`, filter: blur > 0.5 ? `blur(${blur}px)` : undefined}}>{children}</AbsoluteFill>;
};

/** Destello de corte: barrido de luz ámbar muy breve que tapa el salto entre planos. */
export const Destello: React.FC<{f: number}> = ({f}) => {
  const o = interpolate(f, [0, 2, 7], [0.0, 0.35, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return o > 0 ? <AbsoluteFill style={{background: `linear-gradient(100deg, transparent 20%, ${C.amb} 50%, transparent 80%)`, opacity: o, mixBlendMode: 'screen'}}/> : null;
};

export const Particulas: React.FC<{f: number; n?: number}> = ({f, n = 34}) => <AbsoluteFill style={{pointerEvents: 'none'}}>{Array.from({length: n}).map((_, i) => {
  const x = (rnd(i) * W + f * (0.3 + rnd(i + 7) * 0.8)) % W, y = ((rnd(i + 3) * H - f * (0.4 + rnd(i + 11) * 0.9)) % H + H) % H;
  const s = 3 + rnd(i + 5) * 5, o = 0.1 + 0.25 * (0.5 + 0.5 * Math.sin(f * 0.09 + i));
  return <div key={i} style={{position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: '50%', background: i % 5 === 0 ? C.amb : '#fff', opacity: o, filter: 'blur(1px)'}}/>;
})}</AbsoluteFill>;

/** Rótulo arriba a la izquierda: barra ámbar que crece y texto que entra (cambia en cada plano). */
export const Rotulo: React.FC<{f: number; texto: string}> = ({f, texto}) => {
  const kb = ap(f, 0, 8), kt = ap(f, 3, 10);
  return <div style={{position: 'absolute', left: 56, top: 96, height: 44, display: 'flex', alignItems: 'center', gap: 18}}>
    <div style={{width: 10, height: 44 * kb, background: C.amb, borderRadius: 3}}/>
    <div style={{fontFamily: F, fontWeight: 800, fontSize: 32, letterSpacing: 6, color: '#E2E8F0', opacity: kt, transform: `translateX(${(1 - kt) * -30}px)`, textShadow: '0 0 14px #000'}}>{texto}</div>
  </div>;
};

export const Progreso: React.FC<{k: number}> = ({k}) => <div style={{position: 'absolute', left: 0, bottom: 0, height: 10, width: `${k * 100}%`, background: C.amb, boxShadow: `0 0 18px ${C.amb}`}}/>;

/** Leyenda de piezas: cada pieza entra con su color cuando la voz la nombra. items: [nombre, color, segundo local]. */
export const Leyenda: React.FC<{f: number; items: [string, string, number][]; top?: number}> = ({f, items, top = 1180}) =>
  <div style={{position: 'absolute', left: 56, top, display: 'flex', flexDirection: 'column', gap: 18}}>
    {items.map(([n, c, s], i) => {const a = sp(f, s * FPS); return a < 0.01 ? null : <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, padding: '14px 26px 14px 18px',
      background: C.card, borderLeft: `8px solid ${c}`, borderRadius: 12, opacity: a, transform: `translateX(${(1 - a) * -60}px)`}}>
      <div style={{width: 22, height: 22, borderRadius: '50%', background: c, boxShadow: `0 0 16px ${c}`}}/>
      <div style={{fontFamily: F, fontWeight: 800, fontSize: 40, color: C.txt}}>{n}</div></div>;})}
  </div>;

/** Barras comparativas que crecen a la vez (p. ej. rueda exterior frente a interior). items: [nombre, valor 0–1, color, texto]. */
export const Barras: React.FC<{f: number; items: [string, number, string, string][]; d?: number; top?: number}> = ({f, items, d = 6, top = 1180}) =>
  <div style={{position: 'absolute', left: 56, right: 56, top, padding: 34, background: C.card, borderRadius: 22, border: `2px solid ${C.line}`, opacity: ap(f, d, 8)}}>
    {items.map(([n, v, c, tx], i) => {const g = ap(f, d + 4 + i * 4, 22); return <div key={i} style={{marginTop: i ? 26 : 0}}>
      <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: F, fontWeight: 800, fontSize: 36, color: C.txt}}><span>{n}</span><span style={{color: c}}>{tx}</span></div>
      <div style={{height: 26, marginTop: 10, background: C.line, borderRadius: 13}}><div style={{height: 26, width: `${v * g * 100}%`, background: c, borderRadius: 13, boxShadow: `0 0 20px ${c}88`}}/></div>
    </div>;})}
  </div>;

/** Línea de tiempo vertical: la línea baja dibujándose y cada hito salta con su año rodando. ev: [año, título, detalle]. */
export const TiempoV: React.FC<{f: number; ev: [number | string, string, string][]; top?: number}> = ({f, ev, top = 1060}) => {
  const paso = 14, alto = 170 * (ev.length - 1);
  return <div style={{position: 'absolute', left: 56, right: 56, top, height: alto + 140}}>
    <div style={{position: 'absolute', left: 30, top: 30, width: 8, height: alto * ap(f, 2, paso * ev.length), background: C.amb, borderRadius: 4, boxShadow: `0 0 20px ${C.amb}`}}/>
    {ev.map(([y, t, d], i) => {const di = 4 + i * paso, a = sp(f, di), yr = typeof y === 'number' ? Math.round(y - 40 * (1 - ap(f, di, 14))) : y;
      return a < 0.01 ? null : <div key={i} style={{position: 'absolute', left: 0, top: i * 170, display: 'flex', alignItems: 'center', gap: 28, opacity: a, transform: `translateX(${(1 - a) * 60}px)`}}>
        <div style={{width: 68, height: 68, borderRadius: '50%', background: C.amb, border: `10px solid ${C.bg}`, boxShadow: `0 0 0 4px ${C.amb}`, transform: `scale(${a})`}}/>
        <div style={{padding: '16px 26px', background: C.card, borderRadius: 16}}>
          <span style={{fontFamily: F, fontWeight: 800, fontSize: 56, color: C.cel}}>{yr}</span>
          <span style={{fontFamily: F, fontWeight: 800, fontSize: 40, color: C.txt, marginLeft: 20}}>{t}</span>
          <div style={{fontFamily: F, fontWeight: 600, fontSize: 30, color: C.sec}}>{d}</div></div>
      </div>;})}
  </div>;
};

/* ---------- planos 2D a pantalla completa (sustituyen a un plano de Blender) ---------- */
const Rejilla: React.FC<{f: number}> = ({f}) => <AbsoluteFill style={{background: `radial-gradient(1400px 1600px at 50% ${40 + f * 0.04}%, #13203A 0%, ${C.bg} 70%)`}}>
  <svg width={W} height={H} style={{position: 'absolute', opacity: 0.35}}>
    {Array.from({length: 23}).map((_, i) => <line key={'v' + i} x1={i * 50} y1={0} x2={i * 50} y2={H} stroke={C.line} strokeWidth={i % 4 ? 1 : 2}/>)}
    {Array.from({length: 40}).map((_, i) => <line key={'h' + i} x1={0} y1={i * 50} x2={W} y2={i * 50} stroke={C.line} strokeWidth={i % 4 ? 1 : 2}/>)}
  </svg></AbsoluteFill>;

/** Vista cenital de una curva: la carretera se dibuja, el coche la recorre y cada rueda deja su rastro; los metros cuentan. */
export const CurvaDiagrama: React.FC<{f: number; dur: number}> = ({f, dur}) => {
  const cx = 150, cy = 1720, R = 780, ancho = 250, Re = R + ancho * 0.32, Ri = R - ancho * 0.32;
  const k = Easing.inOut(Easing.cubic)(cl((f - 14) / (dur * FPS - 30))), a = k * Math.PI / 2;
  const arco = (r: number, a1: number) => `M ${cx + r} ${cy} A ${r} ${r} 0 0 0 ${cx + r * Math.cos(a1)} ${cy - r * Math.sin(a1)}`;
  const carr = ap(f, 0, 14), px = cx + R * Math.cos(a), py = cy - R * Math.sin(a), rot = -a * 180 / Math.PI;
  const me = (Re / 118 * a).toFixed(1).replace('.', ','), mi = (Ri / 118 * a).toFixed(1).replace('.', ',');
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <path d={arco(R, Math.PI / 2)} stroke="#1c2433" strokeWidth={ancho} fill="none" strokeDasharray={2600} strokeDashoffset={2600 * (1 - carr)}/>
      <path d={arco(R, Math.PI / 2)} stroke="#e2e8f0" strokeWidth={5} fill="none" strokeDasharray="30 26" opacity={0.6 * carr}/>
      <path d={arco(R + ancho / 2, Math.PI / 2)} stroke="#475569" strokeWidth={4} fill="none" opacity={carr}/>
      <path d={arco(R - ancho / 2, Math.PI / 2)} stroke="#475569" strokeWidth={4} fill="none" opacity={carr}/>
      {a > 0.001 && <path d={arco(Re, a)} stroke={C.amb} strokeWidth={12} fill="none" strokeLinecap="round" style={{filter: `drop-shadow(0 0 12px ${C.amb})`}}/>}
      {a > 0.001 && <path d={arco(Ri, a)} stroke={C.cel} strokeWidth={12} fill="none" strokeLinecap="round" style={{filter: `drop-shadow(0 0 12px ${C.cel})`}}/>}
      <g transform={`translate(${px} ${py}) rotate(${rot}) `} opacity={carr}>
        <rect x={-62} y={-110} width={124} height={220} rx={34} fill="#334155" stroke="#cbd5e1" strokeWidth={4}/>
        <rect x={-46} y={-58} width={92} height={70} rx={14} fill="#0f172a"/>
        {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sy], i) => <rect key={i} x={sx * 74 - 14} y={sy * 70 - 26} width={28} height={52} rx={8} fill={sx > 0 ? C.amb : C.cel}/>)}
      </g>
    </svg>
    <div style={{position: 'absolute', left: 56, right: 56, top: 470, display: 'flex', gap: 24, opacity: ap(f, 10, 10)}}>
      {[['RUEDA EXTERIOR', me, C.amb], ['RUEDA INTERIOR', mi, C.cel]].map(([n, v, c]) => <div key={n} style={{flex: 1, padding: '22px 26px', background: C.card, borderRadius: 18, borderTop: `6px solid ${c}`}}>
        <div style={{fontSize: 30, fontWeight: 800, color: C.sec, letterSpacing: 3}}>{n}</div>
        <div style={{fontSize: 86, fontWeight: 800, color: c, lineHeight: 1.1}}>{v} m</div></div>)}
    </div>
  </AbsoluteFill>;
};

/** Patente de 1827: el carro de vapor se dibuja a trazo (plano técnico), entra el sello y el nombre. */
export const Patente: React.FC<{f: number}> = ({f}) => {
  const tr = (d: number, dur = 26) => ({strokeDasharray: 1400, strokeDashoffset: 1400 * (1 - ap(f, d, dur))});
  const rueda = (x: number, y: number, r: number, d: number) => <g key={x}>
    <circle cx={x} cy={y} r={r} fill="none" stroke={C.cel} strokeWidth={5} style={tr(d)}/>
    <circle cx={x} cy={y} r={r * 0.18} fill="none" stroke={C.cel} strokeWidth={4} style={tr(d + 4)}/>
    {Array.from({length: 10}).map((_, i) => {const a = i * Math.PI / 5 + f * 0.03; return <line key={i} x1={x} y1={y} x2={x + r * Math.cos(a)} y2={y + r * Math.sin(a)} stroke={C.cel} strokeWidth={3} opacity={ap(f, d + 8, 10)}/>;})}</g>;
  const sello = sp(f, 52), nom = ap(f, 60, 12);
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      <g transform="translate(-80 140) scale(1.15)">
        <rect x={250} y={560} width={560} height={170} rx={20} fill="none" stroke={C.cel} strokeWidth={5} style={tr(2)}/>
        <rect x={300} y={430} width={300} height={130} rx={60} fill="none" stroke={C.cel} strokeWidth={5} style={tr(8)}/>
        <rect x={420} y={300} width={50} height={130} fill="none" stroke={C.cel} strokeWidth={5} style={tr(12)}/>
        <path d="M 430 300 q -30 -60 20 -110 q 50 -40 20 -90" fill="none" stroke="#64748b" strokeWidth={6} strokeLinecap="round" style={tr(30, 30)}/>
        <rect x={640} y={470} width={140} height={90} rx={10} fill="none" stroke={C.cel} strokeWidth={5} style={tr(14)}/>
        {rueda(340, 760, 120, 16)}{rueda(730, 780, 100, 20)}
        <circle cx={535} cy={760} r={46} fill="none" stroke={C.amb} strokeWidth={7} style={tr(26)}/>
        <circle cx={535} cy={760} r={22} fill="none" stroke={C.amb} strokeWidth={6} style={tr(30)}/>
        <line x1={340} y1={760} x2={730} y2={780} stroke={C.amb} strokeWidth={5} style={tr(28)}/>
        <text x={600} y={900} fill={C.amb} fontSize={34} fontWeight={800} opacity={ap(f, 36, 10)}>DIFERENCIAL</text>
        <line x1={590} y1={880} x2={548} y2={800} stroke={C.amb} strokeWidth={3} opacity={ap(f, 36, 10)}/>
      </g>
    </svg>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1240, textAlign: 'center', opacity: nom, transform: `translateY(${(1 - nom) * 30}px)`}}>
      <div style={{fontSize: 34, fontWeight: 800, letterSpacing: 8, color: C.sec}}>BREVET D'INVENTION</div>
      <div style={{fontSize: 74, fontWeight: 800, color: C.txt, marginTop: 8}}>O. PECQUEUR</div></div>
    <div style={{position: 'absolute', left: 415, top: 1450, width: 250, height: 250, borderRadius: '50%', border: `8px solid ${C.amb}`, display: 'flex', alignItems: 'center',
      justifyContent: 'center', flexDirection: 'column', transform: `rotate(-14deg) scale(${1.6 - 0.6 * sello})`, opacity: sello, color: C.amb}}>
      <div style={{fontSize: 30, fontWeight: 800, letterSpacing: 4}}>PARÍS</div><div style={{fontSize: 86, fontWeight: 800, lineHeight: 1}}>1827</div></div>
  </AbsoluteFill>;
};

/** Etiquetas que siguen a cada pieza del 3D: punto que late sobre la pieza, línea que se dibuja y rótulo.
 *  datos = {fotograma: {pieza: [x, y]}} (0–1, de Blender); items = [pieza, color, desde (s), hasta (s)]. */
export const Etiquetas: React.FC<{f: number; datos: any; items: [string, string, number, number][]}> = ({f, datos, items}) => {
  const fr = datos[f] ?? datos[String(f)] ?? datos[Object.keys(datos).map(Number).filter(k => k <= f).pop() ?? 0];
  if (!fr) return null;
  return <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, fontFamily: F, overflow: 'visible'}}>
    {items.map(([n, c, a, b], i) => {
      const p = fr[n]; if (!p) return null;
      const ent = ap(f, a * FPS, 8), sal = 1 - ap(f, b * FPS, 6), o = Math.min(ent, sal); if (o <= 0.01) return null;
      const x = p[0] * W, y = p[1] * H, izq = x > W * 0.5, lx = Math.max(360, Math.min(W - 360, izq ? x - 190 : x + 190)), ly = Math.max(420, y - 150);
      const len = Math.hypot(lx - x, ly - y), dl = ap(f, a * FPS + 3, 8), late = (f % 30) / 30;
      return <g key={n} opacity={o}>
        <circle cx={x} cy={y} r={14 + late * 40} fill="none" stroke={c} strokeWidth={4} opacity={1 - late}/>
        <circle cx={x} cy={y} r={11} fill={c} stroke="#0B1220" strokeWidth={4}/>
        <line x1={x} y1={y} x2={lx} y2={ly} stroke={c} strokeWidth={4} strokeDasharray={len} strokeDashoffset={len * (1 - dl)}/>
        <g opacity={ap(f, a * FPS + 8, 8)}>
          <rect x={izq ? lx - 300 : lx} y={ly - 34} width={300} height={68} rx={12} fill="rgba(11,18,32,0.88)" stroke={c} strokeWidth={3}/>
          <text x={izq ? lx - 150 : lx + 150} y={ly + 14} textAnchor="middle" fontSize={40} fontWeight={800} fill="#F8FAFC">{n}</text>
        </g></g>;
    })}
  </svg>;
};

/** Radar: un lugar en el centro, el radio (km) crece con anillos y aparecen los puntos con su distancia. */
export const Radar: React.FC<{f: number; centro: string; km: number; puntos: [string, number, number, string?][]; nota?: string}> = ({f, centro, km, puntos, nota}) => {
  const cx = W / 2, cy = 1000, Rpx = 250, esc = Rpx / km, r = ap(f, 8, 26), ondas = (f % 36) / 36;
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {[0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75].map(k => <circle key={k} cx={cx} cy={cy} r={Rpx * k} fill="none" stroke={C.line} strokeWidth={2} opacity={ap(f, 0, 10)}/>)}
      <circle cx={cx} cy={cy} r={Rpx * r} fill={`${C.amb}22`} stroke={C.amb} strokeWidth={6} style={{filter: `drop-shadow(0 0 16px ${C.amb})`}}/>
      <circle cx={cx} cy={cy} r={Rpx * r * (1 + ondas * 0.15)} fill="none" stroke={C.amb} strokeWidth={3} opacity={(1 - ondas) * 0.5 * r}/>
      <line x1={cx} y1={cy} x2={cx + Rpx * r * 0.707} y2={cy + Rpx * r * 0.707} stroke={C.amb} strokeWidth={4} strokeDasharray="14 10"/>
      <text x={cx + Rpx * r * 0.5 + 40} y={cy + Rpx * r * 0.42} textAnchor="middle" fontSize={44} fontWeight={800} fill={C.amb} opacity={r}>{Math.round(km * r)} km</text>
      <circle cx={cx} cy={cy} r={16} fill={C.amb}/>
      <text x={cx} y={cy + 64} textAnchor="middle" fontSize={46} fontWeight={800} fill={C.txt}>{centro}</text>
      {puntos.map(([n, d, ang, col], i) => {const a = sp(f, 34 + i * 10), x = cx + Math.cos(ang) * d * esc, y = cy - Math.sin(ang) * d * esc, c = col || C.cel;
        return a < 0.01 ? null : <g key={n} opacity={a}>
          <circle cx={x} cy={y} r={12 * a} fill={c}/><circle cx={x} cy={y} r={12 + ondas * 30} fill="none" stroke={c} strokeWidth={3} opacity={1 - ondas}/>
          <text x={x} y={y - 26} textAnchor="middle" fontSize={36} fontWeight={800} fill={C.txt}>{n}</text>
          <text x={x} y={y + 50} textAnchor="middle" fontSize={30} fontWeight={600} fill={c}>{d} km</text></g>;})}
    </svg>
    {nota && <div style={{position: 'absolute', left: 56, right: 56, top: 1640, textAlign: 'center', fontSize: 40, fontWeight: 800, color: C.sec, opacity: ap(f, 50, 10)}}>{nota}</div>}
  </AbsoluteFill>;
};

/** Contador de años: el año rueda de `desde` a `hasta` mientras una barra se llena y el total de años cuenta. */
export const Siglos: React.FC<{f: number; desde: number; hasta: number; dur: number; titulo: string; hitos?: [number, string][]}> = ({f, desde, hasta, dur, titulo, hitos = []}) => {
  const k = Easing.inOut(Easing.cubic)(cl((f - 6) / (dur * FPS * 0.75))), y = Math.round(desde + (hasta - desde) * k), tot = y - desde;
  const x0 = 120, x1 = W - 120;
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <div style={{position: 'absolute', left: 0, right: 0, top: 560, textAlign: 'center'}}>
      <div style={{fontSize: 36, fontWeight: 800, letterSpacing: 8, color: C.sec}}>{titulo}</div>
      <div style={{fontSize: 230, fontWeight: 800, color: C.amb, lineHeight: 1, textShadow: `0 0 50px ${C.amb}55`}}>{tot.toLocaleString('es-ES')}</div>
      <div style={{fontSize: 44, fontWeight: 800, color: C.txt}}>AÑOS</div></div>
    <div style={{position: 'absolute', left: x0, width: x1 - x0, top: 1120, height: 14, background: C.line, borderRadius: 7}}/>
    <div style={{position: 'absolute', left: x0, width: (x1 - x0) * k, top: 1120, height: 14, background: C.amb, borderRadius: 7, boxShadow: `0 0 24px ${C.amb}`}}/>
        <div style={{position: 'absolute', left: x0 + (x1 - x0) * k - 70, top: 1040, fontSize: 56, fontWeight: 800, color: C.txt}}>{y}</div>
    {hitos.map(([yr, t], i) => {const hx = x0 + (x1 - x0) * (yr - desde) / (hasta - desde), a = ap(f, 6 + dur * FPS * 0.75 * (yr - desde) / (hasta - desde), 8);
      return <div key={i} style={{position: 'absolute', left: hx - 130, width: 260, top: 1150 + (i % 2) * 130, textAlign: 'center', opacity: a}}>
        <div style={{width: 4, height: 40, background: C.sec, margin: '0 auto'}}/>
        <div style={{fontSize: 40, fontWeight: 800, color: C.cel}}>{yr}</div><div style={{fontSize: 28, fontWeight: 600, color: C.sec}}>{t}</div></div>;})}
  </AbsoluteFill>;
};

/** Alturas: siluetas de edificios que crecen desde el suelo con su altura contando. items: [nombre, metros, color]. */
export const Alturas: React.FC<{f: number; items: [string, number, string][]; max?: number}> = ({f, items, max}) => {
  const M = max || Math.max(...items.map(i => i[1])), base = 1560, alto = 900, n = items.length, anchoC = (W - 160) / n;
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <div style={{position: 'absolute', left: 60, right: 60, top: base, height: 4, background: C.sec}}/>
    {items.map(([nm, m, c], i) => {const g = ap(f, 8 + i * 8, 26), h = alto * m / M * g, x = 80 + i * anchoC + anchoC * 0.18, w = anchoC * 0.64;
      return <React.Fragment key={nm}>
        <div style={{position: 'absolute', left: x, width: w, top: base - h, height: h, background: `linear-gradient(180deg, ${c}, ${c}55)`, borderRadius: '10px 10px 0 0', boxShadow: `0 0 30px ${c}55`,
          clipPath: i === 0 ? 'polygon(50% 0, 100% 100%, 0 100%)' : undefined}}/>
        <div style={{position: 'absolute', left: x - 40, width: w + 80, top: base - h - 80, textAlign: 'center', fontSize: 52, fontWeight: 800, color: c}}>{Math.round(m * g)} m</div>
        <div style={{position: 'absolute', left: x - 50, width: w + 100, top: base + 20, textAlign: 'center', fontSize: 32, fontWeight: 800, color: C.txt}}>{nm}</div>
      </React.Fragment>;})}
  </AbsoluteFill>;
};

/** Cifra a pantalla completa: número enorme que cuenta, línea que se dibuja y frase debajo (línea a línea con «\n»). */
export const CifraDoc: React.FC<{f: number; cifra: string; frase: string; sub?: string}> = ({f, cifra, frase, sub}) => {
  const m = cifra.match(/^([\d.]+)(.*)$/), up = sp(f, 3);
  const cif = m ? Math.round(parseFloat(m[1].replace(/\./g, '')) * ap(f, 4, 26)).toLocaleString('es-ES') + m[2] : cifra;
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <div style={{position: 'absolute', left: 70, right: 70, top: 640}}>
      <div style={{overflow: 'hidden'}}><div style={{fontSize: Math.min(210, 1500 / Math.max(4, cifra.length)), fontWeight: 800, lineHeight: 1, color: C.amb, transform: `translateY(${(1 - up) * 100}%)`, textShadow: `0 0 50px ${C.amb}55`}}>{cif}</div></div>
      <div style={{height: 12, width: ap(f, 12, 16) * 560, background: C.amb, borderRadius: 6, margin: '20px 0 30px'}}/>
      {frase.split('\n').map((l, i) => {const a = sp(f, 16 + i * 5); return <div key={i} style={{overflow: 'hidden'}}><div style={{fontSize: 92, fontWeight: 800, color: C.txt, lineHeight: 1.08, transform: `translateY(${(1 - a) * 105}%)`}}>{l}</div></div>;})}
      {sub && <div style={{fontSize: 40, fontWeight: 600, color: C.sec, marginTop: 26, opacity: ap(f, 30, 10)}}>{sub}</div>}
    </div></AbsoluteFill>;
};

/** Foto real (Wikimedia Commons): fondo con la misma foto desenfocada y oscura, la foto entra como tarjeta con giro leve
 *  y se acerca despacio; crédito pequeño (autor · licencia) abajo. src relativo a public/. */
export const FotoDoc: React.FC<{f: number; dur: number; src: string; cred: string; pie?: string; lado?: number; pos?: string}> = ({f, dur, src, cred, pie, lado = 1, pos = '50% 50%'}) => {

  const e = sp(f, 0), k = cl(f / (dur * FPS)), z = 1 + 0.08 * Easing.inOut(Easing.sin)(k);
  return <AbsoluteFill style={{fontFamily: F, background: C.bg}}>
    <Img src={staticFile(src)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(40px) brightness(0.35) saturate(0.8)', transform: `scale(${1.3 + 0.05 * k})`}}/>
    <div style={{position: 'absolute', left: 60, right: 60, top: 560, height: 900, borderRadius: 26, overflow: 'hidden', boxShadow: '0 40px 90px rgba(0,0,0,0.7)', border: `3px solid ${C.line}`,
      transform: `translateY(${(1 - e) * 140}px) rotate(${(1 - e) * 4 * lado - 0.6 * lado}deg)`, opacity: e}}>
      <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${z}) translateX(${lado * 18 * k}px)`}}/>
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(0,0,0,0) 60%, rgba(0,0,0,0.55) 100%)'}}/>
      {pie && <div style={{position: 'absolute', left: 30, bottom: 26, fontSize: 40, fontWeight: 800, color: C.txt, opacity: ap(f, 10, 10)}}><span style={{color: C.amb}}>● </span>{pie}</div>}
    </div>
    {cred ? <div style={{position: 'absolute', right: 66, top: 1480, fontSize: 22, fontWeight: 600, color: C.sec, opacity: 0.85}}>{cred}</div> : null}
  </AbsoluteFill>;
};

/** Veredicto: sello del juez y el reparto en dos tarjetas que entran desde cada lado. lados: [quién, qué, color]. */
export const Veredicto: React.FC<{f: number; titulo: string; lados: [string, string, string][]}> = ({f, titulo, lados}) => {
  const golpe = sp(f, 4), flash = interpolate(f, [4, 6, 14], [0, 0.5, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{fontFamily: F}}><Rejilla f={f}/>
    <AbsoluteFill style={{background: C.amb, opacity: flash, mixBlendMode: 'screen'}}/>
    <div style={{position: 'absolute', left: 0, right: 0, top: 520, textAlign: 'center', transform: `scale(${1.5 - 0.5 * golpe})`, opacity: golpe}}>
      <div style={{display: 'inline-block', padding: '18px 40px', border: `6px solid ${C.amb}`, borderRadius: 14, fontSize: 64, fontWeight: 800, color: C.amb, letterSpacing: 6}}>{titulo}</div></div>
    {lados.map(([q, t, c], i) => {const a = sp(f, 14 + i * 8); return <div key={q} style={{position: 'absolute', left: 60, right: 60, top: 800 + i * 380, padding: '34px 40px', background: C.card,
      borderLeft: `12px solid ${c}`, borderRadius: 20, opacity: a, transform: `translateX(${(1 - a) * (i ? 1 : -1) * 400}px)`}}>
      <div style={{fontSize: 36, fontWeight: 800, letterSpacing: 5, color: C.sec}}>{q}</div>
      <div style={{fontSize: 74, fontWeight: 800, color: c, lineHeight: 1.1, marginTop: 8}}>{t}</div></div>;})}
  </AbsoluteFill>;
};
