<p align="center"><a href="../../02-工具与修复/m8raw2dng2.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/m8raw2dng2.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# m8raw2dng2 [Herramienta M8]

> Modelo：M8 ｜ Tipo：Herramientas y reparación

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En resumen: Convierte en tu ordenador los volcados RAW de 14 bits del modo de servicio de la M8 en archivos DNG que Lightroom puede abrir: todos los datos del sensor sin flashear nada.**

| Dato | Detalle |
|---|---|
| Autor | @botrx555 |
| Repositorio original | [botrx555/m8raw2dng2](https://github.com/botrx555/m8raw2dng2) |
| Licencia | MIT |
| Cámara | Leica M8 (archivos RAW del modo diagnóstico; el soporte de la M8.2 no se indica en el repositorio original) |

## Introducción en lenguaje sencillo

La M8 tiene un modo de servicio oculto que vuelca los datos completos de 14 bits del sensor como archivo .RAW. 14 bits significa muchos más pasos tonales registrados (16 384 niveles, frente a los 256 del DNG original), así que levantar sombras con fuerza produce muchas menos bandas. Pero ese .RAW no es un formato estándar: Lightroom y demás editores RAW habituales lo rechazan, así que primero hay que convertirlo a DNG en el ordenador. Esa conversión es el trabajo de esta herramienta.

Es una reimplementación clean-room: reescrita desde cero sin mirar el código del m8raw2dng original, igualando su salida byte a byte (salvo el valor estimado de apertura), y además es de código abierto y multiplataforma. El original era un programa de Windows más un droplet Mac aparte; esta versión funciona en Windows, macOS y Linux y tiene interfaz gráfica, sin necesidad de línea de comandos.

Para quién: para quien no quiere flashear firmware pero sí quiere los datos de 14 bits, y para quien ya flasheó el firmware de 14 bits pero quiere los extras de esta herramienta, como la corrección de campo oscuro. Si solo disparas el DNG original de 8 bits no la necesitas: ese ya se abre en todas partes; esta herramienta es solo para el .RAW del modo de servicio.

## Qué hace

- Convierte cada pareja .RAW + .JPG correspondiente en un DNG estándar, leyendo exposición, ISO, focal, número de serie y más desde el JPG.
- Corrección de campo oscuro: calibra tu cuerpo una vez con fotogramas oscuros con la tapa puesta y las conversiones corrigen automáticamente el ruido fijo del sensor; las columnas defectuosas (una línea vertical en la imagen) se pueden detectar y reparar.
- Rellena el valor de apertura para objetivos sin codificar, recuperado de los fotómetros de la cámara o exacto tras una calibración única.
- Un fotograma oscuro .BIA de una exposición larga se resta automáticamente cuando está presente.
- Puede incrustar el JPG a resolución completa en el DNG como vista previa.

## Cómo usarlo y precauciones

Primero graba los .RAW en la cámara: encendida, pulsa DERECHA 4 veces, IZQUIERDA 3 veces, DERECHA una vez y luego SET; el menú de compresión gana la opción «JPG fine+RAW»: selecciónala. El ajuste no sobrevive al apagado (el ahorro automático también cuenta), así que desactiva el apagado automático y revísalo tras cada encendido. Cada disparo escribe un .RAW y un .JPG; mantenlos juntos. El modo de servicio no está documentado y se entra bajo tu propio riesgo; deja tranquilos sus elementos de diagnóstico.

En el ordenador hay dos formas de ejecutarlo:

- La fácil: cada versión incluye compilaciones independientes para Mac y Windows que no necesitan Python. No están firmadas: en macOS, clic derecho → Abrir la primera vez; en Windows, elige «Ejecutar de todas formas» en SmartScreen. Una vez cada uno.
- La de script: instala Python 3.8 o posterior más la biblioteca NumPy (la interfaz gráfica también necesita Tk, normalmente incluido con Python).

La conversión crea archivos DNG nuevos en el ordenador y no modifica tus originales, así que probarla es de bajo riesgo: convierte uno o dos fotogramas primero, ábrelos en Lightroom para confirmar y luego procesa el resto en lote.

## Proyectos relacionados

- [m8raw2dng](m8raw2dng.md): La implementación temprana; esta herramienta es la reescritura desde cero

## Apoya al autor

Si te resulta útil, dale una estrella al repositorio original: [botrx555/m8raw2dng2](https://github.com/botrx555/m8raw2dng2)
