# Reparto: personajes 3D realistas para reutilizar

Seis personas de cuerpo entero, con ropa normal hecha a medida (sudaderas, traje, cazadora), nunca la ropa por defecto. Todo propio o CC0: sin créditos.

| Nombre | Quién es | Ropa |
|---|---|---|
| `vecino` | 55 años, ancho, curtido, barba de días | cazadora bomber, camiseta, vaqueros |
| `joven` | 25 años, melena oscura, pecas | sudadera granate, vaqueros negros, zapatillas |
| `abuelo` | 80 años, calvo con pelo a los lados | jersey, camisa, pantalón de pinzas |
| `nina` | 9 años, pelo claro, pecas | sudadera mostaza, vaqueros |
| `trajeado` | 50 años, alto, muy delgado y pálido | traje oscuro, camisa blanca, corbata negra |
| `amigo` | 30 años, negro, rapado, barba corta | sudadera gris, vaqueros negros, zapatillas |

La dueña de la casa va aparte: `motor/duena.py`.

## Usarlos en una escena (carga en segundos)
```python
import sys; sys.path.insert(0, 'motor')
from reparto import trae
P = trae('vecino', (1.2, 3.0), giro=180)   # sitio en el suelo (metros) y giro; sin giro mira hacia -Y
P.mirar(10, -4)        # ojos: lado, arriba
P.cabeza(5, 20, 3)     # asentir, girar, ladear
P.parpado(1)           # 0 abierto, 1 cerrado
P.boca(8)              # grados
P.brazo('R', 25, 85)   # levanta hacia delante, dobla el codo y (tercer valor) abre hacia fuera
P.pose('foot.L', 5, 0, 0)          # cualquier otro hueso; se suma a su postura natural
P.anima(24)            # guarda la postura en ese fotograma
```
- **Solo Cycles** (EEVEE rompe el pelo y los ojos). Planos de cara de 5 s como máximo, 720p a 16 muestras y ampliar.
- El pelo largo es rígido con la cabeza: giros de cabeza suaves en `joven` y `nina`.

## Rehacer o crear otro
- Ficha en `FICHAS` de `motor/reparto.py` (edad, rasgos, piel, pelo) y ropa en `CONJUNTOS` de `motor/ropa_persona.py` (`sudadera`, `cazadora`, `jersey`, `traje`, `pantalon`, `zapatos`).
- Verlo: `blender -b -P motor/ficha_persona.py -- vecino <carpeta> <cara|busto|cuerpo> "0,35" 0.7` · con `GUARDA=1` lo guarda en `personajes/`; con `HECHO=1` usa el ya guardado.
- Lo que hizo creíbles las caras: `nuevo=True` (blanco del ojo apagado, pestañas propias, línea de labios medida en la malla), algo de asimetría, `parpado_inf` negativo (sube el párpado de abajo; sin eso miran con susto) y `tonos` por debajo de .2.

## Tiempo de render (medido, plano medio a 720p, 16 muestras, RTX 2060)
- Pelo corto: unos 5 s por fotograma (5 s de vídeo ≈ 10 min). Melena (`joven`, `nina`): unos 9 s (≈ 18 min).

## Pelo y ropa
- Pelo: `_peinado` agrupa en mechones a tres niveles y `_tinte` oscurece la raíz; solo crecen los pelos guía y el resto se interpola (`_llena`), por eso sale en segundos. Bajo la melena la oreja va pegada (`_orejas`).
- Tela: la trama rodea tronco, mangas y piernas (`CORTE`), con pespunte, arruguitas y pelusilla (`pelusa`, solo al renderizar).
