<p align="center"><a href="../../04-研究与逆向/leica-m9-style-lut.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m9-style-lut.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m9-style-lut [Color M9]

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa ｜ Etiquetas：color

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En una línea:** Los estilos internos de la M9, extraídos del firmware de la M9 (1.210 / 1.216) y empaquetados como archivos de color listos para usar — blanco y negro, vintage y color — para que al aplicar uno la foto tome el sabor de la M9 tal como sale de la cámara.

| Dato | Detalle |
|---|---|
| Autor | @LaowuENT |
| Repositorio original | [LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut) |
| Licencia | No indicada en el repositorio original |
| Cámaras / plataforma | No es un programa independiente: es un conjunto de archivos de color para Capture One, Lightroom, Photoshop, DaVinci Resolve y editores similares; versión v1.0.0 (2026-11-05) |

## Introducción sencilla

La M9 trae de fábrica unos cuantos aspectos listos (blanco y negro, el tono marrón cálido «vintage» y color), pero normalmente la cámara solo los aplica cuando disparas en JPG. Este proyecto extrae esos aspectos del firmware de la M9 y los convierte en archivos que puedes aplicar en tu programa de edición en el ordenador.

Los términos en palabras simples: un **LUT** es una «tabla de consulta de filtro de color»: el programa busca cada color en la tabla y lo convierte al aspecto buscado; `.cube` es el formato de LUT más universal y muchos programas lo aceptan. **ICC** y **XMP** son archivos de perfil de color para programas concretos: aquí los ICC son para Capture One y los XMP para Lightroom. Es el mismo conjunto de aspectos con distinto envoltorio; elige el de tu programa.

Para quién: para quien dispara en DNG (el archivo original de la cámara) con la M9 pero le gustan los aspectos JPG de la cámara — al aplicar uno al revelar ya no hay que elegir entre «el margen de edición del DNG» y «el sabor propio de la cámara». Las fotos de otras cámaras también pueden vestir el aspecto M9. No hay que instalar programas nuevos ni programar: coloca los archivos en el editor que ya usas y selecciona uno.

## Qué puede hacer

- `ICC_v1.1.3/`: 11 archivos `.icc` (5 intensidades de blanco y negro, 5 de vintage, 1 de color), para Capture One.
- `CUBE_sRGB通用/`: 11 archivos `.cube` (las mismas 5 + 5 intensidades más 1 de color), para Photoshop, DaVinci Resolve y programas similares.
- `XMP_LR/`: 3 archivos `.xmp` para Lightroom, solo la intensidad estándar.
- El aspecto vintage produce un monocromo marrón cálido; todo el conjunto se basa en un balance de blancos de 5600K.

## Cómo usarlo / notas

- **Aplícalo a una imagen terminada, no a datos en bruto.** Estos `.cube` son LUT del espacio sRGB (sRGB es el espacio de color de pantalla más común), no archivos de calibración de cámara: la entrada debe ser una imagen o un vídeo ya terminados, que hayan pasado por el revelado RAW, el balance de blancos y el ajuste de exposición. No metas datos RAW lineales directamente. En palabras simples: revela primero la foto con normalidad, deja bien el balance de blancos y la exposición, y luego aplica el aspecto.
- Capture One (según el repositorio original): coloca los archivos ICC en `C:\Users\Administrator\AppData\Local\CaptureOne\Color Profiles\`, abre el DNG y en Características básicas → Perfil ICC elige «Mostrar todo», luego el ICC cuyo nombre empieza por `LW_Leica M9_...`; pon la curva en Respuesta lineal, no en Automático.
- Los archivos ICC y XMP se convirtieron desde los `.cube`; el autor dice que si tienes problemas, uses directamente los archivos `.cube`.
- Los nombres de archivo contienen espacios, así que ponlos entre comillas al citarlos desde la línea de comandos o un script.

## Proyectos relacionados

- [m9-simulation, LUT de simulación del color](m9-simulation.md): Otro LUT de simulación del color M9: compara los resultados
- [AnyCam / OffLineM9, traslado del color](anycam-offlinem9.md): Traslada el color M9 a cualquier RAW en el ordenador
- [Leica M Darkroom, app de cuarto oscuro](../02-herramientas-reparacion/leica-m-darkroom.md): Revela con color M9 directamente en el móvil

---

Ve al repositorio original y dale una estrella para apoyar al autor: [LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut)
