<p align="center"><a href="../../01-固件/leica-m8-firmware.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/leica-m8-firmware.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m8-firmware [Firmware M8]

> Modelo：M8 ｜ Tipo：Firmware ｜ Etiquetas：comunitario

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En resumen: Hace que la M8 dispare archivos RAW de 14 bits directamente (muchos más pasos tonales registrados), sin modo de servicio ni conversión en el ordenador.**

| Dato | Detalle |
|---|---|
| Autor | @gasdevmco |
| Repositorio original | [gasdevmco/leica-m8-firmware](https://github.com/gasdevmco/leica-m8-firmware) |
| Licencia | MIT |
| Cámara | Leica M8, firmware 2.014 (solo esta versión; el soporte de la M8.2 no se indica en el repositorio original) |

## Introducción en lenguaje sencillo

Primero el contexto: el sensor de la M8 registra en realidad datos de 14 bits (16 384 niveles tonales), pero el DNG original guarda solo 8 bits (256 niveles) y tira detalle de sombras. Los datos completos de 14 bits se esconden en un modo de servicio no documentado: el RAW del modo diagnóstico, es decir, los datos sin procesar que la cámara suelta en su modo de reparación. Usarlos exigía pulsar una secuencia de botones tras cada encendido y luego convertir los archivos a DNG en el ordenador, y el ajuste se perdía al apagar.

Este proyecto parchea el firmware oficial 2.014 para arreglar tres cosas. Primero, «JPG fine+RAW» se convierte en una opción normal del menú que se mantiene entre encendidos. Segundo, la cámara escribe ella misma un DNG de 14 bits (llamado .RAW; Lightroom lo abre tal cual, para otro software renómbralo a .DNG), con el balance de blancos y los datos de disparo de la propia cámara, sin conversión. Tercero, extras opcionales: compensación de exposición e ISO en el dial trasero en vez de en menús, y una pantalla INFO con contador de disparos, batería, temperatura y código del objetivo.

No incluye firmware de Leica: aportas tu propio archivo oficial 2.014 y el script lo verifica antes de parchear. Este proyecto es la base sobre la que se apoyan los demás firmwares de la M8.

Para quién: para quien dispara con la M8, edita sus archivos y quiere todo lo que captó el sensor. Con exposición normal y edición suave, 14 bits y el 8 bits original se parecen mucho; la diferencia aparece al levantar sombras con fuerza o forzar el color. El coste es el tamaño: unos 21 MB, el doble del DNG original, y escritura en tarjeta más lenta.

## Qué hace

- JPG fine+RAW permanente: cada disparo produce un JPG normal y un archivo RAW de 14 bits.
- El archivo RAW lleva exposición, ISO, fecha, el balance de blancos de la cámara (el «Como se disparó» de Lightroom coincide con el JPG) y el MakerNote de Leica (número de serie, código del objetivo, etc.).
- Opcional `--dial-ev`: el dial trasero ajusta la compensación de exposición (±3 EV) y ARRIBA/ABAJO cambia a la página de ISO.
- Opcional `--info` (experimental): INFO muestra contador de disparos, batería, temperatura y código del objetivo; solo en inglés.
- Los demás modos de compresión (JPG fine, DNG, etc.) quedan como los originales; al cambiar a uno, el código nuevo deja de ejecutarse por completo.

Nota: las versiones anteriores tenían un selector para cargar aspectos JPG desde la tarjeta SD; el autor consideró que la implementación aún no era bastante buena, así que la versión actual no lo ofrece mientras se rehace.

## Cómo usarlo y precauciones

Necesitas: una M8 con firmware 2.014, el archivo oficial 2.014 `m8-2_014.upd` (los enlaces de descarga de Leica ya no existen; el repositorio da la suma de verificación y notas sobre dónde conseguirlo, y el script rechaza todo lo que no coincida) y Python 3 en tu ordenador (el que trae macOS sirve; no hay que instalar nada más). Un solo comando genera el archivo de actualización: míralo en el README original y cópialo tal cual.

Riesgo de flasheo y vuelta atrás (importante):

- Parches experimentales, sin afiliación ni respaldo de Leica; flashear es bajo tu propio riesgo. Probado en la M8 del autor, y el escritor DNG también en una segunda M8.
- Antes de flashear, prepara una tarjeta aparte solo con el `m8-2_014.upd` original. Volver atrás es flashear ese archivo: el actualizador acepta la misma versión o una anterior. Vuelve también al original antes de enviar la cámara a Leica a reparar.
- Flashea con la batería llena; la barra de progreso se pausa cerca del 60 %: no toques la batería ni la tarjeta mientras corre.
- Si la cámara se congela o se comporta raro disparando: saca primero la batería (no el interruptor, no la tarjeta), enciende, pon la compresión en JPG fine y vuelve a flashear el original.
- Peor caso: una compilación que no arrancara también bloquearía la recuperación por tarjeta SD y necesitaría el servicio de Leica. Por eso cada versión se prueba en emulador antes de publicarse, pero el riesgo no se puede reducir a cero.

## Proyectos relacionados

- [m8-firmware-refresh, parche combinado](m8-firmware-refresh.md): El parche combinado incluye las funciones de este parche y sigue evolucionando
- [LeicaM8-mod, aspecto de película](leicam8-mod.md): El aspecto de película para la M8, combinable con el DNG de 14 bits

## Apoya al autor

Si te resulta útil, dale una estrella al repositorio original: [gasdevmco/leica-m8-firmware](https://github.com/gasdevmco/leica-m8-firmware)
