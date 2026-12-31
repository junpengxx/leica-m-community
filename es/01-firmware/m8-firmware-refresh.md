<p align="center"><a href="../../01-固件/m8-firmware-refresh.md">🇨🇳 中文</a> | <a href="../../en/01-firmware/m8-firmware-refresh.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# m8-firmware-refresh [Firmware M8]

> Modelo：M8 ｜ Tipo：Firmware ｜ Etiquetas：comunitario

[Volver a la lista de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En resumen: Combina los dos proyectos de firmware M8 anteriores en una sola actualización y añade atajos con las flechas: ISO, desplazamiento de balance de blancos y cambio de aspecto JPG A/B.**

| Dato | Detalle |
|---|---|
| Autor | @WarsawYing |
| Repositorio original | [WarsawYing/m8-firmware-refresh](https://github.com/WarsawYing/m8-firmware-refresh) |
| Licencia | No se indica en el repositorio original (el código anterior que integra es MIT; ver Credits allí) |
| Cámara | Leica M8, firmware 2.014 (descrita como la M8 original; el soporte de la M8.2 no se indica en el repositorio original) |
| Versión | 1.4.1 Standard (publicada el 2026-12-23; comprobado el 2026-12-31) |

## Introducción en lenguaje sencillo

Es un parche integrado publicado en diciembre de 2026 (ver1 al comprobarlo el 2026-12-11), con documentación en chino e inglés. Junta el DNG de 14 bits de gasdevmco (un archivo RAW que registra muchos más pasos tonales) y las estadísticas de cámara con los aspectos de película Kodachrome 64 / Portra 160 de lukebaze en un solo archivo de actualización, y rediseña los controles de disparo: el ISO y el balance de blancos vivían en menús; ahora los manejan directamente las flechas y el dial trasero.

La novedad más práctica es el cambio de aspecto A/B: asigna un aspecto JPG a la posición A y otro a la B (B empieza en blanco y negro) y pulsa la flecha derecha disparando para alternar: color en A, blanco y negro en B, misma escena, una pulsación, sin menús. El balance de blancos también se puede desplazar: azul–ámbar y verde–magenta, cuatro pasos en cada sentido, en la práctica un desplazamiento fijo sobre el balance automático, útil contra las dominantes de la M8.

Límites funcionales: para quien ya decidió flashear 14 bits más aspectos de película y lo quiere todo en un paquete con controles más rápidos. A cambio, la compilación es más laboriosa (abajo) y el proyecto es muy nuevo: el alcance de las pruebas en cámara no se indica en el repositorio original.

## Qué hace

- Las flechas ARRIBA / ABAJO suben o bajan el ISO un paso al instante.
- El dial trasero ajusta la compensación de exposición (la primera pulsación abre la página, luego ⅓ EV por clic).
- IZQUIERDA abre el menú de balance de blancos; DERECHA desde la lista abre el desplazamiento en dos ejes (azul–ámbar, verde–magenta, cuatro pasos desde el centro en cada sentido); SET centra ambos ejes.
- DERECHA alterna entre los aspectos JPG A y B; INFO explora los aspectos de la tarjeta SD y los asigna a A o B; DERECHA allí abre las estadísticas de la cámara.
- Aspectos integrados: Adobe RGB = Kodachrome 64, ECI RGB = Portra 160, sRGB con saturación baja = blanco y negro.
- JPG fine+RAW guarda un JPG junto a un archivo RAW de 14 bits (.RAW) en cada disparo.

Nota: los atajos de flechas funcionan con la cámara despierta y la pantalla trasera apagada; el cambio A/B y el desplazamiento de balance necesitan sRGB / saturación estándar; los aspectos elegidos y los valores de desplazamiento duran solo hasta apagar.

## Cómo usarlo y precauciones

Necesitas: una M8 con firmware 2.014, tu propio archivo oficial 2.014 `m8-2_014.upd` (no se incluye firmware de Leica) y un Mac. La compilación es más laboriosa que en los otros proyectos: descarga y extrae el ZIP de código ver1 y, en un terminal, crea un entorno virtual de Python 3.12, instala las dependencias y ten disponibles las herramientas de línea de comandos de Xcode y un enlazador `ld.lld` capaz de ELF (el repositorio da los comandos completos de macOS para copiar; prepárate para teclear en un terminal. Compilar en Windows o Linux no se describe en el repositorio original). La compilación verifica tu archivo oficial y produce la actualización más una carpeta PROFILES de aspectos; copia ambas a la raíz de la tarjeta SD y sigue el procedimiento normal de actualización de Leica.

Riesgo de flasheo y vuelta atrás (importante):

- Un proyecto nuevo (ver1, diciembre de 2026, comprobado el 2026-12-11); cuánto se ha probado en cámaras no se indica en el repositorio original. Flashea bajo tu propio riesgo.
- El repositorio original no describe un procedimiento de vuelta atrás. Lo prudente es lo mismo que en los otros proyectos: antes de flashear, prepara una tarjeta aparte solo con el `m8-2_014.upd` original para poder volver al firmware de fábrica; flashea con la batería llena y no toques el interruptor, la batería ni la tarjeta mientras corre.
- La actualización generada tiene una suma SHA-256 publicada: compárala antes de flashear para asegurarte de que el archivo está intacto y es el correcto.

## Proyectos relacionados

- [leica-m8-firmware, parche DNG de 14 bits](leica-m8-firmware.md): El parche de origen: fuente del DNG de 14 bits y más
- [LeicaM8-mod, aspecto de película](leicam8-mod.md): El aspecto de película de origen tras los aspectos A/B del parche combinado

## Apoya al autor

Si te resulta útil, dale una estrella al repositorio original: [WarsawYing/m8-firmware-refresh](https://github.com/WarsawYing/m8-firmware-refresh) (y a los autores anteriores @gasdevmco y @lukebaze)
