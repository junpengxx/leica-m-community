<p align="center"><a href="../../02-工具与修复/leica-m-darkroom.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/leica-m-darkroom.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m-darkroom [Herramienta de color M9]

> Modelo：M9 ｜ Tipo：Herramientas y reparación ｜ Etiquetas：color

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)


> Revelado, LUT, ajustes tonales e inversión de negativos en una app, con comparación manteniendo pulsado y deshacer/rehacer paso a paso; gratis, sin anuncios, todo en el teléfono (Android 10+, ARM64). Descargas en Releases del repo original.
**En una línea:** Una app de cuarto oscuro sin conexión para móviles Android: pone un modelo de color del CCD de la M9 en tu móvil para revelar fotos RAW localmente, y también revela negativos de película y aplica LUT, todo sin internet y sin subir tus fotos.

| Dato | Detalle |
|---|---|
| Autor | @marvinsir (Marvin) |
| Repositorio original | [marvinsir/leica-m-darkroom](https://github.com/marvinsir/leica-m-darkroom) |
| Licencia | No indicada en el repositorio original |
| Cámaras / plataforma | Android 10 o posterior, móvil ARM64; instala el APK desde las Releases del repositorio original; interfaz en chino simplificado, chino tradicional, inglés y japonés |

## Introducción sencilla

Es una app de edición fotográfica para móviles Android, pensada como un cuarto oscuro de bolsillo: todo, del revelado a la exportación, ocurre localmente en el móvil, sin internet y sin subir las fotos a ningún servidor. Su punto de partida de color es el CCD de la M9: al autor le gusta ese color M9 luminoso pero medido (letreros pintados, tonos de piel junto a una ventana, sombras con capas en una calle estrecha) y lo convirtió en modos de revelado que puedes usar directamente en el móvil.

Los términos en palabras simples: **RAW/DNG** es el archivo original de la cámara, el que guarda más información, y necesita «revelarse» para convertirse en una foto normal; esta app hace ese revelado en el móvil. Un **LUT** es una «tabla de consulta de filtro de color»: lo aplicas y la foto toma un tono de película; la app trae LUT incorporados y también puede cargar tus propios archivos `.cube`. El **revelado de negativos de película** convierte un negativo fotografiado (colores invertidos) de nuevo en una foto normal.

Para quién: para quien dispara en RAW con una M9 (u otra cámara) y quiere revelar con el sabor de la M9 en el móvil; para quien dispara en película y copia sus propios negativos; y para quien no quiere enviar sus fotos a la nube. El uso es simplemente: instala la app, elige una foto, ajusta y exporta; sin ordenador y sin programar. Usuarios de iPhone, atención: el repositorio original solo tiene versión Android; una versión para iOS no se indica allí.

## Qué puede hacer

- **Revelado en color y blanco y negro M9**: modos M9 Rápido / Alta calidad / Completo incorporados, además de un LUT de luz diurna y un modo blanco y negro MONOPAN; los modelos de color funcionan directamente en el móvil, totalmente sin conexión.
- **Importa RAW de muchas cámaras**: abre RAW con el selector de archivos del sistema, y también JPEG y PNG; la decodificación se ha probado con muestras DNG, ARW, NEF, CR2, CR3, RAF, RW2 y ORF (la compatibilidad real depende del modelo de cámara y de la compresión).
- **Escaneo de película y revelado de negativos**: trata negativos en color y en blanco y negro fotografiados, con 8 perfiles de película en color, muestreo ampliado de la base de la película, bloqueo de color para todo un rollo, y revelado y exportación por lotes.
- **Carga tus propios LUT**: en la pantalla principal elige «LUT → Cargar .cube» para aplicar un LUT 3D compatible con sRGB a la vista previa y a las exportaciones; la app también incluye aspectos de película incorporados (la v1.5.0 incluye 40 LUT de película originales, 13 controles de textura y 12 recetas de cuarto oscuro).
- **Edición básica**: balance de blancos RAW (preajustes de luz, entrada en Kelvin, cuentagotas de gris), recorte y rotación, exposición/luces/sombras/color/nitidez y más, viñeta, comparación con la foto original, deshacer e historial; exporta a resolución original o a un tamaño personalizado.

## Cómo usarla / notas

- Instalación: descarga el APK más reciente desde las Releases del repositorio original (el README marcaba la v1.5.3 como la última al comprobarlo el 2026-12-11) e instálalo en un móvil ARM64 con Android 10 o posterior. Descarga solo desde el repositorio original, no desde fuentes desconocidas.
- Al revelar DNG de la M9, prueba primero los tres modos M9 contra el original y luego afina el balance de blancos y la exposición; al aplicar un LUT, elige uno hecho para el espacio de color de tu foto (para fotos, normalmente uno sRGB).
- La compatibilidad RAW depende del modelo de cámara y de la compresión; que un formato no se abra no significa que la app esté rota: prueba primero una muestra en otro formato.
- Todo es sin conexión y se procesa localmente; las fotos nunca se suben. Esa es la mayor diferencia frente a los servicios de edición en la nube.

## Proyectos relacionados

- [AnyCam / OffLineM9, traslado del color](../04-investigacion/anycam-offlinem9.md): Traslada el color M9 a cualquier RAW
- [leica-m9-style-lut](../04-investigacion/leica-m9-style-lut.md): Un LUT de color M9 para editar en el ordenador

---

Ve al repositorio original y dale una estrella para apoyar al autor: [marvinsir/leica-m-darkroom](https://github.com/marvinsir/leica-m-darkroom)
