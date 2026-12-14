# Rendimiento de render por plano (medido el 2026-12-14, RTX 2060)

Datos: logs de los vídeos 24–36 (borrador: escala 0,5 y 12 fps) y un perfil de la escena nueva de Whittier.

## Qué tarda más por fotograma
| Plano / escena | s/fotograma | Por qué |
|---|---|---|
| Intro del ojo (vídeo 34, **Cycles**) | **30,3** | Cycles en vez de EEVEE |
| 20 datos, tramo E (Cycles) | 6,8 | Cycles |
| Halifax (todos los planos) | 1,25 | 16.390 objetos (12.877 casas, 2.601 árboles) |
| Centralia gancho / socavón | 1,05–1,20 | humo de volumen (el resto de Centralia, 0,23–0,41) |
| Enterrado 5, tumba / salir | 0,97–1,19 | volumen + luz interior |
| Whittier, Árbol, Casa (normal) | 0,17–0,28 | — |

## Qué tarda más en arrancar (antes del primer fotograma)
| Escena | Arranque | Por qué |
|---|---|---|
| Whittier con las reglas nuevas | **106 s** + 40 s del primer fotograma | importar abeto (48,6 s) y pino (24,2 s) en glTF |
| Halifax, primer plano | 182 s | construir 16.000 objetos (luego hay caché .blend: 6–8 s) |
| Enterrado 5 | 44–67 s por plano | se reconstruye la escena en cada plano |
| Centralia | 26 s por plano | ídem |
En los planos cortos el arranque pesa más que el render (Enterrado 5 «cuerda»: 52 s de arranque y 32 s de render).

Perfil de la escena de Whittier: importar modelos glTF, 79 s; evaluar la escena (biseles en miles de cajas), 29 s;
`cilindro()` con `bpy.ops`, 18 s (0,7 s por cilindro porque se vuelve lento con muchos objetos); asentar objetos y
optimizar, 6 s.

## Dónde ahorrar en el próximo vídeo (sin perder calidad)
1. **Guardar los modelos importados en .blend** (abeto y pino: de 73 s a ~1 s). Es el ahorro mayor y la imagen no cambia.
2. **Escena construida una vez por vídeo y guardada** (patrón `halifax2_escena.py`): cada plano abre la caché. De ~150 s a ~10 s por plano.
3. **Cilindros y esferas con bmesh** en vez de `bpy.ops` (−18 s por arranque).
4. **Nunca Cycles**: EEVEE con la base «cine» da el mismo aspecto (−95 % en esos planos).
5. **Volúmenes de humo solo en su plano** y con menos detalle cuando están lejos: ahí los fotogramas cuestan 4–5 veces más.
6. **Escenas de miles de objetos**: el optimizador por plano ya oculta lo que no se ve (2.343 de 4.109 en Whittier final). Con la regla de planos cerrados, se oculta aún más.
7. **Planos sin acción como imagen fija** + zoom de Remotion (`PlanoSync`): un fotograma en vez de 70–120.

Con 1–3, un vídeo de 8 planos pasa de ~20 min de arranques a ~2 min; el render por fotograma no cambia.

## Aplicado el 2026-12-14 (resultado medido)
- Modelos: el primer import se guarda en `~/ph_cache/blend/<id>.blend` y las siguientes veces se carga de ahí.
- `cilindro()` / `esfera()` con bmesh y malla compartida; el bisel de `caja()` va en la malla (no un modificador por objeto).
- **Whittier final: de 152 s a 41 s por arranque** (la escena se construye en 7 s en vez de 106 s). Imagen igual:
  PSNR 52,7 dB (más de 40 = no se nota). Wojtek: de ~90 s a 13 s. Centralia y Luna, sin errores.
- La caché de escena entera ya no compensa (solo quedan ~7 s de construcción). Los ~30 s restantes son la compilación
  de shaders de EEVEE en el primer fotograma, que pasa en cada proceso de Blender.
