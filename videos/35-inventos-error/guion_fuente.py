# Genera guion.json, guion.md y voz_bloqueN.txt del vídeo 35 (14 inventos descubiertos por error)
import json
B = [
 [("gancho", "Un ingeniero se dio cuenta de que la chocolatina se le había derretido en el bolsillo. Un químico se olvidó de lavarse las manos antes de cenar. Y dos astrónomos pasaron semanas limpiando caca de paloma de una antena. Los tres cambiaron el mundo por error. Estos son dieciséis inventos que nadie estaba buscando… y el número uno empezó con unas palomas.",
   "Cortes rápidos: chocolatina derritiéndose junto al radar · mano en el plato · antena de cuerno con palomas · rótulo «16 INVENTOS POR ERROR». Después, la intro del canal."),
  ("16", "Número dieciséis. Filadelfia, mil novecientos cuarenta y tres. Richard James, ingeniero naval, busca un muelle que mantenga firmes los instrumentos de los barcos cuando hay oleaje. Uno de sus muelles se cae de la estantería… y en vez de quedarse quieto, baja andando: escalón a escalón, hasta el suelo, y se queda de pie. Su mujer, Betty, buscó el nombre en el diccionario: Slinky. En la primera demostración, en unos grandes almacenes de Filadelfia, vendieron cuatrocientos en noventa minutos.",
   "Astillero de Filadelfia · barco con instrumentos · muelle cayendo de una estantería y bajando escalones · grandes almacenes de los años cuarenta."),
  ("15", "Número quince. Battle Creek, Michigan, finales del siglo diecinueve. Los hermanos Kellogg dirigen un balneario de salud y buscan algo más fácil de digerir que el pan. Un día dejan trigo cocido a medias para atender un asunto urgente. Cuando vuelven, está duro y pasado. En vez de tirarlo, lo pasan por los rodillos… y en lugar de una masa salen copos. Los tuestan, y a los pacientes les encantan. Años después probaron con maíz. Así nacieron los copos de maíz, los Corn Flakes.",
   "Balneario victoriano · cocina con olla de trigo · rodillos sacando copos · cuenco de cereales con leche."),
  ("14", "Número catorce. Cincinnati, años treinta. La empresa Kutol fabrica una masa blanda para limpiar el hollín de las paredes empapeladas. Pero las casas dejan de calentarse con carbón, las paredes ya no se ensucian… y las ventas se hunden. Hasta que una maestra, Kay Zufall, descubre que sus alumnos la usan para modelar figuras. Le quitan el detergente, le añaden colores y un olor suave. En mil novecientos cincuenta y seis sale a la venta con otro nombre: Play-Doh.",
   "Salón antiguo con papel pintado y hollín · bote de masa blanca · aula con niños modelando · botes de colores."),
  ("13", "Número trece. París, mil novecientos tres. El químico Édouard Bénédictus tira sin querer un matraz de cristal al suelo. Se rompe… pero los trozos no salen volando. Se quedan pegados, con la forma del matraz. Dentro había quedado una capa seca de un plástico, el nitrato de celulosa, que sujetaba el vidrio. Años después leyó sobre heridos por cristales en accidentes de coche. Así nació el vidrio laminado, el que hoy llevan casi todos los parabrisas.",
   "Laboratorio de 1903 · matraz cayendo a cámara lenta y rompiéndose sin dispersarse · coche antiguo · parabrisas moderno con grieta en tela de araña."),
  ("12", "Número doce. Universidad Johns Hopkins, mil ochocientos setenta y ocho. Constantin Fahlberg trabaja hasta tarde con derivados del alquitrán y se va corriendo a cenar… sin lavarse las manos. El pan le sabe dulce. Todo le sabe dulce. Vuelve al laboratorio y empieza a probar, uno a uno, los productos de su mesa. Uno de ellos era trescientas veces más dulce que el azúcar. Lo llamó sacarina.",
   "Laboratorio de noche con frascos · mesa de cena con pan · manos con brillo químico · cifra «×300»."),
 ],
 [("11", "Número once. Delaware, seis de abril de mil novecientos treinta y ocho. Roy Plunkett, químico de DuPont, abre una bombona llena de un gas para frigoríficos… y no sale nada. La bombona pesa lo mismo que antes, así que el gas sigue ahí. La corta por la mitad y dentro encuentra un polvo blanco y resbaladizo. El gas se había convertido solo en un plástico al que casi nada se le pega. Hoy lo conoces como teflón.",
   "Planta química · bombona de gas en la báscula · bombona cortada con polvo blanco · sartén moderna."),
  ("10", "Número diez. Londres, mil ochocientos cincuenta y seis. William Perkin tiene dieciocho años y en vacaciones intenta fabricar quinina, el único remedio contra la malaria. Le sale un lodo negro. Al limpiarlo con alcohol, el matraz se tiñe de un morado intenso. Hasta entonces, ese color salía de unos caracoles de mar y costaba una fortuna. Perkin patentó el primer tinte artificial de la historia… y se hizo rico antes de cumplir veinte años.",
   "Laboratorio casero victoriano · matraz con líquido morado · telas moradas colgando · caracoles marinos · cifra «18 AÑOS»."),
  ("9", "Número nueve. Mil novecientos cuarenta y dos, en plena guerra. Un equipo de Kodak busca un plástico transparente para las miras de los fusiles. Harry Coover prueba uno que se pega a todo lo que toca. Inútil: lo descartan. Nueve años después, trabajando en las cabinas de los aviones a reacción, vuelve a encontrárselo y esta vez se da cuenta de lo que tiene. Pegaba dos piezas en segundos, sin calor ni presión. Lo vendieron como Super Glue. Y en la guerra de Vietnam se llegó a usar en espray para cerrar heridas en el campo de batalla, hasta que llegaban al hospital. Y el siguiente, seguramente lo llevas puesto ahora mismo.",
   "Mira de fusil de la Segunda Guerra Mundial · gota que pega dos placas · cabina de avión a reacción · tubo de pegamento."),
 ],
 [("8", "Número ocho. Suiza, mil novecientos cuarenta y uno. George de Mestral vuelve de cazar en los Alpes con su perro, los dos cubiertos de cardos. Mientras se los quita, se pregunta por qué se agarran tan fuerte. Los mira al microscopio: están llenos de diminutos ganchos que se enganchan en cualquier pelo o tela. Tardó diez años en copiar ese mecanismo con nailon. Lo llamó velcro, de velours y crochet: terciopelo y gancho. Al principio, el mundo de la moda lo rechazó por feo. Lo que lo salvó fue el espacio: la NASA lo usaba para que las cosas no salieran flotando dentro de las naves.",
   "Prado alpino con perro · cardos en el pelaje · vista al microscopio de los ganchos · tira de velcro abriéndose."),
  ("7", "Número siete. Mil ochocientos treinta y nueve. Charles Goodyear lleva años obsesionado con el caucho, que en verano se derrite y en invierno se rompe. Está arruinado y ha pasado por la cárcel por deudas. Un día, una mezcla de caucho y azufre cae sobre una estufa caliente. Esperaba que se derritiera… pero se endurece, como el cuero, y sigue siendo elástico. Lo llamó vulcanización. Sin eso no habría neumáticos. Pero Goodyear murió en mil ochocientos sesenta lleno de deudas. La famosa marca de neumáticos se fundó casi cuarenta años después, y no tiene nada que ver con su familia: solo lleva su nombre en su honor.",
   "Taller del siglo XIX · estufa de hierro al rojo · trozo de caucho chamuscado que rebota · neumático moderno."),
  ("6", "Número seis. Mil novecientos sesenta y ocho. Spencer Silver, químico de 3M, intenta crear un pegamento superfuerte… y le sale uno que apenas pega. Se puede despegar y volver a pegar sin dejar marca. Nadie sabe para qué sirve. Seis años después, su compañero Art Fry está harto de que los marcapáginas se le caigan del libro de canciones en el coro de la iglesia. Pone un poco de ese pegamento en un papel. En mil novecientos ochenta salen a la venta los pósits. Y al principio casi nadie los compraba. Hasta que 3M regaló muestras en las oficinas de una ciudad de Idaho. Casi todos los que los probaron quisieron más.",
   "Laboratorio de 3M · gota de adhesivo · iglesia con coro y libro de himnos · torre de notas amarillas."),
 ],
 [("5", "Número cinco. Mil novecientos cuarenta y cinco. Percy Spencer, ingeniero de Raytheon, trabaja junto a un magnetrón, la pieza que genera las ondas de los radares. De repente nota que la chocolatina que llevaba en el bolsillo se ha derretido. Al día siguiente pone granos de maíz junto al aparato… y empiezan a saltar palomitas. Ese mismo año su empresa pidió la patente. El primer microondas medía casi dos metros y pesaba más que una nevera. Durante años solo lo compraban restaurantes, barcos y trenes. Y atención al número tres, porque es un error que hoy mantiene vivas a millones de personas.",
   "Sala de radares de la guerra · bolsillo con chocolate derretido · maíz saltando · primer microondas gigante."),
  ("4", "Número cuatro. Alemania, ocho de noviembre de mil ochocientos noventa y cinco. Wilhelm Röntgen experimenta con un tubo de rayos catódicos tapado con cartón negro. En la oscuridad, una pantalla al otro lado de la mesa empieza a brillar. Algo invisible atraviesa el cartón. Lo llama rayos X, porque no sabe qué es. Semanas después hace una foto de la mano de su mujer: se ven los huesos y el anillo. Ella dijo que había visto su propia muerte. En pocos meses, médicos de todo el mundo los usaban para buscar balas y huesos rotos. Röntgen se negó a patentarlos: quería que fueran de todos. En mil novecientos uno recibió el primer premio Nobel de Física de la historia.",
   "Laboratorio oscuro · tubo de cristal con brillo verde · pantalla fluorescente · radiografía de una mano con anillo."),
  ("3", "Número tres. Mil novecientos cincuenta y seis. Wilson Greatbatch está montando un aparato para grabar los latidos del corazón. Mete la mano en la caja y coge la resistencia equivocada: cien veces más grande de lo que tocaba. El circuito, en vez de grabar, empieza a dar pulsos eléctricos regulares: uno por segundo, como un corazón. Greatbatch se dio cuenta de lo que tenía en las manos. Fue el origen del marcapasos implantable, que hoy mantiene vivas a millones de personas.",
   "Taller de electrónica · caja de resistencias de colores · osciloscopio con pulsos · marcapasos en la mano · corazón latiendo."),
 ],
 [("2", "Número dos. Londres, septiembre de mil novecientos veintiocho. Alexander Fleming vuelve de vacaciones y encuentra su laboratorio hecho un desastre. Había dejado placas con bacterias sin limpiar, y en una ha crecido un moho. Alrededor del moho, las bacterias han muerto. Ese moho, el Penicillium, producía una sustancia que mataba bacterias. La llamó penicilina. Fue el primer antibiótico… y empezó con un descuido antes de irse de vacaciones.",
   "Laboratorio desordenado · placa de Petri con el círculo limpio alrededor del moho · vista al microscopio · frascos de penicilina de los años cuarenta."),
  ("1", "Número uno. Nueva Jersey, mil novecientos sesenta y cuatro. Arno Penzias y Robert Wilson usan una enorme antena con forma de cuerno, y oyen un zumbido que no se va. Venga de donde venga el cielo, siempre está ahí. Sospechan de unas palomas que anidan dentro y lo dejan todo perdido. Las sacan, limpian la antena… y el zumbido sigue. No eran las palomas. Era el eco del Big Bang: la luz más antigua del universo. Les dieron el premio Nobel.",
   "Antena de cuerno en un prado · palomas dentro · científicos limpiando · el cielo que se convierte en el mapa del fondo de microondas · medalla del Nobel."),
  ("cierre", "Dieciséis errores que cambiaron el mundo. Una chocolatina derretida, un muelle que se cae, unas manos sin lavar, unas palomas en una antena… La próxima vez que algo te salga mal, piénsalo dos veces: a lo mejor acabas de inventar algo. ¿Cuál te ha sorprendido más? Te leo en los comentarios.",
   "Collage de los 16 inventos · logo del canal · «¿CUÁL TE HA SORPRENDIDO MÁS?»."),
 ],
]
F = [x for b in B for x in b]
G = [["gancho","16","15","14"],["13","12","11","10"],["9","8","7"],["6","5","4"],["3","2","1","cierre"]]
import re
NUM = {14:"catorce",13:"trece",12:"doce",11:"once",10:"diez",9:"nueve",8:"ocho",7:"siete",6:"seis",5:"cinco",4:"cuatro",3:"tres",2:"dos",1:"uno"}
# renumbrar: el 14 viejo pasa a ser el 14 (igual); los ids ya son los finales salvo los antiguos 14..1, que siguen igual
B = [[next(x for x in F if x[0] == i) for i in g] for g in G]
J = [{"bloque": i + 1, "partes": [{"id": a, "say": s} for a, s, v in b]} for i, b in enumerate(B)]
json.dump(J, open("guion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md = ["# Guion — «16 inventos descubiertos por error» (vídeo 35)", "",
      "Cinco bloques de unos 2 min; cada bloque es UN audio de ElevenLabs (Dan, Multilingual v2, Speed 1.0) → `voz_eleven/bloqueN.mp3`.", ""]
tot = 0
for i, b in enumerate(B):
    md.append(f"## Bloque {i + 1}"); md.append("")
    txt = []
    for a, s, v in b:
        md += [f"[{a}] > {s}", f"Visual: {v}", ""]; txt.append(s); tot += len(s.split())
    open(f"voz_bloque{i + 1}.txt", "w", encoding="utf-8").write("\n\n".join(txt) + "\n")
    print(i + 1, sum(len(s.split()) for s in txt), "palabras")
md += ["## Fuentes",
 "- Play-Doh: Smithsonian Magazine «The accidental invention of Play-Doh»; Strong Museum of Play.",
 "- Vidrio laminado: Wikipedia «Laminated glass»; McGill Office for Science and Society.",
 "- Sacarina: Science History Institute «The pursuit of sweet»; American Heritage.",
 "- Teflón: Science History Institute «Roy J. Plunkett»; APS News (abril 2021).",
 "- Malva de Perkin: Science History Institute; Linda Hall Library; RSC.",
 "- Super Glue: Lemelson-MIT «Harry Coover»; NBC News (2011); Military Times.",
 "- Velcro: Lemelson-MIT «George de Mestral»; OMPI «The Velcro IP story».",
 "- Vulcanización: Lemelson-MIT «Charles Goodyear»; Linda Hall Library.",
 "- Pósit: Lemelson-MIT «Art Fry & Spencer Silver»; National Inventors Hall of Fame; HISTORY.",
 "- Microondas: IEEE Spectrum «A history of the microwave oven»; APS News (oct. 2015); patente US2495429.",
 "- Rayos X: APS News «November 8, 1895: Roentgen's discovery of X-rays».",
 "- Marcapasos: Universidad de Buffalo «Internal pacemaker»; Lemelson-MIT «Wilson Greatbatch».",
 "- Penicilina: American Chemical Society «Discovery and development of penicillin».",
 "- Fondo cósmico de microondas: APS News; Smithsonian Magazine «How two pigeons helped scientists confirm the Big Bang theory»; Nokia Bell Labs.",
 "", "Notas: el chocolate de Spencer y el cardo de Mestral son relatos de los propios inventores; las fechas varían ±1 año según la fuente (se usa la más citada)."]
open("guion.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
print("total", tot, "palabras ~", round(tot / 2.7 / 60, 1), "min de voz")
