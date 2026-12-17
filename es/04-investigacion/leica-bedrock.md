<p align="center"><a href="../../04-研究与逆向/leica-bedrock.md">🇨🇳 中文</a> | <a href="../../en/04-research/leica-bedrock.md">🇬🇧 English</a> | 🇪🇸 Español</a>

# leica-bedrock [Investigación M9] ⭐

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

En una frase: ⭐ Un emulador de la M9: ejecuta el firmware original 1.216 del procesador principal en un ordenador, como una M9 virtual que no se puede romper, para investigación de reparación y conservación.

| Elemento | Detalles |
|---|---|
| Autor | @DujDDx |
| Repositorio original | https://github.com/DujDDx/leica-bedrock |
| Licencia | PolyForm Noncommercial 1.0.0 (solo uso no comercial; la parte de `patches/` es GPL-3.0+) |
| Cámaras | Emula el procesador principal de la Leica M9 (BF547) con el firmware original 1.216; M9-P, M-E, M Monochrom y otras versiones de firmware no están soportadas (según el repositorio original) |

## Explicado en sencillo

Con el tiempo, el sensor CCD de una M9 desarrolla píxeles defectuosos. Antes, el software de servicio de Leica los remapeaba (decía a la cámara que evitara los píxeles malos); según el autor, ese software de servicio ya no está disponible. Este proyecto busca reconstruir ese conocimiento de reparación en abierto.

La idea es construir primero una «M9 virtual»: ejecutar el firmware original 1.216 (el programa del procesador principal de la cámara) en un ordenador, con pantalla, botones MENU/SET/INFO/PLAY/ISO, tarjeta SD virtual y puerto USB. Las ideas de reparación se prueban primero en la cámara virtual, donde un error no puede dañar una de verdad.

Para quién es: para quien investigue la reparación y conservación de la M9. Para fotografiar a diario no hace falta. Ejecutarlo requiere cierta soltura con el ordenador (está probado en Linux, ver abajo): no hace falta escribir código, pero sí seguir instrucciones en una terminal y compilar herramientas. Si solo quieres seguir el avance, basta leer el README del repositorio original (en inglés y chino).

Cómo empezar: sigue el Quick start del README original: instala los requisitos, ejecuta el script que compila las herramientas GNU (alrededor de 1 GB), aporta tu propio archivo de firmware original 1.216 en `firmware/` (el proyecto no contiene firmware de Leica; el SHA-256 del archivo necesario coincide con este archivo), comprueba con `python3 -m bedrock check` y arranca con `python3 -m bedrock serve`, abre la página local en el navegador y pulsa MENU. El proyecto se creó el 2026-12-10 y es todavía muy nuevo.

## Qué puede hacer / precauciones

- Qué puede hacer: arranca el firmware completo del procesador principal; funcionan la pantalla, los botones principales y el dial; la tarjeta SD virtual (32 MB) puede ser leída y escrita por el firmware; están disponibles la salida de depuración y los comandos de depuración del firmware; el USB (PTP) se comunica con programas del ordenador; el fallo de alimentación durante escrituras se simula de forma simplificada.
- Qué no puede hacer: hacer o mostrar fotos no está simulado (procesadores de imagen, FPGA y sensor no están simulados), así que no hay fotos que transferir; batería, objetivo, obturador y otros valores del cuerpo son siempre cero, así que lo que la pantalla diga de ellos no significa nada. Está probado en Ubuntu 22.04 (x86-64) con Python 3.10; otros sistemas Linux deberían funcionar, Windows y macOS no se han probado (según el repositorio original).
- ⚠️ El aviso más importante: nunca metas en una cámara real una tarjeta SD con un `M9DbgCmd.ini` de tus experimentos. El firmware real contiene el mismo código y ejecutará los comandos de depuración de ese archivo al encender, sin preguntar; algunos comandos borran o sobrescriben datos de calibración que solo existen en esa cámara, y una vez borrados no se pueden recuperar. El emulador en sí nunca se conecta a una cámara ni puede crear archivos de firmware: el riesgo está solo en llevar archivos de experimento a una cámara real.
- Nota de licencia: solo uso no comercial; no puede usarse para vender software, ni en un servicio de reparación de pago o un producto (según el repositorio original).

## Proyectos relacionados

- [leica-m9-firmware, ingeniería inversa completa](leica-m9-firmware.md): El despiece del firmware: entiende el programa que corre en el emulador
- [Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](../02-herramientas-reparacion/M9-reparacion-pixeles.md): El mismo canal de servicio M9DbgCmd.ini: escribe la tabla de píxeles defectuosos en una cámara real
- [leica-m9-research-public, interior de la cámara](leica-m9-research-public.md): Investigación del interior y la interfaz de servicio: conocimiento de reparación complementario

---

Ve al repositorio original y dale una estrella para apoyar al autor: https://github.com/DujDDx/leica-bedrock
