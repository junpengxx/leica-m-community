<p align="center"><a href="../../01-固件/Leica-M-FilmLab-胶片固件.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/Leica-M-FilmLab.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Firmware con aspecto de película Leica-M-FilmLab [firmware M9/MM]

> Modelo： M9 / M Monochrom ｜ Tipo：Firmware ｜ Etiquetas：color、comunitario

[Volver a la lista de firmware comunitario](README.md) | [Volver al inicio](../README.md)
Palabras clave: simulación de película, aspectos de película, directo de cámara, blanco y negro, color, TMax, Tri-X, Portra, Ektar, Gold200

En una línea: varios aspectos de película integrados en los menús de la
M9 / M Monochrom: elige un ajuste y dispara, conservando el aspecto
Standard oficial.

| Dato | Detalles |
|---|---|
| Autor | shanleiguang |
| Repositorio original (descarga allí) | https://github.com/shanleiguang/Leica-M-FilmLab |
| Licencia | Al comprobarlo el 2026-12-12, el repositorio original no tenía archivo LICENSE; este archivo solo lo presenta y enlaza, y no realoja los archivos de firmware. Las condiciones de uso son las que indique el autor |
| Firmware base | M9 basada en el oficial 1.216; MM (M Monochrom CCD original, etiquetada Typ 220 en el README del autor) basada en el oficial 1.022. La versión MM es solo en blanco y negro; no hay versión en color |
| Nivel de riesgo | Flasheo. Conserva siempre el firmware oficial para poder volver atrás |

## Versiones (comprobadas en el repositorio del autor el 2026-12-12)

| Modelo | Versión | Contenido | Archivo de instalación |
|---|---|---|---|
| M9 | v0.1_bw01 | 4 aspectos de película B/N, el color sigue siendo el oficial | m9-1_216_v01_bw01.upd |
| M9 | v0.1_color01 | 4 aspectos de película en color | m9-1_216_v01_color01.upd |
| M9 | v0.1_combined | 4 aspectos B/N + 4 en color + Vintage | m9-1_216_v01_combined.upd |
| MM | v0.1_mm01 | 4 aspectos de película B/N | Mm-1_022_v01_mm01.upm |

Para las sumas de comprobación, usa los valores SHA-256 publicados en el
repositorio del autor y verifícalos tras la descarga.

## Ajustes de película (versión combinada para M9)

Se seleccionan en los ajustes de Contraste de la cámara; para color, pon
Saturación con el mismo nombre; para blanco y negro, pon Saturación en
B&W / Vintage.

| Contraste | Color | Blanco y negro |
|---|---|---|
| Gold/TM | Gold200 | T-Max 100 |
| Portra/3200 | Portra400 | Delta 3200 |
| Standard | Oficial | Oficial |
| Ektar/5222 | Ektar100 | Double-X 5222 |
| VS/TriX | E100VS | Tri-X 400 |

Versión MM, se selecciona en los ajustes de Contraste (tabla de menú del
README del autor):

| Contraste | Aspecto de película |
|---|---|
| Low | FP4 Plus |
| Med-low | Acros 100 II |
| Standard | Oficial |
| Med-high | Double-X 5222 |
| High | Tri-X 400 |

Las imágenes de ejemplo están en el repositorio del autor.

## Instalación y vuelta atrás (resumen de las instrucciones del autor)

1. Conserva primero el archivo de firmware oficial (M9: m9-1_216.upd;
   MM: Mm-1_022.upm) para poder volver atrás.
2. Descarga la versión que quieras desde el repositorio del autor y
   renómbrala con el nombre de archivo oficial (M9: `m9-1_216.upd`;
   MM: `Mm-1_022.upm`).
3. Ponla en la raíz de la tarjeta SD (el nivel más externo, no en una
   carpeta).
4. En la cámara: SET → Firmware → Update.
5. Vuelta atrás: vuelve a poner el archivo de firmware oficial en la raíz
   de la tarjeta y pasa por SET → Firmware → Update de la misma manera.

Usa la batería llena y confirma tu modelo y la versión de firmware base
antes de flashear; el flasheo es bajo tu responsabilidad (el aviso del
autor dice lo mismo).

## Proyectos relacionados

- [Descargas de firmware oficial](firmware-oficial.md): Ten listo el firmware oficial antes de flashear: lo necesitas para volver atrás (el 1.022 oficial de la MM está en la zona de descargas de Leica; este archivo no realoja archivos .upm)
- [Guía de la M Monochrom](../03-guias-diagnostico/guia-m-monochrom.md): En qué se diferencia la MM de la M9
- [leica-m9-firmware, ingeniería inversa completa](../04-investigacion/leica-m9-firmware.md): La base teórica del cambio de color: matrices y curvas dentro del firmware
- [LeicaHacks, desempaquetado de firmware](../04-investigacion/leicahacks.md): La herramienta temprana para desempaquetar el firmware original

## Copyright

Este firmware es obra de su autor, shanleiguang; esta página es solo una
presentación y un enlace. Leica, M9, M Monochrom y los nombres de las
películas son marcas de sus respectivos propietarios.
