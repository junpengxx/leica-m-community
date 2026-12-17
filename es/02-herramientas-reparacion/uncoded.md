<p align="center"><a href="../../02-工具与修复/uncoded镜头元数据修正.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/uncoded.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# uncoded, corrección de metadatos de objetivo [herramienta M9]

> Modelo：M9 ｜ Tipo：Herramientas y reparación

[Volver a herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: 6-bit, código prestado, objetivo de terceros, metadatos DNG, nombre de objetivo erróneo, macOS

En una frase: cuando un objetivo de terceros toma prestado un código
6-bit de Leica, el DNG registra el nombre del objetivo prestado; esta
utilidad para Mac reescribe los metadatos con el objetivo real.

| Dato | Contenido |
|---|---|
| Autor | @arthursoares |
| Repositorio | https://github.com/arthursoares/uncoded |
| Licencia | GPL-3.0 |
| Tipo | Corrección en posproducción (reescribe metadatos de objetivo en DNG ya fotografiados, sin tocar la cámara) |
| Compatibilidad | macOS 14 o posterior; el autor confirmó el 2026-12-12: aún no detecta automáticamente los códigos 6-bit de M8/M9; la selección manual debería funcionar pero no está verificada con archivos M9 reales (manual workflow, unverified) |

## Qué es

Los objetivos de terceros no tienen código 6-bit propio, así que un
truco habitual es tomar prestado el de un Leica parecido (puntos
pintados o adaptador codificado) para que el cuerpo aplique la
corrección correcta de viñeta y color. El precio: los metadatos
EXIF/DNG nombran el objetivo prestado, y organizar o filtrar fotos
por objetivo sale mal después.

uncoded arregla justo eso: en un Mac reescribe los metadatos de
objetivo erróneos de tus DNG con el objetivo que usaste de verdad. La
imagen no se toca; solo cambia la etiqueta.

Para quién: usuarios normales que fotografían con objetivos de
terceros o antiguos con código prestado y cuidan su archivo. El
sistema de códigos y el préstamo se explican en
[detección de objetivo y código 6-bit](../03-guias-diagnostico/deteccion-objetivo-6bit.md).

## Notas

- En M8/M9 solo selección manual, sin verificar: pruébalo primero con copias de
  unos DNG y confirma que Lightroom y demás los leen bien antes de
  procesar originales en lote.
- Haz copia de los originales antes de reescribir metadatos; un error
  en lote cuesta deshacerlo archivo a archivo.
- Solo macOS 14 o posterior. Este archivo solo enlaza al repositorio original.

## Proyectos relacionados

- [Detección de objetivo y código 6-bit](../03-guias-diagnostico/deteccion-objetivo-6bit.md): por qué y cómo se prestan códigos; lee esto primero
- [CornerFix, corrección de color en gran angular](cornerfix.md): el desplazamiento de color en bordes que el código prestado no arregla del todo

## Copyright

Esta herramienta pertenece a su autor, @arthursoares, licencia
GPL-3.0. Esta página es una presentación comunitaria; descarga desde
el repositorio original. Autores que quieran reclamar, actualizar o
retirar su obra: contactad con el mantenedor.
