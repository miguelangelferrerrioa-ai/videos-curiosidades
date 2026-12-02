// Vídeo 12 "¿Y si desaparecieran las abejas?" — ESTILO PIZARRA (prueba sin voz ni música, tiempos estimados).
// La cámara se desliza por una pizarra continua; cada escena se dibuja a mano sobre la anterior "borrada".
import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import D from './abejas.json';
import {useMs, EASE, W, H} from './lib/motion';
import {Captions} from './lib/captions';
import {Pizarra, Dibujo, Escrito, Tachon, Flecha, ROT, TINTA, ABEJA, CABEZA, TRIGO, MAIZ, ARROZ, VIENTO, ALMENDRA, MANZANA, FRESA, CEREZA, TAZA, VACA, LECHE,
  ALFALFA, ALGODON, CAMISETA, ARBOL, ESCALERA, PERSONA, ETIQUETA, FLOR, TARTA} from './vec/pizarra';

const F = D.frases;
const nz = (s: string) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]/g, '');
const kw = (i: number, w: string) => 1000 * (F[i].words.find(p => nz(p.w).includes(nz(w)))?.a ?? F[i].a);
const ini = (i: number) => (i === 0 ? 0 : (F[i].a - 0.15) * 1000), fin = (i: number) => (i < F.length - 1 ? (F[i + 1].a - 0.15) * 1000 : D.total * 1000);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// escena: aparece al empezar su frase y se "borra" con un barrido de borrador al acabar
const Escena: React.FC<{i: number; j?: number; children: (ms: number) => React.ReactNode}> = ({i, j, children}) => {
  const ms = useMs(), a = ini(i), b = fin(j ?? i);
  if (ms < a || ms > b + 350) return null;
  const borra = interpolate(ms, [b, b + 350], [0, 1], {...cl, easing: EASE.inOut});
  const id = `bor${i}`;
  return <g>
    <clipPath id={id}><rect x={1080 * borra} y={0} width={1080} height={1920} /></clipPath>
    <g clipPath={`url(#${id})`}>{children(ms)}</g>
    {borra > 0 && borra < 1 && <g transform={`translate(${1080 * borra - 60} 900) rotate(8)`}><rect x={-70} y={-150} width={140} height={300} rx={26} fill="#3F5BD9" /><rect x={-70} y={90} width={140} height={60} rx={14} fill="#2A2A3A" /></g>}
  </g>;
};

export const AbejasPizarra: React.FC = () => {
  const ms = useMs();
  // cámara: zoom suave continuo + pequeño balanceo (pizarra viva)
  const z = 1.02 + 0.02 * Math.sin(ms / 3000), dx = Math.sin(ms / 4100) * 10, dy = Math.cos(ms / 3700) * 8;
  const flota = (s: number) => Math.sin(ms / 600 + s) * 10;
  return <AbsoluteFill style={{background: '#E9E6DF'}}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', transform: `translate(${dx}px,${dy}px) scale(${z})`}}>
      <Pizarra t={ms} />
      {/* 0 gancho: abeja ya dibujada en el fotograma 0 + "¿4 años?" */}
      <Escena i={0}>{t => <g>
        <g transform={`translate(${540 + Math.sin(t / 500) * 40} ${900 + flota(1)}) rotate(${Math.sin(t / 300) * 6})`}><Dibujo t={t} at={-3000} trazos={ABEJA} s={2.4} /></g>
        <Escrito t={t} text="¿4 años?" x={540} y={1420} at={kw(0, '4') - 100} size={150} sub={ROT.rosa} />
      </g>}</Escena>
      {/* 1 Einstein nunca lo dijo */}
      <Escena i={1}>{t => <g>
        <Dibujo t={t} at={ini(1) + 50} trazos={CABEZA} x={540} y={900} s={2.2} />
        <Escrito t={t} text="Einstein" x={540} y={1300} at={kw(1, 'einstein')} size={100} />
        <Tachon t={t} x={540} y={950} r={260} at={kw(1, 'nunca')} />
        <Escrito t={t} text="FALSO" x={540} y={1520} at={kw(1, 'verdad')} size={140} c={ROT.rosa} />
      </g>}</Escena>
      {/* 2 lo que pasaría de verdad es más raro */}
      <Escena i={2}>{t => <g>
        {[0, 1, 2].map(k => <Escrito key={k} t={t} text="?" x={300 + k * 240} y={1050 + (k % 2) * 80 + flota(k) * 2} at={ini(2) + 200 + k * 250} size={260} c={[ROT.azul, ROT.naranja, ROT.rosa][k]} />)}
      </g>}</Escena>
      {/* 3 trigo, arroz y maíz: viento */}
      <Escena i={3}>{t => <g>
        <Dibujo t={t} at={kw(3, 'trigo')} trazos={TRIGO} x={250} y={1100} s={1.6} />
        <Dibujo t={t} at={kw(3, 'arroz')} trazos={ARROZ} x={540} y={1100} s={1.6} />
        <Dibujo t={t} at={kw(3, 'maiz')} trazos={MAIZ} x={830} y={1100} s={1.4} />
        <g transform={`translate(${(t / 3) % 200} 0)`}><Dibujo t={t} at={kw(3, 'viento')} trazos={VIENTO} x={400} y={700} s={1.4} /></g>
        <Escrito t={t} text="🌬️ viento" x={540} y={1550} at={kw(3, 'viento')} size={100} c={ROT.azul} />
      </g>}</Escena>
      {/* 4 3 de cada 4 cultivos */}
      <Escena i={4}>{t => <g>
        <Dibujo t={t} at={ini(4) + 100} trazos={TARTA(0.75)} x={540} y={1000} s={1.6} />
        <Escrito t={t} text="3 de 4" x={540} y={1500} at={kw(4, '3')} size={160} sub={ROT.amarillo} />
      </g>}</Escena>
      {/* 5 almendras, manzanas, fresas, cerezas, café */}
      <Escena i={5}>{t => <g>
        <Dibujo t={t} at={kw(5, 'almendras') - 100} trazos={ALMENDRA} x={300} y={750} s={1.2} />
        <Tachon t={t} x={300} y={750} r={110} at={kw(5, 'almendras') + 500} />
        <Dibujo t={t} at={kw(5, 'manzanas')} trazos={MANZANA} x={760} y={750} s={1.1} />
        <Dibujo t={t} at={kw(5, 'fresas')} trazos={FRESA} x={280} y={1150} s={1.1} />
        <Dibujo t={t} at={kw(5, 'cerezas')} trazos={CEREZA} x={760} y={1150} s={1.1} />
        <Dibujo t={t} at={kw(5, 'cafe')} trazos={TAZA} x={540} y={1500} s={1.2} />
        <Escrito t={t} text="€€€" x={760} y={1560} at={kw(5, 'caro')} size={110} c={ROT.rosa} />
      </g>}</Escena>
      {/* 6 efecto dominó: alfalfa → vaca → leche */}
      <Escena i={6}>{t => <g>
        <Dibujo t={t} at={kw(6, 'alfalfa')} trazos={ALFALFA} x={200} y={900} s={1.1} />
        <Flecha t={t} x1={290} y1={900} x2={390} y2={900} at={kw(6, 'vacas')} />
        <Dibujo t={t} at={kw(6, 'vacas')} trazos={VACA} x={590} y={920} s={1.05} />
        <Flecha t={t} x1={540} y1={1080} x2={540} y2={1230} at={kw(6, 'leche')} />
        <Dibujo t={t} at={kw(6, 'leche')} trazos={LECHE} x={540} y={1400} s={1.1} />
        <Escrito t={t} text="efecto dominó" x={540} y={600} at={kw(6, 'domino')} size={90} sub={ROT.rosa} />
      </g>}</Escena>
      {/* 7 algodón → ropa */}
      <Escena i={7}>{t => <g>
        <Dibujo t={t} at={kw(7, 'algodon') - 100} trazos={ALGODON} x={300} y={1000} s={1.3} />
        <Flecha t={t} x1={450} y1={1000} x2={600} y2={1000} at={kw(7, 'cosecha')} c={ROT.verde} />
        <Dibujo t={t} at={kw(7, 'cosecha')} trazos={CAMISETA} x={800} y={1000} s={1.2} />
      </g>}</Escena>
      {/* 8 China: polinizar a mano con pincel */}
      <Escena i={8}>{t => <g>
        <Dibujo t={t} at={ini(8) + 100} trazos={ARBOL} x={600} y={1050} s={1.6} />
        <Dibujo t={t} at={kw(8, 'personas')} trazos={ESCALERA} x={380} y={1150} s={1.4} />
        <g transform={`rotate(${Math.sin(t / 200) * 6} 420 1000)`}><Dibujo t={t} at={kw(8, 'personas') + 300} trazos={PERSONA} x={420} y={1000} s={1.3} /></g>
        <Escrito t={t} text="🇨🇳 a mano" x={540} y={620} at={kw(8, 'china')} size={100} />
      </g>}</Escena>
      {/* 9 lentísimo y carísimo; las abejas, gratis */}
      <Escena i={9}>{t => <g>
        <Dibujo t={t} at={ini(9)} trazos={ETIQUETA} x={540} y={1300} s={2} />
        <Escrito t={t} text="GRATIS" x={500} y={1335} at={kw(9, 'gratis')} size={110} c="#FFFFFF" />
        <g transform={`translate(${540 + Math.sin(t / 400) * 120} ${850 + flota(3)})`}><Dibujo t={t} at={ini(9) - 2000} trazos={ABEJA} s={1.4} /></g>
        <Escrito t={t} text="🐢 lento · 💸 caro" x={540} y={620} at={ini(9) + 100} size={80} c={ROT.rosa} />
      </g>}</Escena>
      {/* 10 20.000 especies */}
      <Escena i={10}>{t => <g>
        {Array.from({length: 12}, (_, k) => <g key={k} transform={`translate(${200 + (k % 4) * 230} ${780 + Math.floor(k / 4) * 230 + Math.sin(t / 500 + k) * 10})`}>
          <Dibujo t={t} at={kw(10, 'especies') - 600 + k * 90} trazos={ABEJA} s={0.75} /></g>)}
        <Escrito t={t} text="20.000" x={540} y={1550} at={kw(10, '20.000')} size={170} sub={ROT.naranja} />
      </g>}</Escena>
      {/* 11 comeríamos peor… el mundo con menos colores */}
      <Escena i={11}>{t => <g>
        {[ROT.rosa, ROT.amarillo, ROT.azul, ROT.naranja, '#B98CFF'].map((c, k) => <g key={k} transform={`translate(${170 + k * 185} ${1150 + (k % 2) * 60}) rotate(${Math.sin(t / 700 + k) * 4})`}>
          <Dibujo t={t} at={ini(11) + 150 + k * 200} trazos={FLOR(c)} s={1.1} /></g>)}
        <rect x={48} y={58} width={984} height={1804} fill="#FBFAF7" opacity={interpolate(t, [kw(11, 'colores') - 200, kw(11, 'colores') + 600], [0, 0.65], cl)} style={{mixBlendMode: 'saturation'}} />
        <Escrito t={t} text="menos colores" x={540} y={700} at={kw(11, 'colores')} size={100} />
      </g>}</Escena>
      {/* 12 cierre en bucle: vuelve la abeja */}
      <Escena i={12}>{t => <g>
        <g transform={`translate(${540 + Math.sin(t / 500) * 40} ${950 + flota(5)}) rotate(${Math.sin(t / 300) * 6})`}><Dibujo t={t} at={ini(12)} trazos={ABEJA} s={2.4} /></g>
        <Escrito t={t} text="Dímelo abajo 👇" x={540} y={1500} at={kw(12, 'dimelo')} size={100} c={ROT.azul} />
      </g>}</Escena>
    </svg>
    <Captions frases={F as any} claro font={'Caveat, "Inter Display", Inter'} size={100} />
  </AbsoluteFill>;
};
