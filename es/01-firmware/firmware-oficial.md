<p align="center"><a href="../../01-固件/官方固件下载.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/official-firmware.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# 01 · Descargas de firmware

> Modelo: Todos los modelos ｜ Tipo：Firmware ｜ Etiquetas：oficial

[Volver al inicio](../README.md) | Palabras clave: descarga de firmware, 1.216, 1.210, 1.202, M Monochrom, 1.022, actualización, upd, upm

## Empieza aquí

- La versión más reciente de la M9 es la **1.216** (2017-11-29), para la M9 / M9-P / M-E.
- La M Monochrom (CCD original) usa un firmware aparte, última versión
  **1.022** (2017-11-29), con archivos .upm no intercambiables con los .upd
  de la M9; ver «Firmware de la M Monochrom» más abajo.
- Para el procedimiento de actualización, consulta
  [Pasos para actualizar el firmware de la M9 / M Monochrom](../03-guias-diagnostico/actualizar-firmware.md)
  y síguelos tal cual.
- Comprobado el 2026-12-11: la zona oficial de descargas de Leica **sigue
  ofreciendo los archivos de firmware 1.202, 1.210 y 1.216** (.upd, unos
  8,8–8,97 MB):
  [Zona de descargas de Leica (M9 y M9-P)](https://leica-camera.com/en-US/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_topic=1074&page=4)
  Mientras la web oficial los siga teniendo, descarga primero desde Leica.

> **Los archivos de firmware están archivados en este repositorio** (Releases,
> archivos originales obtenidos de leica-camera.com el 2026-12-11):
> [M9 1.216](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_216.upd) · [M9 1.210](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_210.upd) · [M9 1.202](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_202.upd) · [M9 1.196](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_196.upd) · [MM 1.022](https://github.com/junpengxx/leica-m-community/releases/download/firmware/Mm-1_022.upm) · [M8 2.024](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_024.upd) · [M8 2.014](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_014.upd).
> Firmware © Leica; archivo comunitario, se retirará si lo solicita el titular.
> Comprueba el SHA-256 de la tabla tras descargar.

## Versiones de firmware de la M9

| Versión | Fecha | Qué cambió (en una línea) | Archivo |
|---|---|---|---|
| 1.002 | 2009-09-09 | Versión inicial | Ninguno |
| 1.116 | 2010-03-15 | Zoom/formateo más rápidos, compatibilidad con tarjetas SD, correcciones de dominante de color y viñeteado en gran angular, varias correcciones menores | Ninguno |
| 1.138 | 2010-08-06 | Compatibilidad SDHC mejorada, balance de blancos automático mejorado, guardado de perfiles mejorado, corrección del apagado automático | Ninguno |
| 1.162 | 2011-06-15 | Uniformidad de color con objetivos gran angular, estabilidad del sistema | Ninguno |
| 1.174 | 2011-11-08 | Corrige la compatibilidad con algunas tarjetas de memoria más nuevas (algunas SanDisk UHS-I seguían sin recomendarse en aquel momento) | Ninguno |
| 1.176 | 2011-12-06 | Todas las tarjetas SanDisk entonces a la venta, probadas (sin garantía para tarjetas posteriores del mismo nombre) | Ninguno |
| 1.196 | 2012-07-23 | Más compatibilidad con tarjetas SD, detección del objetivo APO-Summicron-M 50 f/2 ASPH, gestión de energía | [m9-1_196.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_196.upd) 9.231.320 bytes<br>SHA-256 `f659a72709b9cf259522e3b1f829a2410bf15417820dc15d6c9b1d6eed3719a5` |
| 1.202 | 2014-11-15 | Detección de los objetivos Summarit-M 35/50/75/90 f/2.4 | [m9-1_202.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_202.upd) 9.228.516 bytes<br>SHA-256 `7f7bc56cc8444da507823b101afd682d40a8f612a049f99f5657900b7ebb2628` |
| 1.210 | 2016-11 | Detección del objetivo Summaron-M 28 f/5.6 | [m9-1_210.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_210.upd) 9.377.664 bytes<br>SHA-256 `4eb7b87f6820a2539facad40327744355687bd5a77936acfb3d7773336d98535` |
| **1.216** | **2017-11-29** | **Detección de los objetivos Thambar-M 90 f/2.2 y Noctilux-M 75 f/1.25 ASPH (versión más reciente)** | [m9-1_216.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_216.upd) 9.407.124 bytes<br>SHA-256 `c3d30d7124abe6a3674cf2095719c178454b8773b1454cb70cf54ae468024da4` |

## Firmware de la M Monochrom (CCD original)

La versión más reciente es la **1.022** (2017-11-29, publicada el mismo día
que la 1.216 de la M9); solo añade la detección de los objetivos Thambar-M
90 f/2.2 y Noctilux-M 75 f/1.25 ASPH. Comprobado el 2026-12-12: la zona
oficial de descargas de Leica sigue ofreciendo los archivos .upm 1.008,
1.016 y 1.022 (indicados como 5,72 MB):
[Zona de descargas de Leica (sistema M)](https://leica-camera.com/en-GB/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_language=984&page=3)
Busca en esa página la entrada «Firmware Leica M Monochrom (Firmware
1.022)». Mientras la web oficial los siga teniendo, descarga primero desde
Leica; el archivo 1.022 también está archivado en Releases de este repositorio (ver tabla); firmware © Leica, se retirará si lo solicita el titular.

| Versión | Fecha | Qué cambió (en una línea) | Archivo |
|---|---|---|---|
| 1.002 | 2013-06 | Estabilidad del modo Discreet, correcciones de menús en francés/italiano, estabilidad de la conexión USB | Ninguno |
| 1.008 | 2014-11-15 | Detección de los objetivos Summarit-M 35/50/75/90 f/2.4 (misma tanda que la 1.202 de la M9) | Zona de descargas de Leica |
| 1.016 | 2016-11 | Detección del objetivo Summaron-M 28 f/5.6 (misma tanda que la 1.210 de la M9) | Zona de descargas de Leica |
| **1.022** | **2017-11-29** | **Detección de los objetivos Thambar-M 90 f/2.2 y Noctilux-M 75 f/1.25 ASPH (versión más reciente)** | [Mm-1_022.upm](https://github.com/junpengxx/leica-m-community/releases/download/firmware/Mm-1_022.upm) 6.001.180 bytes<br>SHA-256 `53330385edfbfb9beeffa06645bffa2789e27dda614869107698919464f80ad8` |

Tres cosas a tener en cuenta:

1. Los archivos de firmware de la MM terminan en **.upm** y los de la M9 en
   .upd: no son intercambiables, comprueba el modelo antes de descargar;
   tampoco flashees nunca firmware de la M Monochrom (Typ 246)
   (1.0.x.x / 1.1.0.0) en el cuerpo CCD.
2. El procedimiento de actualización es el mismo que el de la M9, ver
   [Pasos para actualizar el firmware de la M9 / M Monochrom](../03-guias-diagnostico/actualizar-firmware.md);
   para usar la cámara, ver [Guía de la M Monochrom](../03-guias-diagnostico/guia-m-monochrom.md).
3. La versión MM del firmware comunitario FilmLab se basa en el oficial
   1.022: descarga primero el 1.022 oficial desde Leica y consérvalo para
   poder volver atrás, ver
   [Leica-M-FilmLab](Leica-M-FilmLab.md).

## Firmware de la M8

La M8 tiene su propia línea de firmware, última versión **2.024**, no intercambiable con los .upd de la M9 (mismo sufijo .upd: comprueba el modelo). Los archivos están en Releases de este repositorio; firmware © Leica, se retirarán si lo solicita el titular.

| Versión | Archivo |
|---|---|
| 2.014 | [m8-2_014.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_014.upd) 5.017.486 bytes<br>SHA-256 `99f5254847a92c68086f37b1a4140c359379801b479df12052136abb73f09ed0` |
| **2.024 (más reciente)** | [m8-2_024.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_024.upd) 5.011.306 bytes<br>SHA-256 `95dbb319ba6b2d675437853402a8bbabe8e96796b74a52ed325fa5c8b3f68acb` |

## Dos confusiones frecuentes

1. Varios informes en foros dicen que la **1.204** mencionada en línea la
   instaló el servicio técnico tras sustituir el sensor CCD; no se conoce
   descarga pública y no está confirmado oficialmente (por verificar).
2. Una versión de firmware más alta o más baja **no puede** demostrar si el
   sensor ha sido sustituido. Para juzgar la corrosión, consulta la
   [Familia M9: comprobación de corrosión del CCD](../03-guias-diagnostico/corrosion-ccd.md).

## Fuentes

- La zona oficial de descargas de Leica y las notas oficiales de las
  versiones 1.202 / 1.210 / 1.216 (comprobado el 2026-12-11).
- Las fechas y notas de la 1.002 a la 1.196 proceden de la Leica Wiki
  (L-Camera-Forum).
- Fecha de la 1.202: Red Dot Forum y Leica Rumors la anunciaron el 2014-11-15.
- MM 1.022: notas oficiales de Leica (un solo PDF para 1.216/1.022;
  Thambar-M 90 f/2.2, Noctilux-M 75 f/1.25 ASPH)
  https://leica-camera.com/sites/default/files/Improvments%20Firmware%20Updates%201_216_1022_en.pdf ;
  fecha de publicación 2017-11-29 según la lista maestra de firmware de Red
  Dot Forum y la noticia de Leica Rumors de ese día; las entradas
  1.008/1.016/1.022 en la zona de descargas de Leica se comprobaron el
  2026-12-12.
- Fecha de la MM 1.002: Leica Rumors dice 2013-06-04; ePHOTOzine y
  Photography Blog dicen 2013-06-06; el día exacto está por verificar, así
  que la tabla da solo el mes. La 1.008/1.016 salieron en las mismas tandas
  que las versiones equivalentes de la M9, según las notas de Leica y las
  noticias de Leica Rumors.
