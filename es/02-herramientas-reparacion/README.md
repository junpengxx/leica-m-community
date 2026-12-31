<p align="center"><a href="../../02-工具与修复/README.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/README.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Herramientas y reparación

[Inicio](../README.md) ｜ [Todos los proyectos](../todos-los-proyectos.md) ｜ Taxonomía de dos ejes: modelo (M8/familia M9/M240/M10/M11/multimodelo/otros modelos [M de película/SL/Q]) × tipo (firmware/herramientas/guías/investigación/recursos)

| Nombre | Modelo | Tipo |
|---|---|---|
| [⭐ Método en placa: herramienta de reparación de píxeles calientes, negros, puntos de color y líneas M9](M9-herramienta-reparacion.md) | M9 | Herramientas y reparación |
| [Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md) | M9 | Herramientas y reparación |
| [CornerFix, corrección de color en gran angular herramienta M8/M9](cornerfix.md) | Multimodelo (M8/M9) | Herramientas y reparación |
| [FixBadPixels, reparación en posproducción herramienta M9](fixbadpixels.md) | M9 | Herramientas y reparación |
| [leica-m-darkroom Herramienta de color M9](leica-m-darkroom.md) | M9 | Herramientas y reparación |
| [leica-m10-shutter-counter herramienta M10](leica-m10-shutter-counter.md) | M10 | Herramientas y reparación |
| [leica-m240-shutter-counter herramienta M240](leica-m240-shutter-counter.md) | M240 | Herramientas y reparación |
| [libgphoto2, biblioteca de conexión herramienta M9](libgphoto2.md) | M9 | Herramientas y reparación |
| [M11ShutterCount herramienta M11](m11-shutter-count.md) | M11 | Herramientas y reparación |
| [m8raw2dng Herramienta M8](m8raw2dng.md) | M8 | Herramientas y reparación |
| [m8raw2dng2 Herramienta M8](m8raw2dng2.md) | M8 | Herramientas y reparación |
| [M9 USB-Tethertool, herramienta de conexión herramienta M9](m9-usb-tethertool.md) | M9 | Herramientas y reparación |
| [msetter herramienta M11](msetter.md) | M11 | Herramientas y reparación |
| [(Nombre de la herramienta)](plantilla-herramienta.md) | Multimodelo (plantilla) | Herramientas y reparación |
| [Reparación de defectos en cámara M9: dos métodos](reparacion-defectos-en-camara.md) | Multimodelo (M9) | Herramientas y reparación |
| [Tabla de defectos en la tarjeta M9 + firmware mejorado (método 2)](tabla-defectos-tarjeta-firmware-mejorado.md) | Multimodelo (M9) | Herramientas y reparación |
| [uncoded, corrección de metadatos de objetivo herramienta M9](uncoded.md) | M9 | Herramientas y reparación |
| [godox-m6-ttl herramienta M de película](godox-m6-ttl.md) | M de película | Herramientas y reparación |
| [leica-sl-shutter-counter herramienta SL](leica-sl-shutter-counter.md) | SL | Herramientas y reparación |
| [Q3Looks herramienta Q](q3looks.md) | Q | Herramientas y reparación |
| [Q3Remote herramienta Q](q3remote.md) | Q | Herramientas y reparación |
| [leica-q3-profile-editor herramienta Q](leica-q3-profile-editor.md) | Q | Herramientas y reparación |

---


[Volver al inicio](../README.md) | Palabras clave: reparación de píxeles calientes, píxel muerto, línea defectuosa, punto rojo, línea vertical, enmascarado

Los puntos brillantes, puntos rojos o líneas verticales en posiciones fijas
de tus fotos suelen ser píxeles muertos / líneas defectuosas del CCD. Esta
sección recoge pequeñas herramientas de autores de la comunidad que ayudan
con estos problemas.

## Primero, distingue los dos tipos de herramienta

| Tipo | Qué hace | Riesgo |
|---|---|---|
| Herramientas de reparación en posproducción | Corrigen píxeles muertos / líneas defectuosas en archivos DNG/JPEG ya fotografiados, en un ordenador | Bajo: no toca la cámara; haz copia de seguridad de los originales primero |
| Herramientas de enmascarado en cámara | Escriben las coordenadas de los píxeles muertos en la cámara/firmware para que las fotos futuras los eviten automáticamente | Alto: modifica datos internos de la cámara; lee antes con atención las instrucciones y el método de vuelta atrás |

¿No sabes qué problema tienes? Consulta primero la
[Familia M9: comprobación de corrosión del CCD](../03-guias-diagnostico/corrosion-ccd.md)
para distinguir las manchas de corrosión de los píxeles muertos; los puntos
rojos/blancos brillantes en posiciones fijas, más evidentes con ISO alto y
a veces alargados en una línea vertical, se parecen más a píxeles muertos /
líneas defectuosas.

## Destacadas

Solo destacadas: la lista completa de herramientas es la tabla al principio de esta página.

| Herramienta | Autor | Tipo | Sistemas | Descarga | Estado |
|---|---|---|---|---|---|
| [Reparación de defectos en cámara: dos métodos (general)](reparacion-defectos-en-camara.md) | Recopilación comunitaria | Dos rutas de enmascarado en cámara comparadas: tabla fija escrita frente a tabla en tarjeta + firmware mejorado | — | Ver las dos páginas de método | Incluida |
| ⭐ [Método en placa: herramienta de reparación de píxeles calientes, negros, puntos de color y líneas M9](M9-herramienta-reparacion.md) | @junpengxx | Enmascarado en cámara (método en placa) | — | Retirada, ver página de detalle | Retirada (taken down) |
| [Método 1: herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md) | @达不溜先森（小红书） | Enmascarado en cámara (escribe la tabla de defectos, riesgo alto) | Se ejecuta localmente en un navegador en Win/macOS/Linux | 🔴 **链接暂停（作者维护中）** · 🔴 **下载暂停（作者维护中）** | Pausado (enlaces/descarga en pausa, mantenimiento del autor) |
| [Método 2: tabla de defectos en la tarjeta + firmware mejorado](tabla-defectos-tarjeta-firmware-mejorado.md) | Recopilación comunitaria | Enmascarado en cámara (tabla en tarjeta, calibración intacta) | Menú del firmware mejorado | Ver página de detalle | Incluida |
| [FixBadPixels, reparación en posproducción](fixbadpixels.md) | Eric Chan | Reparación en posproducción (corrige DNG ya fotografiados, riesgo bajo) | Solo Mac (Intel de 64 bits, probado en la época de sistemas antiguos; macOS moderno por verificar) | Enlaces originales del autor: [PDF](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.pdf) · [Descargar ZIP](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.zip) | Incluida |
| [libgphoto2, biblioteca de conexión](libgphoto2.md) | Proyecto gphoto | Biblioteca de conexión (transferencia y disparo remoto USB/PTP, M9 compatible) | Sistemas tipo Unix (sobre todo Linux) | [Repositorio en GitHub](https://github.com/gphoto/libgphoto2/) | Incluida |
| [M9 USB-Tethertool, herramienta de conexión](m9-usb-tethertool.md) | Tobias Spranger | Disparo conectado (Windows + componente Lightroom) | Windows 11 | [Página del autor](https://tobiasspranger.substack.com/p/56-leica-m9-tethering-how-to-tether) | Incluida |
| [CornerFix, corrección de color en gran angular](cornerfix.md) | Sandy McGuffog | Corrección en posproducción (desplazamiento rojo/cian en bordes, campo plano) | Windows / Mac (Intel) | [Página del autor](https://sites.google.com/site/cornerfix/) | Incluida |
| [uncoded, corrección de metadatos de objetivo](uncoded.md) | @arthursoares | Corrección en posproducción (reescribe el nombre de objetivo prestado en los DNG) | macOS 14+ (pruebas en M8/M9 no indicadas) | [Repositorio en GitHub](https://github.com/arthursoares/uncoded) | Incluida |

## Principios de inclusión (copyright)

- Una página por herramienta: autor, enlace a la publicación original,
  declaración de copyright, versión, tamaño de archivo, suma de
  comprobación, pasos de uso (con imágenes), comparativa antes/después,
  problemas conocidos.
- **Declarar el copyright no es lo mismo que conceder derechos de
  redistribución.** Antes de realojar un archivo en este repositorio, hay
  que obtener el acuerdo explícito del autor; si no se puede contactar con
  el autor o no ha dado su acuerdo, solo se ofrece una presentación y los
  enlaces originales del autor (incluido el enlace original de Baidu
  Netdisk), y no se copia ningún archivo.
- Autores que quieran reclamar, actualizar o retirar su propia herramienta:
  abrid un issue para contactar con el mantenedor; se atienden primero.

## ¿Quieres aportar tu herramienta?

Consulta [Contribuir](../CONTRIBUTING.md), o envía tus datos al mantenedor
siguiendo la [plantilla de página de herramienta de reparación](plantilla-herramienta.md).
