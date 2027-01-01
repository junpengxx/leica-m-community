<p align="center"><a href="../全项目索引.md">🇨🇳 中文</a> | <a href="../en/all-projects.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Índice de todos los proyectos

> Modelo：Multimodelo (toda la M digital + otros modelos) ｜ Tipo：Investigación e ingeniería inversa

[Volver al inicio](README.md) | Palabras clave: investigación, ingeniería inversa, estructura del firmware, ciencia del color, LUT, DCP, proyectos de código abierto

Aquí se recoge buena investigación de la comunidad sobre la M9: ingeniería
inversa del firmware, recreación del color, LUT de estilo. Todo enlaza al
proyecto original del autor: ve allí y dale una estrella para apoyar al
autor.

## Investigación del firmware y del interior de la cámara

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="leica-m9-firmware"></a>[leica-m9-firmware](04-investigacion/leica-m9-firmware.md) | @jacobjuul | Despiece de firmware | ⭐ El despiece más completo del firmware de la M9 hasta ahora: contenedor PWAD, tabla XOR de 1021 bytes, CRC-32, 20 matrices de color y curvas tonales, tabla de detección de 58 objetivos, consola de servicio de doble procesador; incluye herramientas de desempaquetado/verificación/sustitución y una implementación de revelado de referencia (MIT) |
| <a id="leica-bedrock"></a>[leica-bedrock](04-investigacion/leica-bedrock.md) | @DujDDx | Simulador M9 | ⭐ Emulador de la M9: ejecuta el firmware original 1.216 del procesador principal (BF547) en un ordenador, con pantalla/botones/tarjeta SD virtual/USB, para investigación de reparación y conservación — busca reconstruir conocimientos de servicio como el remapeo de píxeles defectuosos del CCD; no contiene firmware de Leica, aporta tu propio archivo 1.216 (SHA-256 coincide con este archivo); licencia PolyForm Noncommercial 1.0.0 (parches GPL-3.0+); creado el 2026-12-10, README bilingüe. ⚠️ Aviso: nunca metas el `M9DbgCmd.ini` experimental en una cámara real |
| <a id="leicahacks"></a>[LeicaHacks](04-investigacion/leicahacks.md) | @alexhude | Desempaquetador de firmware | Kit temprano de ingeniería inversa de firmware M: `pwadsplit` desempaqueta los paquetes de firmware de M8/M9, `xortool` trata el cifrado XOR del firmware de la M9 |
| <a id="leica-m9-research-public"></a>[leica-m9-research-public](04-investigacion/leica-m9-research-public.md) | @saramhs5-art | Investigación del interior | Notas de investigación del interior de la M9/M9-P 1.216: USB/PTP, inicialización de servicio, almacenamiento y FIS/NOR, interfaces residentes; publica solo resultados de investigación y herramientas sin conexión, sin firmware ni desensamblado |

## Investigación y recreación del color

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="offline-m9"></a>[OffLineM9](04-investigacion/anycam-offlinem9.md) | @benbaobaoshigemi | Réplica de revelado RAW | Recreación de revelado RAW sin conexión mediante ingeniería inversa del «Leica Moment · M9» del Xiaomi 17 Ultra, con análisis del estilo M9 y listas de comprobación de nodos |
| <a id="anycam"></a>[AnyCam](04-investigacion/anycam-offlinem9.md) | @benbaobaoshigemi | Traslado de color | Traslado de color con sensor virtual: trasplanta el color CCD y el B/N de la M9, las simulaciones de película de Fujifilm y otros procesos a cualquier archivo RAW (GPL-3.0-or-later) |
| <a id="leica-m9-style-lut"></a>[leica-m9-style-lut](04-investigacion/leica-m9-style-lut.md) | @LaowuENT | LUT de color | LUT de estilo extraídos del firmware de la M9 (1.210/1.216): ICC de Capture One, .cube genéricos, XMP de Lightroom; B/N / vintage / color |
| <a id="leica-m-darkroom"></a>[leica-m-darkroom](02-herramientas-reparacion/leica-m-darkroom.md) | @marvinsir | App de cuarto oscuro | App de cuarto oscuro sin conexión para Android: modelo de color CCD de la M9 que revela RAW localmente en el móvil, con revelado de negativos de película y LUT |
| <a id="m9-simulation"></a>[m9-simulation](04-investigacion/m9-simulation.md) | @Starship111-dyx | LUT de simulación de color | Simulación de la ciencia del color de la M9: LUT .cube STD de 33 puntos (Rec.709) y una demo web |

## Investigación M10

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="leica-m10-toolkit"></a>[leica-m10-toolkit](04-investigacion/leica-m10-toolkit.md) | @Issue421 | Kit de análisis de firmware M10 | Análisis de solo lectura: códec de paquetes e inspección offline, formato XPan, filtros ASC/de película, investigación táctil; sin escritor de firmware ni flasheo (MIT) |
| <a id="leica-m10-shutter-counter"></a>[leica-m10-shutter-counter](02-herramientas-reparacion/leica-m10-shutter-counter.md) | @diogodh | Contador de disparos M10 | Por Wi-Fi, solo lectura: disparos/serie/firmware/batería; excluye acciones en Live View (MIT) |

## Proyectos M240

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="leica-m240-shutter-counter"></a>[leica-m240-shutter-counter](02-herramientas-reparacion/leica-m240-shutter-counter.md) | @diogodh | Contador de disparos M240 | USB de solo lectura; el autor indica sin prueba en hardware (MIT) |

## Investigación M11

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="m11-firmware-notes"></a>[m11-firmware-notes](04-investigacion/m11-firmware-notes.md) | @matnetik | Ingeniería inversa de firmware M11 | Contenedor .FW, integridad, tablas de color JPEG y reconstrucción; sin binarios, flashear modificado arriesga cámara y garantía (MIT) |
| <a id="m11-emulator"></a>[m11-emulator](04-investigacion/m11-emulator.md) | @YutingXu | Emulador M11 | Arranca el firmware oficial M11 2.6.4 en un ordenador o juega con una M11 simulada; sin firmware incluido, nunca se conecta a una cámara (GPL-2.0) |
| <a id="leica-m240-shutter-count-investigation"></a>[Investigación del contador M240](04-investigacion/leica-m240-shutter-count-investigation.md) | @sawysockii | Investigación del contador M240 | Prueba práctica de que la M240 no tiene contador de por vida legible, con combinaciones de depuración M240/M10/M11 (sin licencia indicada) |
| <a id="msetter"></a>[msetter](02-herramientas-reparacion/msetter.md) | @timoarnall | Herramienta de perfiles M11 | Perfiles en pantalla grande exportados como settings.lcse; copia de seguridad antes de importar (MIT) |
| <a id="m11-shutter-count"></a>[M11ShutterCount](02-herramientas-reparacion/m11-shutter-count.md) | @halftruths | Contador de disparos M11 | USB-C de solo lectura, disparos y uso; alcance probado limitado (MIT) |
| <a id="leica-m11-ev-lock"></a>[leica-m11-ev-lock](04-investigacion/leica-m11-ev-lock.md) | @diversario | Investigación parche bloqueo AE M11 | Análisis de temporización del bloqueo de exposición M11-D y registro del parche; 🔴 riesgo alto, no recomendado a usuarios normales (MIT) |

## Modelo hermano M8 (métodos que vale la pena tomar prestados)

| Proyecto | Autor | Qué es | Qué hace |
| --- | --- | --- | --- |
| <a id="leica-m8-atelier"></a>[leica-m8-atelier](01-firmware/leica-m8-atelier.md) | @Metalheadache | Integración de firmware M8 | Preajustes INFO, tres modos de WB automático, estadísticas, Quick RAW, EV/ISO en dial; solo enlace, UPD completo no espejado (MIT) |
| <a id="leicam8-mod"></a>[LeicaM8-mod](01-firmware/leicam8-mod.md) | @lukebaze | Firmware película M8 | Aspectos de película Kodachrome 64 / Portra 160 para el proceso JPG de la M8 (modelados desde hojas de datos de Kodak), combinables con el parche DNG de 14 bits al flashear |
| <a id="leica-m8-firmware"></a>[leica-m8-firmware](01-firmware/leica-m8-firmware.md) | @gasdevmco | Parche de firmware M8 | Parches comunitarios de firmware para la M8: DNG de 14 bits, estadísticas INFO, EV/ISO con el dial, etc.; su modelo de no incluir el firmware de Leica y hacer que los usuarios parcheen su propio archivo de fábrica vale la pena tomarlo prestado para la M9 |
| <a id="m8-firmware-refresh"></a>[m8-firmware-refresh](01-firmware/m8-firmware-refresh.md) | @WarsawYing | Parche combinado M8 | Parches integrados para M8 2.014: ISO con flechas / desplazamiento de balance de blancos, cambio de looks JPG A/B, DNG de 14 bits, combinando el trabajo de gasdevmco y lukebaze (docs bilingües) |
| <a id="m8raw2dng2"></a>[m8raw2dng2](02-herramientas-reparacion/m8raw2dng2.md) | @botrx555 | Conversor RAW a DNG | Conversor Python clean-room de volcados RAW del modo diagnóstico de la M8 a DNG |
| <a id="m8raw2dng"></a>[m8raw2dng](02-herramientas-reparacion/m8raw2dng.md) | @BlackCursive | Conversor RAW a DNG | Conversor RAW a DNG para Leica M8 (implementación anterior) |
| <a id="rangefinder"></a>[rangefinder](04-investigacion/rangefinder.md) | @yaakovgamliel | Fuentes de investigación | Colección de investigación sobre la M8 y otras M de película (sin actualizar desde 2020) |

## Otros modelos (M de película / SL / Q)

| Proyecto | Autor | Modelo | Qué hace |
| --- | --- | --- | --- |
| <a id="godox-m6-ttl"></a>[godox-m6-ttl](02-herramientas-reparacion/godox-m6-ttl.md) | @sconner1337 | M de película | Firmware del flash Godox iT30Pro L: medición TTL de flash de película verdadera en la M6 TTL (y Minolta CLE), verificada por el autor fotografiando película (PolyForm Noncommercial) |
| <a id="leica-sl-shutter-counter"></a>[leica-sl-shutter-counter](02-herramientas-reparacion/leica-sl-shutter-counter.md) | @ClickCalickClick | SL | Contador de disparos desde etiquetas MakerNote no documentadas en RAW de la SL3; SL2 / SL2-S / CL sin contador, solo otra información (MIT) |
| <a id="q3looks"></a>[Q3Looks](02-herramientas-reparacion/q3looks.md) | @1VeniVediVeci1 | Q | Herramienta Windows: gestión de Looks de la Q3 43 + copia de originales JPG / DNG (licencia no indicada, solo presentación y enlace) |
| <a id="q3remote"></a>[Q3Remote](02-herramientas-reparacion/q3remote.md) | @JWdB9 | Q | Control remoto Android por USB de la Q3: vista en vivo, disparo, exposición; el APK se compila uno mismo (sin licencia, solo presentación y enlace) |
| <a id="leica-q3-profile-editor"></a>[leica-q3-profile-editor](02-herramientas-reparacion/leica-q3-profile-editor.md) | @Giobatta22 | Q | Edita perfiles settings.lcs de la Q3 en local en el navegador; importar archivos editados no está probado en cámara real (GPL-3.0) |

## Relacionado pero no es M9 (evitando confusiones)

- <a id="open-camera-firmware"></a>[open-camera-firmware](https://github.com/iampaulc/open-camera-firmware)
  (@iampaulc): su soporte de Leica es para cámaras de clase D-Lux / V-Lux / C-Lux
  con motor Venus y la Q (.quf), y no tiene nada que ver con la M9.
- libgphoto2: la M9 está en su lista de soporte de control USB/PTP
  (transferencia de archivos / control remoto, no flasheo).

## Criterios de inclusión

Directamente relacionado con las propias cámaras Leica —centrado en la M digital (M8 / familia M9 / M240 / M10 / M11), con la M de película, SL, Q y otros modelos reunidos en «Otros modelos»—, con resultados públicos (código,
documentos o datos) y un autor al que se pueda dar crédito. Para recomendar
un proyecto: abre un issue con el enlace y una razón en una línea; consulta
[Contribuir](CONTRIBUTING.md).


## Todos los proyectos por tipo

### Firmware

- [Firmware con aspecto de película Leica-M-FilmLab [firmware M9/MM]](01-firmware/Leica-M-FilmLab.md) · Multimodelo (M9/MM)
- [Firmware mejorado Leica M9 Pro Max](01-firmware/Leica-M9-Pro-Max.md) · M9
- [Descargas de firmware](01-firmware/firmware-oficial.md) · Multimodelo (M8/M9/MM)
- [leica-m8-atelier firmware M8](01-firmware/leica-m8-atelier.md) · M8
- [leica-m8-firmware Firmware M8](01-firmware/leica-m8-firmware.md) · M8
- [leica-m9-film, firmware con filtros de película firmware M9](01-firmware/leica-m9-film.md) · M9
- [Darkroom 9, firmware de simulación de película firmware M9](01-firmware/darkroom-9.md) · M9
- [Flying German, cargador de aplicaciones firmware M9](01-firmware/flying-german.md) · M9
- [LeicaM8-mod Firmware M8](01-firmware/leicam8-mod.md) · M8
- [m8-firmware-refresh Firmware M8](01-firmware/m8-firmware-refresh.md) · M8
- [(Nombre del firmware)](01-firmware/plantilla-firmware-comunitario.md) · Multimodelo (plantilla)

### Herramientas y reparación

- [⭐ Método en placa: herramienta de reparación de píxeles calientes, negros, puntos de color y líneas M9](02-herramientas-reparacion/M9-herramienta-reparacion.md) · M9
- [Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](02-herramientas-reparacion/M9-reparacion-pixeles.md) · M9
- [CornerFix, corrección de color en gran angular herramienta M8/M9](02-herramientas-reparacion/cornerfix.md) · Multimodelo (M8/M9)
- [FixBadPixels, reparación en posproducción herramienta M9](02-herramientas-reparacion/fixbadpixels.md) · M9
- [leica-m-darkroom Herramienta de color M9](02-herramientas-reparacion/leica-m-darkroom.md) · M9
- [leica-m10-shutter-counter herramienta M10](02-herramientas-reparacion/leica-m10-shutter-counter.md) · M10
- [leica-m240-shutter-counter herramienta M240](02-herramientas-reparacion/leica-m240-shutter-counter.md) · M240
- [libgphoto2, biblioteca de conexión herramienta M9](02-herramientas-reparacion/libgphoto2.md) · M9
- [M11ShutterCount herramienta M11](02-herramientas-reparacion/m11-shutter-count.md) · M11
- [m8raw2dng Herramienta M8](02-herramientas-reparacion/m8raw2dng.md) · M8
- [m8raw2dng2 Herramienta M8](02-herramientas-reparacion/m8raw2dng2.md) · M8
- [M9 USB-Tethertool, herramienta de conexión herramienta M9](02-herramientas-reparacion/m9-usb-tethertool.md) · M9
- [msetter herramienta M11](02-herramientas-reparacion/msetter.md) · M11
- [(Nombre de la herramienta)](02-herramientas-reparacion/plantilla-herramienta.md) · Multimodelo (plantilla)
- [Reparación de defectos en cámara M9: dos métodos](02-herramientas-reparacion/reparacion-defectos-en-camara.md) · Multimodelo (M9)
- [Tabla de defectos en la tarjeta M9 + firmware mejorado (método 2)](02-herramientas-reparacion/tabla-defectos-tarjeta-firmware-mejorado.md) · Multimodelo (M9)
- [uncoded, corrección de metadatos de objetivo herramienta M9](02-herramientas-reparacion/uncoded.md) · M9
- [godox-m6-ttl herramienta M de película](02-herramientas-reparacion/godox-m6-ttl.md) · M de película
- [leica-sl-shutter-counter herramienta SL](02-herramientas-reparacion/leica-sl-shutter-counter.md) · SL
- [Q3Looks herramienta Q](02-herramientas-reparacion/q3looks.md) · Q
- [Q3Remote herramienta Q](02-herramientas-reparacion/q3remote.md) · Q
- [leica-q3-profile-editor herramienta Q](02-herramientas-reparacion/leica-q3-profile-editor.md) · Q

### Guías y diagnóstico

- [Pasos para actualizar el firmware de la M9 / M Monochrom](03-guias-diagnostico/actualizar-firmware.md) · Multimodelo (M9 / M Monochrom)
- [Adaptadores y objetivos de terceros](03-guias-diagnostico/adaptadores-objetivos-terceros.md) · Multimodelo (montura M, ejemplos con la M9)
- [Familia M9: almacenamiento prolongado y humedad](03-guias-diagnostico/almacenamiento-humedad.md) · Multimodelo (familia M9)
- [M9: banda magenta en la foto, ¿qué hacer?](03-guias-diagnostico/banda-magenta.md) · Multimodelo (M9)
- [Familia M9: batería y cargador](03-guias-diagnostico/bateria-cargador.md) · Multimodelo (familia M9)
- [M9 / M9-P / M-E: borde rojo y dominante en gran angular](03-guias-diagnostico/borde-rojo.md) · Multimodelo (M9/M9-P/M-E)
- [Comparativa de los cinco modelos CCD: M9 / M9-P / M-E / M Monochrom / M8](03-guias-diagnostico/comparativa-cinco-modelos-ccd.md) · Multimodelo (M8/M9/M9-P/M-E/MM)
- [Familia M9: lista de comprobación de segunda mano](03-guias-diagnostico/comprar-de-segunda-mano.md) · Multimodelo (familia M9)
- [Familia M9: comprobación de enfoque del telémetro (parche)](03-guias-diagnostico/comprobar-telemetro.md) · Multimodelo (familia M9)
- [Cómo consultar el contador de disparos de la familia M9](03-guias-diagnostico/contador-disparos.md) · Multimodelo (familia M9)
- [Familia M9: comprobación de corrosión del CCD](03-guias-diagnostico/corrosion-ccd.md) · Multimodelo (familia M9)
- [Familia M9: detección de objetivo y codificación 6-bit](03-guias-diagnostico/deteccion-objetivo-6bit.md) · Multimodelo (familia M9)
- [Familia M9: errores comunes, primeras comprobaciones](03-guias-diagnostico/errores-comunes.md) · Multimodelo (familia M9)
- [Exposición y medición en la M9](03-guias-diagnostico/exposicion-medicion.md) · M9
- [M Monochrom (CCD original): qué la hace distinta](03-guias-diagnostico/guia-m-monochrom.md) · M9
- [M9: ruido a ISO alto y rango utilizable (fusionada en Exposición y medición)](03-guias-diagnostico/iso-alto-ruido.md) · Multimodelo (M9)
- [Familia M9: limpieza del sensor](03-guias-diagnostico/limpieza-sensor.md) · Multimodelo (familia M9)
- [M8 o M9: cuál elegir](03-guias-diagnostico/m8-o-m9.md) · Multimodelo (M8/M9)
- [M9 / M9-P / M-E: cuál elegir](03-guias-diagnostico/m9-m9p-me.md) · M9
- [Menú de servicio (M240 / M10 / M11): mirar, no tocar guía común](03-guias-diagnostico/menu-servicio.md) · Multimodelo (M240/M10/M11)
- [Consulta de número de serie (cuerpo y objetivo)](03-guias-diagnostico/numero-de-serie.md) · Multimodelo (cuerpos y objetivos Leica)
- [Preguntas frecuentes de la M9](03-guias-diagnostico/preguntas-frecuentes.md) · Multimodelo (familia M9)
- [Familia M9: canales de reparación y cómo enviar la cámara](03-guias-diagnostico/reparacion-servicio.md) · Multimodelo (familia M9)
- [Revelado DNG de la M9 para principiantes (fusionada en Exposición y medición)](03-guias-diagnostico/revelado-dng.md) · Multimodelo (M9)
- [Tabla completa de códigos 6-bit](03-guias-diagnostico/tabla-completa-codigos-6bit.md) · Multimodelo (M digital)
- [Elegir una tarjeta SD para la familia M9](03-guias-diagnostico/tarjetas-sd.md) · Multimodelo (familia M9)

### Investigación e ingeniería inversa

- [AnyCam + OffLineM9 Color M9](04-investigacion/anycam-offlinem9.md) · M9
- [leica-bedrock Investigación M9 ⭐](04-investigacion/leica-bedrock.md) · M9
- [leica-m10-toolkit investigación M10](04-investigacion/leica-m10-toolkit.md) · M10
- [leica-m11-ev-lock investigación M11](04-investigacion/leica-m11-ev-lock.md) · M11
- [leica-m9-firmware Investigación M9 ⭐](04-investigacion/leica-m9-firmware.md) · M9
- [leica-m9-research-public Investigación M9](04-investigacion/leica-m9-research-public.md) · M9
- [leica-m9-style-lut Color M9](04-investigacion/leica-m9-style-lut.md) · M9
- [LeicaHacks Herramientas M8/M9](04-investigacion/leicahacks.md) · Multimodelo (M8/M9)
- [m11-firmware-notes investigación M11](04-investigacion/m11-firmware-notes.md) · M11
- [m11-emulator investigación M11](04-investigacion/m11-emulator.md) · M11
- [Investigación del contador M240 investigación M240](04-investigacion/leica-m240-shutter-count-investigation.md) · M240
- [m9-simulation Color M9](04-investigacion/m9-simulation.md) · M9
- [rangefinder fuentes M8](04-investigacion/rangefinder.md) · M8
- [Proyectos de investigación](todos-los-proyectos.md) · Multimodelo (toda la M digital)

### Recursos y enlaces

- [Recursos y enlaces](05-enlaces/README.md): descargas oficiales, manuales, foros y recursos de reparación

### Plantillas (no son proyectos incluidos)

- [Plantilla de página de firmware comunitario](01-firmware/plantilla-firmware-comunitario.md)
- [Plantilla de página de herramienta de reparación](02-herramientas-reparacion/plantilla-herramienta.md)

