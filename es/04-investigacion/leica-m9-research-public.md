<p align="center"><a href="../../04-研究与逆向/leica-m9-research-public.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m9-research-public.md">🇬🇧 English</a> | 🇪🇸 Español</a>

# leica-m9-research-public [Investigación M9]

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

En una frase: Notas de investigación sobre el interior de la M9/M9-P 1.216: publica solo resultados de investigación y herramientas sin conexión, sin firmware ni desensamblado.

| Elemento | Detalles |
|---|---|
| Autor | @saramhs5-art |
| Repositorio original | https://github.com/saramhs5-art/leica-m9-research-public |
| Licencia | No indicada en el repositorio original |
| Cámaras | Leica M9 / M9-P (firmware 1.216) |

## Explicado en sencillo

Son las notas que el autor publicó tras investigar cómo funciona la M9 por dentro. Los temas incluyen: USB/PTP (cómo se comunica la cámara con un ordenador por cable USB; PTP es el protocolo estándar para transferir fotos y controlar una cámara), inicialización de servicio (cómo se preparan las funciones de servicio al encender), almacenamiento y FIS/NOR (dónde se guardan los datos dentro del cuerpo y cómo se accede a ellos; NOR es un tipo de chip de memoria flash y FIS es una interfaz relacionada) e interfaces residentes (interfaces que permanecen en la cámara para que otros programas las llamen).

El autor marca un límite claro: esta edición publica solo sus propios resultados de investigación y herramientas originales sin conexión (herramientas que se ejecutan en tu ordenador, sin red). No contiene firmware de Leica, ni desensamblado (material que traduce un programa de vuelta a código legible), ni volcados de datos en bruto.

Para quién es: para desarrolladores que investiguen la reparación de la M9, su control por USB o su interior. Para fotografiar a diario no hace falta, y leerlo requiere base de programación y hardware; si solo quieres hacerte una idea de cuánto entiende la comunidad del interior de la M9, basta la tabla de resultados del README original.

Cómo empezar: lee «Findings at a glance» en el README original y las notas de `docs/`; las herramientas están en `scripts/` y se ejecutan con Python 3.10+ usando solo la biblioteca estándar. La foto de la investigación es del 2026-11-18 (según el repositorio original).

## Qué puede hacer / precauciones

- Qué puede hacer: las herramientas sin conexión pueden comprobar la identidad y el resumen estructural de un archivo de imagen local y recorrer un grafo anotado a mano; las herramientas nunca copian tu archivo al proyecto.
- Qué no puede hacer: ninguna herramienta escribe una imagen de firmware, se conecta a una cámara o descarga nada, y ninguna emula una cámara (según el repositorio original). Así que no es una herramienta de flasheo ni software de reparación, y no hay ninguna situación en la que un usuario normal necesite ejecutarla.
- Precauciones: las notas marcan explícitamente varios puntos como todavía inciertos (por ejemplo, el estado real y los tiempos de algunos resultados en hardware real no están confirmados). Ten cuidado antes de aplicar estos resultados a una cámara real: no trates unas notas de investigación como un manual de servicio verificado.

## Proyectos relacionados

- [leica-bedrock, emulador de la M9](leica-bedrock.md): Verifica con seguridad los hallazgos sobre la interfaz de servicio en el emulador
- [leica-m9-firmware, ingeniería inversa completa](leica-m9-firmware.md): El despiece del firmware: la otra cara de la investigación del interior

---

Ve al repositorio original y dale una estrella para apoyar al autor: https://github.com/saramhs5-art/leica-m9-research-public
