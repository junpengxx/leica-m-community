<p align="center"><a href="../../01-固件/leicam8-mod.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/leicam8-mod.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# LeicaM8-mod [Firmware M8]

> Modelo：M8 ｜ Tipo：Firmware ｜ Etiquetas：comunitario

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En resumen: Añade los aspectos de película Kodachrome 64 y Portra 160 a los JPG internos de la Leica M8, para disparar con aire de película sin editar.**

| Dato | Detalle |
|---|---|
| Autor | @lukebaze |
| Repositorio original | [lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod) |
| Licencia | MIT (según la insignia del repositorio original) |
| Cámara | Leica M8, firmware 2.014 (probado por el autor en una M8; el soporte de la M8.2 no se indica en el repositorio original) |

## Introducción en lenguaje sencillo

Los JPG directos de la M8 usan los colores propios de Leica. Este proyecto cambia las tablas de color que la cámara usa para generar los JPG y convierte dos ajustes de espacio de color en aspectos de película: Adobe RGB da Kodachrome 64 (la clásica diapositiva de Kodak, color intenso), ECI RGB da Portra 160 (el negativo de retrato de Kodak, piel suave), sRGB sigue siendo el color original de Leica, y sRGB con saturación baja es blanco y negro. Ambos aspectos están modelados desde las hojas de datos oficiales de Kodak, no son filtros ajustados a ojo.

También se puede combinar con el parche DNG de 14 bits al flashear. Un DNG de 14 bits es un archivo RAW que registra muchos más pasos tonales (16 384 niveles, frente a los 256 del DNG original de la M8), así que levantar sombras y recuperar luces al editar se rompe mucho menos. Combinado, un solo flasheo da los dos aspectos de película, el color original de Leica, el blanco y negro y el archivo RAW de 14 bits.

Para quién: para quien le gusta disparar con la M8 tal cual pero quiere aire de película sin graduar cada foto en Lightroom. No es para quien no quiere saber nada de flashear: es firmware no oficial dentro de tu cámara.

## Qué hace

- Tres aspectos JPG en cámara: Leica original (sRGB), Kodachrome 64 (Adobe RGB), Portra 160 (ECI RGB), más blanco y negro (sRGB + saturación baja).
- Se combina con el parche DNG de 14 bits de gasdevmco: cada disparo produce un JPG y un archivo RAW de 14 bits (.RAW, se abre directamente en Lightroom; para otro software, renómbralo a .DNG).
- Los perfiles de usuario 1–3 pueden guardar cada uno un aspecto y una compensación de exposición para cambiar con una pulsación (el perfil 0 es el de fábrica y no se puede guardar).
- Se pueden cargar más aspectos desde archivos .LUT en la tarjeta SD; duran hasta apagar y no afectan a Kodachrome / Portra / blanco y negro.

Nota: el aspecto de película vive solo en el JPG; el archivo RAW sigue siendo datos en bruto. Los JPG Adobe RGB y ECI RGB necesitan visualización con gestión de color (Lightroom, la app Fotos del sistema y los navegadores sirven); conviértelos a sRGB antes de subirlos a apps que ignoran los perfiles de color, o se verán deslavados.

## Cómo usarlo y precauciones

Necesitas: una M8 con firmware 2.014, el archivo oficial de firmware 2.014 (el repositorio no incluye firmware de Leica: aporta el tuyo) y un ordenador que pueda ejecutar Python 3 (para parchear el archivo oficial y generar la actualización). Los comandos de compilación y los ajustes de perfil recomendados están en el README original; cópialos tal cual, no hace falta programar.

Riesgo de flasheo y vuelta atrás (importante):

- Es firmware experimental; el autor dice claramente que flasheas bajo tu propio riesgo, y hasta ahora se ha probado en una sola M8.
- Antes de flashear, prepara una tarjeta aparte solo con el `m8-2_014.upd` original. Volver a flashear ese archivo es la vuelta atrás.
- Flashea con la batería llena; tarda unos 3 minutos y la barra de progreso se pausa cerca del 60 %: no toques el interruptor, la batería ni la tarjeta mientras tanto.
- El flasheo reinicia todos los ajustes, así que los perfiles de usuario hay que guardarlos de nuevo.
- Si algo sale mal: saca primero la batería (no el interruptor, no la tarjeta), enciende, pon la compresión en JPG fine y flashea el archivo original desde la tarjeta de rescate.

## Proyectos relacionados

- [m8-firmware-refresh, parche combinado](m8-firmware-refresh.md): El parche combinado ya reúne el aspecto de película con otras funciones
- [leica-m8-firmware, parche DNG de 14 bits](leica-m8-firmware.md): El parche DNG de 14 bits, que puede combinarse con el aspecto de película
- [Leica-M-FilmLab, firmware con aspecto de película](Leica-M-FilmLab.md): El firmware con aspecto de película equivalente para la M9

## Apoya al autor

Si te resulta útil, dale una estrella al repositorio original: [lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod)
