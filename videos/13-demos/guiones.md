# Demos de los 10 estilos (sin voz ni música) — guion y desglose técnico

## 1 · Historia y misterios — documental Vox (`Demo1Historia`, 25 s)
**Tema:** «El hombre que sobrevivió a Hiroshima y a Nagasaki» (Tsutomu Yamaguchi).
**Guion:** Este hombre sobrevivió a DOS bombas atómicas. / 6 de agosto de 1945: HIROSHIMA. / Herido, vuelve a casa… a NAGASAKI. /
Tres días después, la SEGUNDA bomba. / Y vivió hasta los 93 años.
**Animación:** recortes de periódico con textura de papel viejo y bordes rasgados bajo una lámpara cálida que se balancea → mapa
oscuro real de Japón (d3-geo) con destello en Hiroshima y ruta luminosa de ~300 km a Nagasaki, cámara deslizándose → línea de
tiempo vertical que se enciende (6, 7 y 9 de agosto) → necrológica de 2010 (bucle con el inicio). Subtítulos sans en blanco,
claves en amarillo con brillo.

## 2 · Espacio y astronomía — 3D Three.js (`Demo2Espacio`, 24 s)
**Tema:** «En Venus un día dura más que un año».
**Guion:** En Venus, un DÍA dura más que un AÑO. / Tarda 225 días en dar la vuelta al Sol… / …pero 243 en girar sobre sí mismo. /
Y gira AL REVÉS: allí el Sol sale por el OESTE. / Un día más largo que un AÑO. (243 = rotación sideral; el día solar son 117.)
**Animación (React Three Fiber):** campo de 1500 estrellas; Venus con textura de nubes en bandas generada por código y halo
atmosférico aditivo; el Sol como única luz puntual (terminador marcado). Cámara: órbita lenta cerca de Venus por el lado iluminado
→ se eleva para ver el Sol y la órbita cian que se dibuja mientras Venus avanza → vuelve a Venus (bucle). Contadores futuristas
que suben (225 / 243 días) y un punto rosa en la superficie para ver el giro retrógrado. Subtítulos limpios, claves en cian.
