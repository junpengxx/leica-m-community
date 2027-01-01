<p align="center"><a href="../../01-固件/flying-german.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/flying-german.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Flying German, firmware con cargador de aplicaciones [firmware M9]

> Modelo: M9 ｜ Tipo: Firmware ｜ Etiquetas: Cargador de aplicaciones, Comunidad, Solo verificado en emulador

[Volver a la lista de firmware](README.md) ｜ [Volver a la página del modelo M9](../modelos/M9.md) ｜ [Volver al inicio](../README.md)

En una frase: Firmware comunitario basado en Leica M9 Pro Max que añade a la M9 un lanzador de aplicaciones y un SDK para aplicaciones de terceros, con apps `.M9A` actualizables desde la tarjeta SD; **verificado solo en emulador, aún sin probar en una cámara real**. Esta página solo lo presenta y enlaza al repositorio original, sin copiar ni realojar archivos de firmware.

> ⚠️ **Advertencia de riesgo: la v1.0.0 pasa el arranque en frío y la suite de regresión solo en el emulador; todavía no se ha verificado en ninguna M9 física.** El autor lo indica claramente en el repositorio original. El firmware modificado conlleva riesgos de bloqueo y de garantía, y sin prueba en cámara el riesgo es mayor; espera a un informe de prueba en cámara real antes de plantearte instalarlo, y no uses tu cámara principal como primera prueba.

| Elemento | Detalles |
|---|---|
| Autor | @RyanYuFish |
| Repositorio | https://github.com/RyanYuFish/flying-german |
| Licencia | GPL-3.0 (ver LICENSE en el repositorio original; código publicado) |
| Modelos | Leica M9 (modelo objetivo del autor); M9-P / M-E (Typ 220) / M Monochrom sin mención ni verificación del autor, por verificar |
| Versión | v1.0.0 (comprobado el 2027-01-01; primera publicación formal el 2026-12-31) |
| Verificación | **Solo verificado en emulador, sin probar en cámara real** (según declara el autor) |
| Descarga | [Releases en el repositorio original](https://github.com/RyanYuFish/flying-german/releases) |

## Introducción

Flying German se construye sobre el programa oficial 1.216 de Leica y la base Leica M9 Pro Max v1.4, añadiendo un lanzador de aplicaciones de doble panel que se abre desde el menú nativo `MENU -> Flying German`, diseñado para la pantalla de 320×240 y siguiendo el idioma del menú de la cámara. Coloca archivos de app `.M9A` en `\FLYGERMN\APPS\` de la tarjeta SD para actualizarlos en caliente; las versiones de la tarjeta sustituyen a las integradas en el firmware. La app de sistema integrada Pro Max Set ofrece optimización de rango dinámico, reconstrucción de altas luces, reducción de ruido a ISO alto, calidad JPEG, balance de blancos mejorado, aspectos de película, grano, sello de fecha y enmascarado de píxeles calientes en cámara. La publicación incluye el firmware base, un paquete para SD, un SDK de terceros (cabeceras, scripts de enlazado y empaquetador para crear tus propias apps `.M9A`) y tres apps de ejemplo (PROMAX, HELLO y DOOM; el archivo de datos de DOOM no está incluido).

## Qué hace / Notas

- Qué hace: da a la M9 una plataforma de aplicaciones extensible, para que terceros escriban apps en cámara con el SDK y las ejecuten desde la tarjeta sin reinstalar un firmware completo cada vez.
- Notas: **la ausencia de prueba en cámara real es la mayor incertidumbre ahora mismo**: pasar en un emulador no garantiza que una cámara real arranque, dispare o pueda volver atrás. Carga la batería por completo, haz copia de las fotos y ten listo el 1.216 oficial para volver; consulta los [pasos de actualización de firmware M9 / M Monochrom](../03-guias-diagnostico/actualizar-firmware.md). La descarga y la instalación siguen el repositorio del autor; este archivo no ofrece archivos de firmware.
- Licencia: código abierto GPL-3.0, fuente en el repositorio original; esta página solo lo presenta y enlaza, sin copiar el firmware.

## Proyectos relacionados

- [Firmware mejorado Leica M9 Pro Max](Leica-M9-Pro-Max.md) (la base de Flying German)
- [leica-m9-film, filtros de película](leica-m9-film.md)
- [Darkroom 9, simulación de película](darkroom-9.md)

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/RyanYuFish/flying-german
