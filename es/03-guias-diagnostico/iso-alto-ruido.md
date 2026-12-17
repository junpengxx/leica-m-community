<p align="center"><a href="../../03-指南与自查/高ISO噪点与可用范围.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/high-iso-noise.md">🇬🇧 English</a> | 🇪🇸 Español</p>

> **Esta página se ha fusionado en [Exposición y medición](exposicion-medicion.md) y ya no se actualiza.** Para los rasgos ISO/DNG propios de la M9, ver «Rango ISO utilizable y rasgos del DNG» allí.

# M9: ruido a ISO alto y rango utilizable

> Modelo： M9 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: ISO, ruido, bandas, límite utilizable, forzar subexposición

**En resumen: El ISO de la M9 va de 160 a 2500 (más un 80 forzado). Consenso aproximado de la comunidad: limpio hasta 640, ruido visible desde 800, 1250–1600 utilizable según la escena, 2500 solo para emergencias o blanco y negro.**

## Antecedentes

La sensibilidad es ISO 160–2500 en pasos de 1/3, manual o automática (con techo ajustable); también hay ISO 80 forzado, con menos margen en altas luces, pensado para aperturas grandes con mucha luz. Es un CCD de 2009: el ISO alto es su punto débil claro frente al CMOS moderno; ajusta expectativas antes de comprar.

## Por pasos de ISO (experiencia de la comunidad)

**ISO 160–320**: lo más limpio, mejor color y detalle; la opción diaria.

**ISO 640**: sigue limpio; el techo que muchos dejan puesto.

**ISO 800**: el ruido se hace visible, primero el de color en sombras; utilizable con exposición exacta.

**ISO 1250–1600**: ruido y pérdida de color evidentes; utilizable tras reducir ruido según la escena. Unos paran en 800 y otros usan 1600: depende del tamaño de salida y la tolerancia.

**ISO 2500**: mucho ruido de color y bandas; la mayoría lo considera de emergencia. Pasar a blanco y negro ayuda mucho.

## Ruido y bandas

El ruido a ISO alto es sobre todo de color: reduce primero el ruido de color en postproducción y luego el de luminancia, sin aplastar el detalle con un solo deslizador.

Levantar sombras con fuerza puede revelar bandas (banding): rayas regulares horizontales o verticales. Pruebas en foros sugieren que revisar mientras se escribe en la tarjeta, ciertas tarjetas SD y el voltaje de la batería pueden empeorarlo; disparar de uno en uno y dejar terminar la escritura ayuda (experiencia de la comunidad, no conclusión oficial).

Las exposiciones de 2 segundos o más activan sustracción automática de fotograma oscuro, duplicando la espera. Es normal.

## Forzar la subexposición: posible, no rutina

Algunas pruebas sugieren que por encima de ISO 640 la M9 es casi «sin ISO»: con la misma apertura/velocidad, subexponer a ISO bajo y forzar después se parece a disparar a ISO alto, protegiendo mejor las altas luces. Costes: revisión casi negra, histograma inútil y más bandas/dominantes al forzar 3–4 pasos (experiencia de la comunidad).

Enfoque seguro: expón bien primero (abre apertura, baja la velocidad hasta tu límite a pulso) y sube el ISO a 800–1250 si hace falta; subexponer a propósito ~1 paso solo para proteger altas luces o en emergencias.

En cualquier caso manda la luz: menos luz de apertura y velocidad es más ruido. El número ISO no crea luz.

## Ajustes prácticos

Techo de ISO automático en 640 u 800 con velocidad mínima según focal (p. ej. 1/60 para 35 mm) es la configuración diaria habitual (experiencia de la comunidad).

Con poca luz, abre la apertura y aprovecha velocidades lentas a pulso del telémetro (sin golpe de espejo) antes de subir el ISO.

Reduce el ruido de color antes de exportar; el blanco y negro es el rescate habitual para ISO 1600–2500.

## Notas

- Cada cuerpo, la temperatura y la versión del software cambian el resultado; los pasos anteriores son consenso aproximado, no cifras oficiales.
- Bandas que aparecen siempre a ISO bajo con exposición normal no son rasgo del ISO alto: ver [errores comunes](errores-comunes.md) y la página de píxeles calientes.

## Errores frecuentes

- Esperar ISO 6400 limpio como una cámara moderna: la M9 llega a 2500.
- Subexponer 3 pasos por rutina y forzar: revisión negra y riesgo de bandas.
- Cerrar el diafragma a ISO alto hasta que la velocidad trepida: ruido más borrosidad.

## Fuentes

- [Datos técnicos Leica M9/M9-P (PDF oficial, rango ISO)](https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf)
- [Foro GetDPI: M9 ISO 800 frente a 640, forzar](https://www.getdpi.com/forum/index.php?threads/leica-m9-iso-800-vs-640.42690/)
- [Jim Kasson: pruebas de subexposición progresiva M9](https://blog.kasson.com/the-last-word/leica-m9-progressive-underexposure-examples/)
- [L-Camera-Forum: pruebas de bandas y ruido M9](https://www.l-camera-forum.com/topic/188757-m9-banding-and-noise-issues-are-gone/page/5/)
