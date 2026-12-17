<p align="center"><a href="../../04-研究与逆向/leica-m9-firmware.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-m9-firmware.md">🇬🇧 English</a> | 🇪🇸 Español</a>

# leica-m9-firmware [Investigación M9] ⭐

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

En una frase: ⭐ El despiece más completo del firmware de la M9 hasta ahora: abrir el archivo de firmware original para ver qué hay dentro, cómo se calcula el color y cómo se reconocen los objetivos.

| Elemento | Detalles |
|---|---|
| Autor | @jacobjuul |
| Repositorio original | https://github.com/jacobjuul/leica-m9-firmware |
| Licencia | MIT (código y documentación; los archivos de firmware son de Leica y no se redistribuyen allí) |
| Cámaras | Leica M9 / M9-P (estudia los archivos de firmware originales, p. ej. 1.216) |

## Explicado en sencillo

Imagina el firmware de la M9 como el cerebro de la cámara: normalmente solo se puede instalar como un paquete entero y no se ve el interior. Este proyecto desempaqueta ese paquete en un ordenador y cataloga cada pieza.

Algunos términos en palabras llanas: PWAD es el formato de empaquetado del firmware (como un archivo grande que contiene otros más pequeños); XOR es una forma sencilla de cifrado (mezcla el contenido para que no se pueda leer hasta deshacerlo, aquí con una tabla de 1021 bytes); CRC-32 es una comprobación de integridad del archivo (como un precinto: si el archivo se modificó o se dañó, se nota).

Aclaró lo siguiente: el paquete tiene 43 secciones, 20 matrices de color y curvas tonales (que deciden el color y el brillo de los JPG directos de la M9), una tabla de detección de 58 objetivos (la cámara reconoce los objetivos por su código de 6 bits) y consolas de servicio en los dos procesadores (73 comandos en el procesador principal, 25 en el controlador del cuerpo). También incluye una implementación de revelado de referencia: revelar un DNG de la M9 en un ordenador con los datos de color extraídos da resultados muy cercanos a los JPG de la propia cámara (error de alrededor del 1,1 %), lo que demuestra que los datos de color se leyeron bien.

Para quién es: para quien quiera entender cómo funciona el color de la M9, o haga investigación de recreación de color o de reparación. Para fotografiar a diario no hace falta ni hay que instalar nada; si tienes curiosidad, basta leer los documentos del repositorio original, sin necesidad de saber programar. Ejecutar sus herramientas sí requiere usar la línea de comandos de Python en un ordenador.

Cómo empezar: lee el README del repositorio original y después `docs/TEARDOWN.md` (la referencia completa); las herramientas están en `tools/`, con su uso explicado en el README.

## Qué puede hacer / precauciones

- Qué puede hacer: mostrar la estructura del paquete de firmware (`info`), comprobar si un archivo está dañado (`verify`), desempaquetar las 43 secciones (`unpack`), sustituir una sección y volver a empaquetar (`replace`), además de pequeñas herramientas para ver la tabla de objetivos y las matrices y curvas de color.
- ⚠️ Riesgo: la M9 no tiene un modo de recuperación documentado (si una actualización sale mal no hay vía oficial de vuelta) y el paquete solo lleva comprobación CRC, sin firma, así que la cámara podría aceptar un archivo modificado: flashear firmware modificado puede dejar la cámara inutilizable (que no arranque). El autor lo dice claro: nada de esto debe flashearse en una cámara, y el proyecto en sí no ha flasheado ninguna.
- Las consolas de servicio contienen comandos peligrosos: algunos borran los datos de calibración de la EEPROM (tiempos del obturador, referencia de medición, alineación del visor: únicos en cada cámara e irrecuperables desde el firmware) y otros escriben en la memoria flash. No pruebes estos comandos en una cámara real.

## Proyectos relacionados

- [leica-bedrock, emulador de la M9](leica-bedrock.md): Tras despiezar el firmware, verifica lo entendido en el emulador
- [Leica-M-FilmLab, firmware con aspecto de película](../01-firmware/Leica-M-FilmLab.md): La base teórica del firmware con aspecto de película: dónde están las matrices y curvas de color y cómo cambiarlas
- [LeicaHacks, desempaquetado de firmware](leicahacks.md): El kit anterior para desempaquetar firmware: una puerta de entrada al despiece

---

Ve al repositorio original y dale una estrella para apoyar al autor: https://github.com/jacobjuul/leica-m9-firmware
