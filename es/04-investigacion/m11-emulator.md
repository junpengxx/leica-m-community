<p align="center"><a href="../../04-研究与逆向/m11-emulator.md">🇨🇳 中文</a> | <a href="../../en/04-research/m11-emulator.md">🇬🇧 English</a> | 🇪🇸 Español</a></p>

# m11-emulator [investigación M11]

> Modelo: M11 ｜ Tipo: Investigación e ingeniería inversa

[Volver a la lista de investigación](../todos-los-proyectos.md) ｜ [Volver al inicio](../README.md)

En una frase: Emulador de investigación del firmware de la Leica M11: arranca el firmware propio de la cámara en tu ordenador, o juega con una M11 simulada con ayudas de enfoque y aspectos de película sin ningún firmware.

| Elemento | Detalles |
|---|---|
| Autor | @YutingXu |
| Repositorio | https://github.com/YutingXu/m11-emulator |
| Licencia | Solo GPL-2.0; lector de archivos de firmware basado en m11-firmware-notes de @matnetik |
| Modelos | Simula la Leica M11; un archivo de firmware aportado por ti solo se admite en la versión 2.6.4 (`LEICA_M11_2.6.4.FW`); no incluye firmware de Leica |
| Versión | Primera publicación el 2026-12-22 (comprobado el 2026-12-31) |

## Introducción

Sin firmware, el navegador muestra una M11 simulada con anillo de enfoque, focus peaking y lupa, aspectos de película, y captura PNG y DNG. Si aportas tu propio archivo de actualización M11 2.6.4, el emulador arranca el sistema operativo de la cámara y dibuja sus pantallas sobre la vista simulada; puedes seguir el registro del firmware, enviar comandos de depuración y ejecutar tu código Python cuando el firmware llegue a una dirección. Necesita Python 3.9+ en macOS o Linux, idealmente con compilador C para una imagen mayor y más rápida.

## Qué hace / Notas

- Qué hace: arranca el inicio, las tareas y la pantalla del firmware; desempaqueta componentes, lista direcciones de hardware y modos del sensor, exporta recetas de película; 13 ejemplos incluyen una actualización simulada por SD y menús personalizados en pantalla.
- Qué no hace: nunca se conecta a una cámara ni puede modificar archivos de firmware; los menús principales muestran plantillas vacías, la parte Linux del firmware no se inicia, los datos de calibración no están en los archivos de actualización y se usan valores por defecto, y los tiempos difieren de una cámara real. Los resultados no muestran cómo se comporta una M11 real.
- Licencia: GPL-2.0; nunca adjuntes firmware, ni nada extraído de él, a un issue (según el repositorio original).

## Proyectos relacionados

- [m11-firmware-notes](m11-firmware-notes.md): ingeniería inversa del contenedor y las tablas de color del firmware M11, base del lector de este proyecto
- [leica-bedrock](leica-bedrock.md): el simulador de la M9, proyecto hermano con la misma idea

---

Dale una estrella al repositorio original para apoyar al autor: https://github.com/YutingXu/m11-emulator
