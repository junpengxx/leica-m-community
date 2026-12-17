<p align="center"><a href="../../04-研究与逆向/m11-firmware-notes.md">🇨🇳 中文</a> | <a href="../../en/04-research/m11-firmware-notes.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# m11-firmware-notes [investigación M11]

> Modelo：M11 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver a la página M11](../modelos/M11.md) ｜ [Volver al inicio](../README.md)

En una frase: Notas y herramientas de ingeniería inversa del firmware M11: contenedor .FW, comprobaciones de integridad y tablas de color JPEG; sin binarios de firmware en el repo.

| Elemento | Detalle |
|---|---|
| Autor | @matnetik |
| Repo original | https://github.com/matnetik/m11-firmware-notes |
| Licencia | MIT |
| Modelos | Leica M11 / M11 Monochrom (según el análisis del autor; otras variantes por verificar) |

## Presentación

Análisis de solo lectura del firmware M11: estructura del contenedor .FW y su cadena de hashes, tablas de color y reducción de ruido del JPEG directo, decodificación de tablas de viñeteado y herramientas para descomprimir, editar y reconstruir imágenes. El repo solo contiene hallazgos y herramientas: ni firmware original de Leica ni firmware modificado. El autor registra una compilación modificada arrancando en una cámara.

## Qué hace / Precaución

- Qué hace: estudiar offline paquetes de firmware descargados por ti y entender la diferencia entre actualización parcial y flasheo completo.
- Precaución: flashear una compilación modificada puede dejar la cámara inutilizable y afectar la garantía; no se recomienda a usuarios generales. El flasheo completo reescribe el sistema sin reversión automática.

## Relacionados

- [M11](../modelos/M11.md)

---

Dale una estrella al repo original para apoyar al autor: https://github.com/matnetik/m11-firmware-notes
