<p align="center"><a href="../../02-工具与修复/leica-m10-shutter-counter.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/leica-m10-shutter-counter.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m10-shutter-counter [herramienta M10]

> Modelo：M10 ｜ Tipo：Herramientas y reparación

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver a la página M10](../modelos/M10.md) ｜ [Volver al inicio](../README.md)

En una frase: Lee el contador de disparos de la M10 por Wi-Fi: la M10 no tiene puerto USB de datos y esta es la vía abierta.

| Elemento | Detalle |
|---|---|
| Autor | @diogodh |
| Repo original | https://github.com/diogodh/leica-m10-shutter-counter |
| Licencia | MIT |
| Modelos | Leica M10 con Wi-Fi (aplicabilidad a variantes por verificar) |

## Presentación

Un único script de Python lee disparos, número de serie, firmware y batería por Wi-Fi (PTP/IP, el mismo protocolo de las apps Leica), solo lectura y sin paquetes extra. Activa la WLAN de Leica FOTOS en la cámara, únete a su red desde el ordenador y cierra antes Leica FOTOS en el móvil: la cámara acepta un solo cliente.

## Qué hace / Precaución

- Qué hace: comprobar los disparos de una M10 de segunda mano sin pasar por el servicio técnico.
- Precaución: el contador no incluye las acciones de obturador en Live View, así que el total real es mayor; úsalo como indicador de uso.

## Relacionados

- [M10](../modelos/M10.md)

---

Dale una estrella al repo original para apoyar al autor: https://github.com/diogodh/leica-m10-shutter-counter
