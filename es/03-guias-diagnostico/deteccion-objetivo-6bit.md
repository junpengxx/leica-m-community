<p align="center"><a href="../../03-指南与自查/镜头识别与6bit编码.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/lens-detection-6bit.md">🇬🇧 English</a> | 🇪🇸 Español</a></p>

# Familia M9: detección de objetivo y codificación 6-bit

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: codificación 6-bit, detección de objetivo, selección manual, viñeteo, UV/IR

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD).** Las cuatro tienen detección 6-bit con Auto / Manual / Off, que se ajusta igual. Diferencia: la M Monochrom no tiene filtro de color, así que los datos del objetivo solo corrigen el viñeteo (más el registro EXIF y el enlace con el flash); no hay dominante de borde que corregir. Todo lo que abajo habla de dominante de color, borde rojo o filtros UV/IR que tiñen vale solo para los modelos en color (M9 / M9-P / M-E); no pongas un filtro UV/IR en la M Monochrom buscando corregir un tinte.

**En resumen: objetivo codificado → Auto; objetivo antiguo sin código →
selección manual. Con un gran angular equivocado fallan viñeteo y color.**

## Contexto: para qué sirve

Los objetivos M actuales llevan seis marcas blanco/negro (código 6-bit)
en la bayoneta. Un sensor en la montura de la cámara lee el patrón y,
junto con los marcos luminosos que levanta el objetivo, lo identifica.
El cuerpo usa esa información para tres cosas:

1. **Corregir viñeteo y dominante de color en los bordes**, más
   visible en gran angular a plena apertura. Ten en cuenta que el
   cuerpo no sabe qué diafragma has puesto en realidad (en los
   objetivos M es manual), así que la corrección es una aproximación
   según el modelo, no una medición.
2. **Datos EXIF**: la focal queda registrada y se muestra en la
   pantalla INFO.
3. **Control de flashes dedicados**, p. ej. el cabezal zoom del SF 58
   sigue la focal automáticamente.

Los objetivos antiguos (de antes de junio de 2006 aprox.) y la mayoría
de los de terceros no tienen código: hay que decirlo a mano. Sin código
no se resienten ni el enfoque ni la exposición; solo pierdes la
corrección automática y el registro EXIF.

## Qué aspecto tiene el código

Quita el objetivo y mira la cara de la montura: una fila de seis
pequeños hoyos rellenos de pintura negra o blanca es el código. No
tiene mucho sentido leerlo tú mismo; basta saber que «fila de marcas
blanco/negro = codificado». Algunos propietarios pintan códigos a mano
en objetivos antiguos para engañar al cuerpo, pero la pintura se gasta
y un patrón erróneo identifica mal el objetivo; la selección manual da
el mismo resultado y es más segura para quien empieza (experiencia de
la comunidad).

## Cómo ajustarlo

1. Pulsa **MENU**: **Lens Detection** es la primera opción.
2. Con código: **Auto**.
3. Sin código: **Manual** y elige el objetivo de la lista. La lista
   muestra números de artículo; muchos objetivos lo llevan grabado
   frente a la escala de profundidad de campo, así que ante la duda
   empareja por número.
4. **Off** desactiva la corrección por completo.
5. Recuerda cambiarlo al cambiar de objetivo; la selección manual no
   sigue al objetivo. Olvidarlo es el error más común.

Dos notas del manual:

- La lista manual solo contiene objetivos que se vendieron sin código.
  Los lanzados después de junio de 2006 aprox. existen solo con código
  y no están en la lista: esos ya llevan código, usa Auto.
- No dejes un objetivo sin código en Auto: una montura cromada puede
  reflejar señales falsas y el cuerpo puede identificarlo mal. Usa
  Manual con el modelo correcto, u Off.

Dos excepciones trifocales (manual): el Tri-Elmar-M 16-18-21mm no
transmite su focal, así que selecciónala a mano si la quieres en el
EXIF; el Tri-Elmar-M 28-35-50mm tiene acoplamiento mecánico y el
cuerpo conoce la focal, y el menú muestra solo el número 11 625: las
otras versiones (11 890, 11 894) quedan cubiertas por el mismo ajuste.

## Si te equivocas

- Modelo más angular que el real: sobrecorrección, esquinas aclaradas
  y teñidas.
- Modelo más cerrado u Off: queda el viñeteo y aparece dominante
  roja/cian en los bordes (ver
  [M9 / M9-P / M-E: borde rojo y dominante en gran angular](borde-rojo.md)).
- La focal del EXIF también queda mal, lo que lía la clasificación
  posterior.

## Qué focales lo necesitan más

- **28mm o menos (sobre todo 21, 18, 16mm)**: viñeteo y dominante en
  bordes son más fuertes; el ajuste debe ser exacto o se nota al
  momento.
- **35mm**: viñeteo visible a plena apertura; acertar ayuda.
- **50mm o más**: efecto menor, sobre todo EXIF y flash; aun así,
  acertar recorta un poco el viñeteo a plena apertura (pruebas de la
  comunidad).

## Objetivos de terceros

Los objetivos de terceros no están en la lista manual; lo habitual es
elegir el modelo Leica más parecido en focal y diseño y probar
(experiencia de la comunidad). Emparejamientos comunes recopilados por
la comunidad (de la tabla de códigos de La Vida Leica: solo como
referencia, verifícalos con tus propias fotos de prueba):

- Voigtländer 15mm f/4.5 → 16-18-21mm en el ajuste de 16mm;
- Zeiss Distagon 18mm f/4 ZM → Super-Elmar-M 18mm f/3.8;
- Zeiss Biogon 21mm f/2.8 ZM, Voigtländer 21mm f/4 →
  Elmarit-M 21mm f/2.8 ASPH (otra tabla de códigos sugiere para el
  Zeiss 21mm el Elmarit-M 21mm f/2.8 no ASPH: las tablas no
  coinciden, por verificar; prueba ambos contra una pared blanca);
- Zeiss Biogon 25mm f/2.8 ZM → Elmarit-M 24mm f/2.8 ASPH
  (solo la versión convertida a marcos de 35mm; la de marcos de
  28mm se empareja con otro modelo).

Para verificar: fotografía una pared blanca o un cielo uniforme y mira
el brillo y el color de las esquinas. Si sobrecorrige o se queda corto,
prueba el modelo vecino. En objetivos de terceros de 35mm o más, el
modelo Leica de la misma focal basta.

## Filtros UV/IR: en la M9 no, en la M8 sí

El débil corte IR de la M8 volvía morados los tejidos negros y exigía
filtro UV/IR en el objetivo, y sus correcciones suponen el filtro
puesto. El cristal más grueso de la M9 corta mucho más el IR y Leica indica
que ya no hacen falta filtros UV/IR externos. Según el FAQ de Leica
para compartir objetivos entre ambos cuerpos: de 35mm en adelante el
filtro puede quedarse puesto; más angular que 35mm no se recomienda,
porque el filtro causa dominante de color en las esquinas. Un filtro UV protector normal es otra cosa;
usarlo o no en la M9 es preferencia personal.

## Notas

- Hazte el hábito: cambiar de objetivo = revisar Lens Detection.
- Al comprar un objetivo moderno de segunda mano, comprueba que la
  pintura del código está intacta; si se pela, puede identificar mal.
- El firmware más nuevo reconoce objetivos más nuevos (ver la tabla de
  versiones en
  [Pasos para actualizar el firmware de la M9 / M Monochrom](actualizar-firmware.md)). Si un
  objetivo nuevo codificado no se reconoce en Auto, sospecha primero de
  un firmware viejo.

## Errores frecuentes

- «Los objetivos sin código no funcionan» — funcionan bien; selecciona
  a mano o usa Off. Enfoque y exposición no se ven afectados.
- «El código dice el diafragma al cuerpo» — no; la corrección de
  viñeteo es aproximada.
- «Off da una imagen más original» — con gran angulares, Off deja
  viñeteo y dominante en bordes que el procesado puede no arreglar del
  todo. Elegir el modelo correcto suele ser mejor.
- «Un filtro UV/IR de M8 es más seguro también en la M9» — la M9
  no lo necesita; dejarlo puesto vale de 35mm en adelante, pero más
  angular que 35mm introduce dominante en las esquinas.

## Objetivos que no se deben montar (según el manual)

La mayoría de objetivos M encajan, pero el manual lista excepciones: el Hologon 15mm f/8, el Summicron 50mm f/2 con rango de enfoque cercano y el Elmar 90mm f/4 retráctil de 1954–1968 no se deben usar; nunca retraigas un objetivo retráctil en la cámara (excepto el Macro-Elmar-M 90mm f/4 actual): puede dañar el cuerpo.


## Códigos 6-bit habituales

Negro=1, blanco=0, lectura en sentido horario con el código a las 12. Tabla completa en La Vida Leica (Fuentes).

| Objetivo | Código | Patrón | Terceros |
|---|---|---|---|
| Elmarit-M 21 f/2.8 ASPH | 011000 | ⬜⬛⬛⬜⬜⬜ | Voigtländer 21 f/4、Zeiss Biogon 21 f/2.8 |
| Elmarit-M 24 f/2.8 ASPH | 011001 | ⬜⬛⬛⬜⬜⬛ | Zeiss Biogon 25 f/2.8 |
| Elmarit-M 28 f/2.8 ASPH | 011100 | ⬜⬛⬛⬛⬜⬜ | Zeiss Biogon 28 f/2.8 |
| Summicron-M 28 f/2 ASPH | 011010 | ⬜⬛⬛⬜⬛⬜ | Voigtländer 28 f/1.9 / f/3.5 |
| Summicron-M 35 f/2 IV | 000110 | ⬜⬜⬜⬛⬛⬜ | Zeiss Biogon 35 f/2 |
| Summicron-M 35 f/2 ASPH | 011110 | ⬜⬛⬛⬛⬛⬜ | Voigtländer 35 f/1.7 Ultron |
| Summilux-M 35 f/1.4 ASPH | 011101 | ⬜⬛⬛⬛⬜⬛ | Voigtländer 40 f/1.4 Nokton |
| Summarit-M 35 f/2.5 | 101011 | ⬛⬜⬛⬜⬛⬛ | Voigtländer 35 f/2.5 |
| Summicron-M 50 f/2 IV/V | 100001 | ⬛⬜⬜⬜⬜⬛ | Zeiss Planar 50 f/2 |
| Summilux-M 50 f/1.4 ASPH | 100000 | ⬛⬜⬜⬜⬜⬜ | Voigtländer 50 f/1.5 Nokton、Zeiss C Sonnar 50 f/1.5 |
| Summarit-M 50 f/2.5 | 101100 | ⬛⬜⬛⬛⬜⬜ | Voigtländer 50 f/2.5 |
| Noctilux-M 50 f/0.95 ASPH | 110001 | ⬛⬛⬜⬜⬜⬛ | — |
| APO-Summicron-M 75 f/2 ASPH | 100100 | ⬛⬜⬜⬛⬜⬜ | — |
| Summilux-M 75 f/1.4 | 100011 | ⬛⬜⬜⬜⬛⬛ | — |
| APO-Summicron-M 90 f/2 ASPH | 100101 | ⬛⬜⬜⬛⬜⬛ | — |
| Elmarit-M 90 f/2.8 | 100110 | ⬛⬜⬜⬛⬛⬜ | — |

Solo afecta a la corrección en cámara y al EXIF; verifica en una pared blanca. Tabla completa aquí: [Tabla completa 6-bit](tabla-completa-codigos-6bit.md)

## Fuentes

- Manual de M9/M9-P, sección de detección de objetivo (Auto/Manual/Off,
  alcance de la lista manual, notas trifocales):
  https://www.libble.eu/leica-m9p/online-manual-692091/?page=0128
- La Vida Leica: Leica Lens Codes (tabla de códigos, emparejamientos de
  terceros):
  https://lavidaleica.com/content/leica-lens-codes
- Ken Rockwell: Leica M9 Lens Compatibility (lista manual, qué hace el
  código):
  https://www.kenrockwell.com/leica/m9/lens-compatibility.htm
- Reseña M9/M9-P de Chuck Hawks (pruebas de viñeteo con selección
  manual):
  https://chuckhawks.com/leicaM9_camera.htm
- yukosteel: plantilla de codificación 6-bit imprimible en 3D (STL) y resumen del sistema:
  https://www.printables.com/model/857677-leica-m-mount-6bit-lens-coding-template/files
- Incluido en este archivo: [uncoded, corrección de metadatos de objetivo](../02-herramientas-reparacion/uncoded.md) (reescribe el nombre de objetivo prestado en los DNG)
- Manual de la M Monochrom (el menú incluye Lens detection, reconocimiento por codificación 6-bit): https://manualmachine.com/leica/10771/1339199-user-manual/

