<p align="center"><a href="../../04-研究与逆向/leica-m10-toolkit.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m10-toolkit.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# leica-m10-toolkit [investigación M10]

> Modelo：M10 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver a la página M10](../modelos/M10.md) | [Volver al inicio](../README.md)

En una línea: kit de análisis de firmware Leica M10 de solo lectura — inspección offline de paquetes, cálculo de recorte XPan y recetas ASC/WB. Sin escritor de firmware, sin flasheo.

| Elemento | Detalle |
|---|---|
| Autor | @Issue421 |
| Repositorio | https://github.com/Issue421/leica-m10-toolkit |
| Licencia | MIT |
| Modelos | Leica M10 (modelo estándar; M10-P / M10-R / M10 Monochrom sin verificación indicada por el autor — por verificar) |

## Presentación

Kit de código abierto construido en torno a la M10 estándar del propio autor. Cuatro funciones ya corren en esa cámara: formato XPan, filtros ASC, filtros de película y pantalla táctil de la M10. El autor aclara que aún no son una receta pública: cada una depende de la calibración, los recursos de fábrica y la versión de firmware de esa unidad. El repositorio existe para invitar a llevarlas de «funciona en mi cámara» a «funciona en cualquier M10», con cada hueco reclamable por separado.

Todo el repositorio analiza, verifica y recalcula offline archivos que ya posees: códec de paquetes de firmware con inspección/diff de solo lectura, verificación independiente del paquete completo, cálculo de recorte XPan y evaluación de recetas ASC y de balance de blancos. Documentación en chino e inglés, con inicio rápido de cinco minutos y página de estado y límites; no hace falta la cámara.

## Qué puede y qué no puede hacer

- Puede: comprobar la estructura e identidad de un paquete de firmware oficial descargado por ti; probar la cadena de herramientas con muestras sintéticas; asumir tareas concretas sin cámara desde la documentación.
- No puede: no hay escritor de firmware, ni ruta de flasheo, ni forma de generar un paquete instalable; nunca toca tu cámara. Los archivos de firmware se obtienen del sitio de Leica; el repositorio no redistribuye firmware de Leica.
- Nota: las cuatro funciones hoy solo se sostienen en la cámara personal del autor, con calibración y recursos por unidad. No deben tratarse como receta aplicable directamente a cualquier M10; el autor documenta los riesgos de modificación/flasheo en el repositorio original.

## Proyectos relacionados

- [leica-m9-firmware](leica-m9-firmware.md): despiece completo del firmware M9, contrapunto metodológico útil
- [Página M10](../modelos/M10.md): todo lo archivado para la familia M10

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/Issue421/leica-m10-toolkit
