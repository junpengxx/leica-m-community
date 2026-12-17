<p align="center"><a href="../../03-指南与自查/黄斑对焦自查.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/rangefinder-check.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Familia M9: comprobación de enfoque del telémetro (parche)

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: parche telemétrico, telemetría, error de enfoque, infinito, calibración, CLA

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD).** Las cuatro comparten el mismo sistema de visor/telémetro; las tres comprobaciones valen para todas. Dos diferencias: la M-E no tiene palanca de previsualización de marcos (no afecta a estas comprobaciones) y el acceso al ajuste vertical cambia: tras el punto rojo en la M9 / M-E, pero tras el pequeño tornillo decorativo en ese lugar en la M9-P / M Monochrom, que no tienen punto rojo («retirar el punto rojo» abajo solo vale para la M9 / M-E).

**En resumen: juzga primero la precisión con tres comprobaciones — infinito, fotos a corta distancia y alineación vertical — y luego decide la reparación; no empieces girando tornillos.**

## Contexto: qué significa «preciso»

El parche en el centro del visor muestra dos imágenes: la escena vista
directamente y la reflejada por el telémetro. Al girar el anillo de enfoque
se desplazan lateralmente; cuando coinciden en una, el objetivo está
enfocado a esa distancia.

Los problemas del telémetro tienen tres formas típicas:

- **Desplazamiento horizontal**: el objetivo está a infinito pero las dos
  imágenes aún no llegan a coincidir (o coinciden antes). Es la deriva de
  calibración más común.
- **Desplazamiento vertical**: las dos imágenes están desplazadas arriba/abajo
  y nunca se fusionan por mucho que gires el anillo. Suele ser señal de un
  golpe o de ajuste desviado, y cansa la vista.
- **Problema de linealidad**: preciso a infinito, erróneo a corta distancia
  (o al revés). La proporción telemétrica entre distancias está mal; un
  simple desplazamiento no lo arregla.

Aparte, un parche tenue, empañado y de bordes blandos indica óptica del
visor/telémetro sucia o envejecida. Eso no es calibración y tampoco es un
desmontaje para hacer en casa.

## Las tres comprobaciones

Necesitas un objetivo con recorrido de enfoque normal en el que confíes
(35mm o 50mm; los más largos y luminosos revelan mejor el error y van bien
para inspeccionar). Mantén el ojo centrado en el visor; si usas gafas,
confirma primero que ves nítidos los bordes del parche. Cámara firme y
objetivos con bordes claros.

### Comprobación 1: infinito

1. Gira el objetivo a infinito (hasta el tope).
2. Apunta al borde de un edificio **muy lejano**, una antena o una ladera
   distante: cuanto más lejos, mejor, idealmente más de un kilómetro (las
   referencias de calibración usan objetivos a 3 km o más, o la luna/las
   estrellas); unos cientos de metros solo sirven como comprobación
   aproximada, y un edificio a unas decenas de metros no es infinito.
3. Las dos imágenes del parche deberían coincidir exactamente, sin
   desplazamiento horizontal ni vertical.
4. Gira el anillo un poco hacia atrás desde infinito: las imágenes deben
   separarse suavemente y coincidir de nuevo justo en la marca de infinito
   al volver.

### Comprobación 2: fotos a corta distancia

1. Con un objetivo luminoso a plena abertura (o casi), fotografía a unos
   0,7–1 m texto de alto contraste, lomos de libros o una regla. Mantén el
   motivo paralelo a la cámara; si fotografías una regla en ángulo, anota
   qué marca enfocaste.
2. Haz 3–5 fotos del mismo motivo reenfocando cada vez; un fotograma no
   prueba nada.
3. Comprueba el enfoque real al 100 % en un ordenador. Si en el parche se ve
   bien pero el enfoque cae sistemáticamente por delante o por detrás en
   todos los fotogramas, hay un problema de calibración. No juzgues en la
   pequeña pantalla de la cámara: no se ve con suficiente claridad al ampliar.
4. Si puedes, añade una prueba a media distancia (unos 10 m es el punto de comprobación habitual; 3–5 m como aproximación): infinito,
   corta y media distancia precisos es lo que «preciso» significa de verdad.

### Comprobación 3: alineación vertical

1. Apunta a una línea horizontal clara (un tejado lejano, el marco de una
   ventana) y gira el anillo hasta que las dos imágenes coincidan lateralmente.
2. Mira si la línea horizontal aparece desplazada arriba/abajo dentro del
   parche, partida en dos niveles.
3. Un desplazamiento vertical presente a infinito y a corta distancia, sin
   cambiar al enfocar, es un problema de calibración vertical. No intentes
   cancelarlo con el ajuste horizontal.

## Descarta el objetivo antes de culpar al cuerpo

Un parche impreciso no es necesariamente culpa del cuerpo. Cruza pruebas:

- Repite las tres comprobaciones con un segundo objetivo en el mismo cuerpo:
  el mismo error con ambos apunta al cuerpo; error solo con uno apunta a ese
  objetivo (leva de enfoque, posición de elementos, etc.).
- Prueba el mismo objetivo en otro cuerpo (de un amigo o de una tienda):
  misma lógica.
- Cuidado con el error de enfocar y reencuadrar: enfocar de cerca a plena
  abertura y luego girar la cámara desplaza el plano de enfoque. Eso no es
  un fallo. En las fotos de prueba no reencuadres: dispara a lo que enfocaste.
- Algunos objetivos luminosos tienen desplazamiento de foco (el foco se mueve
  al cerrar el diafragma). Prueba a la abertura que piensas usar; no pruebes
  a plena abertura, dispares dos pasos cerrado y culpes al cuerpo.

Envía el cuerpo solo cuando esté confirmado, y di al reparador exactamente
qué encontraste: qué comprobación falló, por cuánto y con qué objetivo. Eso
vale mucho más que «enfoca por delante».

## Qué hacer con el resultado

- Infinito, corta distancia y vertical precisos: no hay problema.
- Solo infinito ligeramente desviado, corta distancia desviada en el mismo
  sentido: deriva de calibración horizontal. Existen tutoriales de la
  comunidad, pero mira los riesgos de abajo; sin experiencia, envíala a
  reparar o que se calibre durante un CLA (revisión completa).
- Infinito preciso, corta distancia desviada: problema de linealidad que
  necesita calibración iterativa repetida a infinito y a corta distancia.
  A un profesional; no experimentes.
- Desplazamiento vertical, o parche tenue/empañado: a inspección; no la
  abras tú mismo. El ajuste vertical tiene un acceso y unas herramientas más
  delicados, y hacerlo mal desordena también el horizontal.

## Riesgos de ajustarlo tú mismo (dichos claramente)

Los tutoriales de la comunidad describen dos ajustes accesibles (horizontal/
infinito y vertical), pero «ajustable» no significa «apto para principiantes»:

- Los puntos de ajuste son pequeños; herramientas inadecuadas resbalan y
  rayan, y presionar el brazo del telémetro puede convertir una simple
  deriva en daño mecánico.
- El ajuste vertical implica retirar el punto rojo y usar una herramienta excéntrica especial por su orificio (M8/M9 necesitan la herramienta especial, no la llave hexagonal usada desde la M240);
  piezas pequeñas y un sellado mal rehecho dejan marcas que afectan al
  aspecto y al valor de reventa.
- Ajustar infinito sin verificar corta distancia produce fácilmente
  «infinito arreglado, corta distancia peor»; los problemas de linealidad no
  se resuelven con estos dos ajustes en absoluto.
- Sin registrar la posición original, un ajuste estropeado no se puede
  deshacer, y el reparador tendrá un diagnóstico más difícil.

Conclusión: compruébalo tú mismo sin problema; deja el ajuste a un
profesional. Si insistes en hacerlo tú, sopesa primero el coste del fracaso,
no solo la historia de éxito de un tutorial.

## Notas

- Al inspeccionar un cuerpo usado, haz estas comprobaciones junto con la de
  [corrosión del CCD](corrosion-ccd.md): sensor y telémetro son los dos
  puntos más importantes en una M9 usada.
- Los motivos necesitan luz suficiente. El parche es naturalmente tenue a
  contraluz o en la oscuridad; no confundas «difícil de ver» con «impreciso»:
  cambia de ángulo o sombrea la ventana del visor y mira otra vez.
- Un cuerpo recién golpeado que pasa las tres comprobaciones merece aun así
  un tiempo de observación; el desplazamiento puede aparecer después.

## Errores comunes

- «Coincide en el edificio de enfrente, luego infinito está bien»: no está
  bastante lejos; el juicio no vale.
- «Coincidencia en el parche garantiza foto nítida»: el parche muestra la
  lectura del telémetro; el enfoque real del objetivo se verifica con fotos
  de prueba. Pueden discrepar.
- «El error de foco se arregla con un giro de tornillo»: horizontal, vertical
  y linealidad son tres problemas distintos; solo el primero es relativamente
  sencillo.
- «Otro objetivo fue preciso, luego el cuerpo está bien»: ese objetivo puede
  simplemente compensar el error del cuerpo. Cuenta el acuerdo entre dos o
  más objetivos.

## Fuentes

- Photo.net, discusión de calibración telemétrica (objetivo o cuerpo primero, infinito como referencia, ajuste de linealidad): https://www.photo.net/forums/topic/21815-rangefinder-calibration/
- L-Camera-Forum, los tres ajustes telemétricos de la serie M y riesgos de herramientas: https://www.l-camera-forum.com/topic/335096-m11-35mm-summilux-fle-wide-open-f14-infinity-focus-expectation-on-focus-point/page/3/
- Comprobaciones de compra de una M usada (prueba de coincidencia a infinito): https://elle-et-lui-photographie.fr/en/journal/leica-m-doccasion-les-points-a-verifier-avant-dacheter
- 35mmc, los tres ajustes telemétricos de la serie M (horizontal/vertical/linealidad) y calibración iterativa: https://www.35mmc.com/11/03/2018/leica-rangefinder-well-calibrated/
- Thorsten Overgaard, ajuste del telémetro en la familia M9 (tornillo vertical tras el logotipo; en la M9-P / M Monochrom, tras el pequeño tornillo decorativo donde iría el logotipo): https://www.overgaard.dk/leica-M9-digital-rangefinder-camera-page-7.html
