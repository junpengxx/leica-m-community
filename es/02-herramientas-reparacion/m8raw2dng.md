<p align="center"><a href="../../02-工具与修复/m8raw2dng.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/m8raw2dng.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# m8raw2dng [Herramienta M8]

> Modelo：M8 ｜ Tipo：Herramientas y reparación

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En resumen: El conversor original de RAW a DNG para la M8 (versión Mac de arrastrar y soltar), que convierte los datos de 14 bits del modo de servicio en archivos DNG editables.**

| Dato | Detalle |
|---|---|
| Autor | @BlackCursive (mantenedor del repositorio; el programa original es de Arvid Kuehl, ver abajo) |
| Repositorio original | [BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng) |
| Licencia | No se indica en el repositorio original |
| Cámara | Leica M8 (archivos RAW del modo diagnóstico; el soporte de la M8.2 no se indica en el repositorio original) |

## Introducción en lenguaje sencillo

El contexto es el mismo que en m8raw2dng2: el modo de servicio oculto de la M8 vuelca los datos completos de 14 bits del sensor (muchos más pasos tonales registrados: 16 384 niveles, frente a los 256 del DNG original), pero los editores habituales no pueden abrir el archivo .RAW, así que primero hay que convertirlo a DNG.

Esta herramienta inauguró ese camino: Arvid Kuehl escribió el conversor m8raw2dng original, la comunidad lo usó durante años y solo después llegó el m8raw2dng2 clean-room (reimplementado sin mirar el código original). Este repositorio es la versión Mac que mantiene @BlackCursive: un droplet de AppleScript sobre el que sueltas los archivos. Editó el script para que convierta en la carpeta actual, haciendo portable toda la carpeta en vez de obligarte a editar el script para apuntar a una ubicación fija. Incluye un archivo RAW de ejemplo para probar.

El repositorio señala que la conversión ayuda especialmente con poca luz: normalmente no se dispararía la M8 por encima de ISO 640, pero los archivos convertidos a ISO 2500 son muy utilizables (afirmación del autor; los resultados varían).

Para quién: para usuarios de Mac que quieren la operación más simple de arrastrar y soltar, o para quien le interese la historia de la herramienta. A los nuevos les sirve mejor m8raw2dng2: código abierto, multiplataforma, con interfaz gráfica y más funciones, con salida idéntica.

## Qué hace

- Convierte el .RAW del modo de servicio de la M8 (datos de 14 bits en un contenedor de 16 bits) a DNG.
- Arrastrar y soltar en macOS, convirtiendo en la carpeta actual para poder mover la carpeta entera.

Más detalles de funciones (opciones, correcciones) no se indican en el repositorio original, que contiene solo un README y el zip de Mac.

## Cómo usarlo y precauciones

Primero graba los .RAW en la cámara (la secuencia de botones del modo de servicio): DERECHA 4 veces, IZQUIERDA 3 veces, DERECHA una vez, SET, y luego elige «JPG fine+RAW» en el menú de compresión. Cada vez que la cámara se apaga o hiberna, el ajuste vuelve a JPG fine y hay que repetir la secuencia.

En el ordenador es un droplet de Mac; no necesita Python. Si macOS dice que no se puede abrir porque no se puede verificar el desarrollador, mantén pulsada Opción, haz clic en el archivo, elige Abrir y luego Abrir otra vez. Las versiones de macOS compatibles no se indican en el repositorio original, así que prueba primero con el archivo de ejemplo incluido, en sistemas viejos y nuevos por igual, antes de procesar tus fotos.

La conversión crea archivos nuevos en el ordenador; no se flashea nada y la cámara no se toca. El riesgo principal es el propio modo de servicio: no documentado, se entra bajo tu propio riesgo y sus elementos de diagnóstico deben dejarse tranquilos.

## Proyectos relacionados

- [m8raw2dng2](m8raw2dng2.md): La reescritura desde cero: prefiere esta

## Apoya al autor

Si te resulta útil, dale una estrella al repositorio original: [BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng)
