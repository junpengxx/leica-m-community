<p align="center"><a href="../../04-研究与逆向/leica-m11-ev-lock.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m11-ev-lock.md">🇬🇧 English</a> | 🇪🇸 Español</a></p>

# leica-m11-ev-lock [investigación M11]

> Modelo：M11 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver a la página M11](../modelos/M11.md) ｜ [Volver al inicio](../README.md)

En una frase: análisis y registro de investigación de un parche de firmware para un problema de temporización del bloqueo de exposición (AE lock) en la M11-D. 🔴 Riesgo alto: el firmware modificado puede dejar la cámara inutilizable y afectar la garantía; no es oficial ni se recomienda a usuarios normales. Esta página es solo un registro que enlaza al repositorio original; aquí no se espeja ni se realoja ningún archivo de firmware.

| Elemento | Detalle |
|---|---|
| Autor | @diversario |
| Repositorio original | https://github.com/diversario/leica-m11-ev-lock |
| Licencia | MIT (parche y script); el firmware original de Leica no está en el repositorio y debe aportarlo el usuario |
| Aplicable a | Leica M11-D (alcance probado por el autor); el mismo comportamiento en una M11 normal con pantalla apagada es análisis del autor, sin verificar por modelo |

## Introducción

El autor analiza un problema de temporización por el que la exposición bloqueada al medio pulsar puede ser sustituida por una medición más (más visible con pantalla apagada / sin live view), y ofrece un parche con script de aplicación para su versión de firmware, documentando cómo localizó la causa. Dice que funciona en su propia M11-D y el problema desapareció; la vuelta al firmware original no se probó instalada y la muestra es una sola cámara. También señala que el comportamiento podría ser intencionado por Leica, así que la conclusión queda incierta.

## Qué hace / precauciones

- Qué hace: registro de investigación para entender la temporización del bloqueo AE y el interior del firmware en la familia M11.
- 🔴 Aviso de riesgo alto: aplicar el parche es flashear firmware modificado, lo que puede impedir que la cámara arranque y afectar la garantía; no está aprobado por Leica ni se recomienda a usuarios normales. Lo seguro es leer las conclusiones; descarga y pasos solo según el repositorio del autor, y este archivo no ofrece descarga de firmware ni del parche.

## Proyectos relacionados

- [m11-firmware-notes](m11-firmware-notes.md)
- [M11](../modelos/M11.md)

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/diversario/leica-m11-ev-lock
