<p align="center"><a href="../../04-研究与逆向/leica-m240-shutter-count-investigation.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m240-shutter-count-investigation.md">🇬🇧 English</a> | 🇪🇸 Español</a></p>

# Investigación del contador de disparos de la M240 [investigación M240]

> Modelo: M240 ｜ Tipo: Investigación e ingeniería inversa

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver al inicio](../README.md)

En una frase: Una investigación práctica sobre si la M240 tiene un contador de disparos de por vida legible, con combinaciones de botones del menú de depuración oculto para M240/M10/M11 (probadas por el autor en cámaras reales).

| Elemento | Detalles |
|---|---|
| Autor | @sawysockii |
| Repositorio | https://github.com/sawysockii/leica-m240-shutter-count |
| Licencia | Sin licencia indicada en el repositorio original (solo se presenta y enlaza, nada copiado) |
| Modelos | Principalmente la Leica M (Typ 240); las combinaciones también cubren M10/M10R y M11 (el autor indica que todas funcionan probadas en cámaras reales) |
| Versión | Publicado el 2026-12-25 (comprobado el 2026-12-31) |

## Introducción

El autor compró una M240 de segunda mano y quiso saber cuántas fotos había hecho, así que desarmó el firmware bloque a bloque buscando un contador: un volcado completo de la memoria flash del procesador principal (67 MB) no contiene ningún contador de disparos de por vida; un número en las notas del fabricante del DNG aumenta al disparar pero salta y da la vuelta, así que no es un contador de por vida; el registro real de disparo/armado vive en la memoria propia del controlador de la cámara, fuera del alcance ordinario. El repositorio incluye datos, figuras, cuadernos Jupyter y un atlas interactivo de funciones del firmware.

Lo más útil para propietarios normales son las combinaciones del menú de depuración oculto (probadas por el autor): en la M240, abre Reset y detente en «Reset camera settings?» sin confirmar, mantén DEL y pulsa ↑→↓←↑, suelta, mantén DEL otra vez y pulsa ↑←↓→↑; en la M10/M11 haz las mismas dos secuencias desde Main Menu → Camera Information → Regulatory Information, manteniendo PLAY (cada vez como pulsación larga). La M10/M11 también tienen una combinación de DEBUG Service Menu, ver la tabla en el repositorio original.

## Qué hace / Notas

- Qué hace: explica por qué no se puede leer el contador de disparos de la M240 y qué es cada número; da las entradas al menú de depuración de M240/M10/M11.
- Notas: en el menú de depuración, mira pero no cambies nada; un ajuste erróneo puede alterar la cámara, consulta [menú de servicio: mirar, no cambiar](../03-guias-diagnostico/menu-servicio.md). El contador real de una M240 usada solo puede leerlo el servicio técnico de Leica.

## Proyectos relacionados

- [leica-m240-shutter-counter](../02-herramientas-reparacion/leica-m240-shutter-counter.md): herramienta USB de contador de disparos (el autor indica que no está probada en una cámara real)
- [LeicaHacks](leicahacks.md): ingeniería inversa del contenedor de firmware y la interfaz de depuración de la M240, punto de partida de esta investigación

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/sawysockii/leica-m240-shutter-count
