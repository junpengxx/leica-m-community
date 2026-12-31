<p align="center"><a href="../../02-工具与修复/leica-sl-shutter-counter.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/leica-sl-shutter-counter.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-sl-shutter-counter [herramienta SL]

> Modelo：SL ｜ Tipo：Herramientas y reparación

[Volver a herramientas](README.md) ｜ [Volver a otros modelos](../modelos/otros-modelos.md) ｜ [Volver al inicio](../README.md)

En una frase: Lee el contador de disparos desde etiquetas MakerNote no documentadas en los RAW de la SL3: un número que la cámara no muestra.

| Elemento | Detalles |
|---|---|
| Autor | @ClickCalickClick |
| Repositorio | https://github.com/ClickCalickClick/leica-sl-shutter-counter |
| Licencia | MIT |
| Modelos | Leica SL3 (contadores); SL2 / SL2-S / CL (sin contador guardado, solo otra información) |
| Comprobado | 2026-12-31 |

## Introducción

Dale un RAW de la SL3 y extrae el contador del obturador mecánico, las exposiciones totales, una estimación del obturador electrónico, los ciclos de encendido, además de la fecha de fabricación del cuerpo, el firmware y datos del objetivo, desde etiquetas MakerNote no documentadas. Hay versión de línea de comandos (Python, sin dependencias) y una app de arrastrar y soltar que se compila en local. La SL2 / SL2-S / CL no guardan contador; la herramienta lee la otra información y lo dice claramente en vez de inventar un número.

## Notas

- El contador es una foto tomada al encender, no un número escrito en vivo mientras fotografías.
- Los incrementos están verificados, el punto cero no: la diferencia entre dos lecturas es fiable, el total absoluto debe tratarse con cuidado.

## Proyectos relacionados

- [M11ShutterCount](m11-shutter-count.md): Herramienta de contador de disparos M11 de solo lectura
- [leica-m10-shutter-counter](leica-m10-shutter-counter.md): Herramienta de contador de disparos M10

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/ClickCalickClick/leica-sl-shutter-counter
