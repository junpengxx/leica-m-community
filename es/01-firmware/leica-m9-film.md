<p align="center"><a href="../../01-固件/leica-m9-film.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/leica-m9-film.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m9-film, firmware con filtros de película [firmware M9]

> Modelo：M9 ｜ Tipo：Firmware ｜ Etiquetas：color、comunitario

[Volver al firmware comunitario](README.md) ｜ [Volver a la página M9](../modelos/M9.md) ｜ [Volver al inicio](../README.md)

En una frase: firmware comunitario que añade filtros de película a la M9; los filtros van en una carpeta FILM de la tarjeta SD y se eligen en el menú, sin reflashear para cambiarlos. Esta página solo presenta y enlaza al repositorio original; aquí no se espeja ni se realoja ningún archivo de firmware.

| Elemento | Detalle |
|---|---|
| Autor | @ZexinLiu725 |
| Repositorio original | https://github.com/ZexinLiu725/leica-m9-film |
| Licencia | MIT (LICENSE añadido por el autor el 2026-12-18); código en src/film-sd/ y tools/, imágenes promocionales en promo/, compilación en BUILDING.md; licencia de Pro Max en third-party/ |
| Aplicable a | Leica M9 (alcance declarado por el autor; M9-P / M-E / M Monochrom sin verificar) |
| Base | Sobre el [firmware mejorado Leica M9 Pro Max](Leica-M9-Pro-Max.md) de LiJianle; el autor acredita su menú, balance de blancos, JPEG y perfiles |
| Versión | RC40 revisada (comprobado el 2026-12-31; basada en Pro Max v1.4; probada por el autor en cámara real, única versión recomendada; RC36.5 se retiró el 2026-12-29, actualiza a RC40 o vuelve a RC24) |
| Descarga | [RC40 revisada (recomendada por el autor)](https://github.com/ZexinLiu725/leica-m9-film/releases) ｜ [RC24 (versión anterior)](https://github.com/ZexinLiu725/leica-m9-film/releases/tag/RC24) ｜ [RC23-C2 (última versión con película integrada)](https://github.com/ZexinLiu725/leica-m9-film/releases/tag/RC23-C2) |

## Introducción

El autor añade filtros externos sobre la base Pro Max: película positiva GR (varias intensidades), negativa GR, Kodak 5207, Kodak TX400 y Kodak UM400 como archivos .M9F en la carpeta FILM de la SD, escaneados al encender y elegidos en el menú. Según el autor, los colores positivos se ajustaron contra una Ricoh GR real en las mismas escenas y aún se están puliendo; véanse las muestras en el repositorio original.

## Qué hace / precauciones

- Qué hace: colores de película directos en el JPEG de la M9, con filtros externos sin reflashear.
- Precauciones: flashear firmware modificado conlleva riesgo de dejar la cámara inutilizable y perder garantía; carga completa y tarjeta con firmware oficial lista para revertir; para el procedimiento general, ver los [pasos para actualizar el firmware de la M9 / M Monochrom](../03-guias-diagnostico/actualizar-firmware.md). Descarga e instrucciones solo según el repositorio del autor; este archivo no ofrece descarga de firmware.
- Licencia: código abierto MIT; esta página solo presenta y enlaza, sin espejar firmware.
- Desde RC24 no hay película integrada: las 8 películas son externas, copia la carpeta FILM entera a la raíz de la tarjeta SD; el problema del halo está corregido. Si quieres película integrada, RC23-C2 es la última versión con ella, enlace en la tabla superior.

## Proyectos relacionados

- [Firmware mejorado Leica M9 Pro Max](Leica-M9-Pro-Max.md)
- [Firmware con aspecto de película Leica-M-FilmLab [firmware M9/MM]](Leica-M-FilmLab.md)

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/ZexinLiu725/leica-m9-film
