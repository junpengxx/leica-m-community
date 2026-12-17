<p align="center"><a href="../../04-研究与逆向/m9-simulation.md">🇨🇳 中文</a> | <a href="../../en/04-research/m9-simulation.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# m9-simulation [Color M9]

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa ｜ Etiquetas：color

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En una línea:** Una simulación de la ciencia del color de la M9: un LUT `.cube` de 33 puntos con el aspecto STD (Rec.709) y una demo web, para ver el efecto primero en el navegador y luego aplicar el archivo a fotos o vídeo.

| Dato | Detalle |
|---|---|
| Autor | @Starship111-dyx |
| Repositorio original | [Starship111-dyx/m9-simulation](https://github.com/Starship111-dyx/m9-simulation) |
| Licencia | No indicada en el repositorio original |
| Cámaras / plataforma | No indicado en el repositorio original; el repositorio contiene `Leica_M9_STD_33_Rec709.cube` y una demo web `index.html`, y no tiene README |

## Introducción sencilla

Lo que hace este proyecto, en una frase: convierte el color de la M9 en un archivo de filtro listo para usar; lo aplicas y la foto toma el sabor de la M9.

Los términos en palabras simples: un **LUT** es una «tabla de consulta de filtro de color» que el programa de edición de foto o vídeo usa para convertir los colores a un aspecto buscado; `.cube` es el formato de LUT más universal. **33 puntos** describe lo fina que es la tabla (33 puntos de muestra por canal de color), un tamaño común. **Rec.709** es el estándar de espacio de color más común para vídeo y pantallas; va en el nombre del archivo, lo que significa que este LUT está pensado para imágenes Rec.709. **STD** es el aspecto estándar de la M9.

Para quién: para quien quiera probar rápidamente el color de la M9 sin pelearse con herramientas complicadas: abre la demo web del repositorio para ver el efecto y, si te convence, descarga el archivo `.cube` y cárgalo en el editor de foto o vídeo que ya usas (la mayoría de los editores que admiten LUT 3D pueden cargar `.cube`). No hay que instalar programas especiales ni programar.

Algo que conviene dejar claro: el repositorio original no tiene README, solo el archivo LUT, la demo web y archivos de fuentes. Así que en qué fase de la imagen debe aplicarse exactamente este LUT y qué flujo recomienda el autor **no se indica en el repositorio original**. Las indicaciones de abajo son consejos generales para archivos `.cube`, no palabras del autor.

## Qué puede hacer

- `Leica_M9_STD_33_Rec709.cube`: el aspecto STD de la M9 como LUT de 33 puntos, pensado para imágenes Rec.709.
- `index.html`: una demo web para previsualizar esta simulación de color en el navegador.

## Cómo usarlo / notas

- Uso general (no procede del autor): carga el `.cube` en un editor de foto o vídeo que admita LUT 3D, aplícalo a una foto o un vídeo y luego ajusta la intensidad (si tu programa lo permite), la exposición y el balance de blancos a tu gusto.
- Como está etiquetado como Rec.709, encaja mejor con vídeo o imágenes exportadas en Rec.709. También puedes probarlo en fotos sRGB normales, pero el resultado puede diferir de lo que el autor pretendía: los requisitos de entrada no se indican en el repositorio original, así que pruébalo en una copia de una foto y compárala con el original antes de decidir.
- La licencia y las plataformas compatibles no se indican en el repositorio original; antes de un uso comercial o de redistribuirlo, consúltalo primero con el autor allí.

## Proyectos relacionados

- [leica-m9-style-lut](leica-m9-style-lut.md): Un LUT extraído del firmware original: otra fuente para comparar
- [AnyCam / OffLineM9, traslado del color](anycam-offlinem9.md): Traslada el color M9 a cualquier RAW en el ordenador

---

Ve al repositorio original y dale una estrella para apoyar al autor: [Starship111-dyx/m9-simulation](https://github.com/Starship111-dyx/m9-simulation)
