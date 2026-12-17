<p align="center"><a href="../../04-研究与逆向/leicahacks.md">🇨🇳 中文</a> | <a href="../../en/04-research/leicahacks.md">🇬🇧 English</a> | 🇪🇸 Español</a>

# LeicaHacks [Herramientas M8/M9]

> Modelo：跨机型 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

En una frase: Kit temprano de ingeniería inversa de firmware Leica M: `pwadsplit` desempaqueta los paquetes de firmware de M8/M9 y `xortool` trata el cifrado XOR del firmware de la M9.

| Elemento | Detalles |
|---|---|
| Autor | @alexhude |
| Repositorio original | https://github.com/alexhude/LeicaHacks |
| Licencia | No indicada en el repositorio original |
| Cámaras | Lo relevante para la M9 son las herramientas de paquetes de firmware M8/M9; el repositorio también contiene herramientas para la M240 (según el repositorio original) |

## Explicado en sencillo

Es un proyecto temprano (el repositorio original se creó en 2019) y una de las bases de mucha investigación posterior sobre el firmware de la M9. Ya entonces el autor había averiguado cómo está montado el paquete de firmware de la M9.

Las dos herramientas directamente relacionadas con la M9, en palabras llanas: `pwadsplit` desmonta los paquetes de actualización de firmware de M8/M9 (PWAD es el formato de empaquetado del firmware, como un archivo grande); `xortool` trata el cifrado XOR del firmware de la M9 (XOR es una forma sencilla de cifrado que mezcla el contenido para que no se pueda leer hasta deshacerlo; esta herramienta lo deshace y lo procesa).

El repositorio también contiene scripts de IDA, firmas y varias herramientas para la M240 (IDA es un software de análisis muy usado en ingeniería inversa), que no tienen nada que ver con la M9: no los confundas al explorarlo.

Para quién es: para quien haga ingeniería inversa de firmware o quiera rastrear el origen de la investigación sobre la M9. Para fotografiar a diario no sirve de nada, y usar estas herramientas requiere base de programación e ingeniería inversa. Para el panorama completo y actual, empieza por leica-m9-firmware en esta lista, que documenta por completo el empaquetado, el cifrado y la comprobación.

Cómo empezar: mira el directorio `Tools/` del repositorio original; su README es breve y el uso detallado de cada herramienta no está indicado en el repositorio original: habrá que leer el código.

## Qué puede hacer / precauciones

- Qué puede hacer: desmontar paquetes de firmware M8/M9 en un ordenador y tratar el cifrado XOR del firmware de la M9, para estudiar la estructura interna del firmware.
- ⚠️ Riesgo: son herramientas de investigación. Si desempaquetas y modificas un paquete y luego flasheas el firmware modificado en una cámara, la M9 no tiene un modo de recuperación documentado (si una actualización sale mal no hay vía oficial de vuelta) y la cámara puede quedar inutilizable (que no arranque). No flashees firmware modificado en una cámara real.
- Precauciones: el proyecto es antiguo y las herramientas pueden necesitar un entorno viejo para compilarse y ejecutarse; los requisitos exactos no están indicados en el repositorio original.

## Proyectos relacionados

- [leica-m9-firmware, ingeniería inversa completa](leica-m9-firmware.md): El despiece completo del firmware: qué mirar después de desempaquetar
- [Leica-M-FilmLab, firmware con aspecto de película](../01-firmware/Leica-M-FilmLab.md): Desempaquetar es el primer paso hacia el firmware con aspecto de película

---

Ve al repositorio original y dale una estrella para apoyar al autor: https://github.com/alexhude/LeicaHacks
