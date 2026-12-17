<p align="center"><a href="../../02-工具与修复/leica-m240-shutter-counter.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/leica-m240-shutter-counter.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m240-shutter-counter [herramienta M240]

> Modelo：M240 ｜ Tipo：Herramientas y reparación

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver a la página M240](../modelos/M240.md) ｜ [Volver al inicio](../README.md)

En una frase: Lee el contador de disparos de la M240 por USB, solo lectura; primer proyecto específico de M240 archivado aquí.

| Elemento | Detalle |
|---|---|
| Autor | @diogodh |
| Repo original | https://github.com/diogodh/leica-m240-shutter-counter |
| Licencia | MIT |
| Modelos | Leica M (Typ 240) según el autor (variantes por verificar; sin prueba en hardware) |

## Presentación

La M240 no muestra el contador en los menús normales: está tras la interfaz de depuración/servicio. Este script único de Python lee disparos, serie, firmware y contador de armado por USB con comandos PTP de solo lectura. Necesita pyusb/libusb.

## Qué hace / Precaución

- Qué hace: comprobar los disparos de una M240 de segunda mano.
- Precaución: el autor indica que no se ha probado en hardware real; lecturas y compatibilidad sin verificar. Usa --raw para ver los datos en bruto y no te fíes solo del número. Solo se envían comandos de lectura.

## Relacionados

- [M240](../modelos/M240.md)

---

Dale una estrella al repo original para apoyar al autor: https://github.com/diogodh/leica-m240-shutter-counter
