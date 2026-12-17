<p align="center"><a href="../../03-指南与自查/快门数怎么看.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/shutter-count.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Cómo consultar el contador de disparos de la familia M9

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: contador de disparos, menú oculto, menú de servicio, NumExposures, CCD ID

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD).** Hay registro de acceso al menú oculto y lectura de NumExposures en las cuatro; el método es el mismo. Diferencia: los ajustes de calibración internos (p. ej. Colour Shading en los modelos en color) varían según modelo y firmware: en cualquiera de ellas, mira solo el contador y no cambies nada.

**En resumen: los menús normales de la M9 no muestran contador; lee NumExposures en Body Debug Data dentro del menú oculto — solo mirar, no cambiar nada, y apagar.**

## Contexto: por qué está escondido

La generación M9 no tiene contador de disparos para el usuario. No se te ha
escapado: no existe. El menú oculto (de servicio) que circula en la
comunidad es un método no oficial que Leica nunca publicó en el manual. Hay registro de acceso en M9 / M9-P / M-E / M Monochrom (versión CCD).
Además del contador contiene elementos de calibración para técnicos, así que
recuerda una regla antes de entrar: **mirar, no tocar**.

El contador dice cuántas veces ha disparado el cuerpo; no prueba su estado.
Cuidados, almacenamiento, golpes y corrosión del sensor no están en ese
número. Al comprar de segunda mano, léelo junto con la
[comprobación de corrosión del CCD](corrosion-ccd.md) y la del
[telémetro](comprobar-telemetro.md).

## Pasos

1. Enciende; comprueba que la batería tiene carga y la tapa inferior está puesta.
2. Pulsa **DELETE**, luego en el mando direccional: **Arriba, Arriba, Abajo,
   Abajo, Abajo, Abajo, Izquierda, Izquierda, Izquierda, Derecha, Derecha,
   Derecha**, y luego pulsa **INFO**.
3. Busca **Body Debug Data**, entra con SET y mira **NumExposures**: ese es
   el contador de disparos. Anótalo o fotografía la pantalla.
4. En el mismo menú, **Hardware IDs** muestra el CCD ID (la regla práctica
   de la comunidad para la generación del sensor; consulta la
   [comprobación de corrosión del CCD](corrosion-ccd.md)).
5. Apaga para salir. No explores otros elementos del menú oculto.

> Advertencia: el menú oculto contiene elementos de calibración de servicio
> como Colour Shading y Black Level, pensados para técnicos de reparación.
> **No los abras ni los cambies**: unos valores equivocados afectan a la
> calidad de imagen y no puedes restaurarlos tú mismo. Lee solo los números
> y luego apaga.

## Discrepancias en la secuencia de botones (dichas claramente)

Las fuentes registran la secuencia con pequeñas diferencias; sábelo antes de
empezar a pulsar al azar:

- La versión de arriba (Derecha ×3) es la más extendida; PetaPixel y
  tutoriales similares también la usan.
- Algunas fuentes dicen Derecha ×1 o Derecha ×2; una fuente temprana da una secuencia
  completamente distinta (Derecha ×4, Izquierda ×3, Derecha ×1, luego INFO,
  sin DELETE).
- Si no se abre a la primera: apaga y repite la versión de arriba, pulsando
  cada paso con firmeza y sin prisa. Solo entonces prueba una variante.
  **No** aporrees combinaciones en los menús normales ni abras elementos del
  menú oculto «a ver qué hacen».

## Qué significa NumExposures y cómo leerlo

- Es el recuento interno de exposiciones del cuerpo: el contador de
  disparos. Las fotos de prueba durante la inspección también cuentan, así
  que es normal que el número suba unas unidades tras la demostración del
  vendedor.
- Frente a la edad del cuerpo solo orienta a grandes rasgos: un cuerpo de
  unos 10 años con 30000 promedia unos 3000 disparos al año, una intensidad
  normal; uno con 3000 o se usó poco o exige revisar estado y papeles. Los
  promedios son solo referencia: el uso profesional y el coleccionismo en
  estantería difieren enormemente.
- No se ha encontrado una vida útil oficial del obturador de la M9 publicada por Leica. Las cifras de
  «aguanta X cientos de miles» en internet son estimaciones; no las tomes
  como línea roja. Un número alto no significa avería inminente y uno bajo
  no significa ausencia de problemas.
- La verdadera señal de alarma es la incoherencia: desgaste cosmético fuerte
  con un contador mínimo, o un relato del vendedor que contradice el número.
  Entonces pide papeles de servicio y revisa sensor y telémetro en vez de
  discutir solo sobre el número.

## Otra vía: el número dentro de los archivos de foto (experiencia de la comunidad)

La comunidad también descubrió que las fotos de la generación M8/M9 llevan un
campo EXIF llamado ImageUniqueID con un número hexadecimal que, convertido a
decimal, coincide con NumExposures (muchas comprobaciones de la comunidad coinciden, pero no es un campo oficial y hay lecturas discrepantes registradas: una diferencia pequeña no prueba fraude). DNG+JPEG cuenta como una exposición. Por ejemplo, el hexadecimal `2710` es
10000 en decimal. También es no oficial; Leica no ha documentado el campo.

Sirve para comprobación a distancia: si el vendedor no puede entrar en el
menú oculto, pide un archivo original recién disparado, lee el EXIF,
convierte y compara con el contador declarado. Debe ser el archivo original:
las apps de mensajería suelen eliminar el EXIF al comprimir/reenviar. Que
falte el campo no prueba fraude; confirma primero que el archivo es original.

## ¿Se puede reiniciar el contador?

- No hay método de reinicio para el usuario ni opción en el menú.
- Una fuente afirma que Leica no reinicia el contador al sustituir el sensor
  (fuente única; trátalo como experiencia de la comunidad).
- Qué ocurre con el contador tras sustituir obturador o placa principal no
  tiene una respuesta publicada y consistente (por verificar). En cuerpos
  con reparaciones mayores el número es solo referencia; mandan los papeles
  de servicio.
- No trates el contador como prueba infalsificable ni te saltes las pruebas
  de corrosión y telémetro porque el número sea bonito. Es un eslabón de la
  inspección, no toda la cadena.

## Notas

- Antes de entrar en el menú oculto, ten claros los dos números que buscas:
  NumExposures y CCD ID. Léelos y apaga; no abras calibraciones por curiosidad.
- En una inspección en persona, hazlo tú o mira cómo lo hace el vendedor, y
  dispara una foto en el momento para vincular el número a ese cuerpo.
- Anota el número con la fecha. Un registro fechado es lo que tendrá valor
  comparativo después, para reventa o reparación.

## Errores comunes

- «El contador debe estar en algún menú»: no en los menús normales de la M9;
  el menú oculto es la única vía no oficial.
- «Contador bajo = sensor sano»: sin relación. Un cuerpo con pocos disparos
  puede estar corroído; la prueba del cielo es obligatoria.
- «No se abre, luego el cuerpo está roto»: suele ser una variante de la
  secuencia o pulsaciones demasiado rápidas. Apaga y reintenta; no aporrees.
- «El menú oculto puede optimizar la imagen»: Colour Shading y Black Level
  son calibraciones de servicio. Sin el equipo y la luz de referencia solo
  empeorarás las cosas, sin vuelta atrás.

## Fuentes

- PetaPixel, guía de contador de disparos (secuencia del menú oculto en la serie M, NumExposures): https://petapixel.com/camera-shutter-count/
- Morten Albek, menú oculto de la M9 y advertencia sobre calibraciones: https://www.mortenalbek.com/leica-m9-and-the-hidden-menu-you-shouldnt-know-about/
- Stefan Groenveld, CCD ID y la afirmación de «no se reinicia al cambiar el sensor» (variante Derecha ×1): https://stefangroenveld.com/2026/an-affordable-yet-high-quality-introduction-to-the-leica-m-world/
- Foro GetDPI, registro comunitario de la conversión hexadecimal del EXIF ImageUniqueID: https://forum.getdpi.com/forum/index.php?threads/frame-count-on-m9.13922/
- La Vida Leica, secuencia del menú oculto (Derecha ×3) y NumExposures en M9/M Monochrom/M-E: https://lavidaleica.com/content/service-mode-m9mmm-e-cameras


## Menú de servicio en detalle

El menú oculto es el menú de servicio para técnicos. Entrada: DELETE, Arriba Arriba Abajo Abajo Abajo Abajo Izquierda Izquierda Izquierda Derecha Derecha Derecha, INFO.

Muestra Body Debug Data (con NumExposures), Hardware IDs (CCD ID, CCD Board ID, Control Brd ID, M16C ID) y calibraciones como Colour Shading y Black Level. Solo leer; no cambiar nada; apagar para salir.
