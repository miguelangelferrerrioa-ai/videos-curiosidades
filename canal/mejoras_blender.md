# Por qué se ven planos los renders y qué se ha cambiado (2026-12-13)

Todo está aplicado en `motor/blender_base.py`, que usan las escenas de los vídeos 36 en adelante.

## Diagnóstico de las imágenes
1. **Luz sin dirección:** cielos HDRI nublados más un sol débil y casi a la espalda de la cámara. Las caras que ve la cámara
   quedan iguales de iluminadas, no hay sombras que den volumen y el cielo y la montaña acaban del mismo gris azulado.
2. **Poco contraste:** con la vista «Standard» las luces se queman y las sombras se empastan. Además, la niebla general lo
   apagaba todo.
3. **Encuadre:** el sujeto (torre, boca del túnel, búnker) es pequeño o está cortado, con media imagen de cielo o agua vacía.
   No hay nada en primer plano ni profundidad.
4. **Materiales:** la misma textura repetida o ruido liso, con rugosidad uniforme y sin suciedad en las esquinas. Por eso
   parecen de juguete.

## Cambios (casi sin coste de render)
1. **Luz de cine.** El sol se coloca *respecto a la cámara* en cada plano (`sol_rel`): unos 55° para una luz de 3/4 que
   modela los volúmenes, y de 120° a 160° para contraluz con borde de luz. Cielo HDRI flojo (0,3–0,8) para que mande el sol
   (relación de luces de 4:1), sol cálido y ambiente frío. En interiores, la luz entra por la ventana con una niebla muy
   ligera que dibuja los rayos, y un foco sobre lo importante.
2. **Color.** AgX con el look «Punchy»: más rango dinámico sin quemar el cielo y con color saturado. Exposición +0,3.
   *Bloom* suave en el compositor y viñeta y grano en Remotion.
3. **Encuadre.** El sujeto ocupa de 1/3 a 1/2 del cuadro, la cámara va baja (1,6–2 m, a la altura de una persona) con
   objetivos de 30–35 mm, hay elementos en primer plano (farolas, barreras, rocas) y desenfoque de cámara (`f` de 2 a 4) en
   los planos cercanos.
4. **Materiales sin geometría (`variar()`):** manchas grandes de color y rugosidad con ruido en coordenadas del mundo (rompe
   la repetición), suciedad en las esquinas con el nodo de oclusión ambiental, texturas PBR reales de Poly Haven con mapa
   normal y biseles en las aristas para que atrapen la luz. Las montañas usan roca en las pendientes y nieve en lo llano
   (`mat_ladera`).
5. **Render rápido.** EEVEE con 16 muestras en borrador, trazado de rayos en pantalla con eliminación de ruido, iluminación
   indirecta rápida (fast GI) y sombras suaves con dos rayos. Los árboles reales, que son pesados, se usan solo en las
   imágenes fijas.
