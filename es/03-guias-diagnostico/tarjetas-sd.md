<p align="center"><a href="../../03-指南与自查/SD卡怎么选.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/sd-cards.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Elegir una tarjeta SD para la familia M9

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: tarjeta SD, SDHC, SDXC, 32GB, SanDisk, las fotos no se guardan

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD).** Las cuatro comparten la misma ranura: SD hasta 2 GB, SDHC hasta 32 GB y SDXC no soportada en ninguna. Diferencias: los números de la sección de compatibilidad y firmware (1.174–1.216) pertenecen solo al firmware compartido por la M9 / M9-P / M-E; la M Monochrom usa otro firmware. La tabla de fotos por tarjeta se estima con los tamaños de archivo de los modelos en color; en la M Monochrom guíate por tus tamaños reales.

**En una línea: compra solo SD o SDHC, máximo 32 GB; no compres SDXC
(64 GB o más): no está soportada y normalmente no la reconocerá.
8–16 GB es el tamaño más
práctico; lleva varias tarjetas.**

## Contexto

La M9 tiene una sola ranura y ninguna copia de seguridad interna, así
que importan tanto la tarjeta que elijas como tus hábitos. Es una
cámara de 2009 y su ranura se detiene en SDHC: SD hasta 2 GB, SDHC
hasta 32 GB. SDXC (64 GB o más) no está soportada oficialmente;
normalmente la cámara no la reconocerá o dará error (informes aislados
en foros de SDXC reformateadas a FAT32 que funcionan, sin verificar).

## Capacidad: cuántas fotos por tarjeta

Tamaños de archivo de la M9 (datos técnicos oficiales): DNG comprimido
unos 18 MB, DNG sin comprimir unos 36 MB, JPEG unos 2–10 MB. Cuentas
aproximadas (el número real varía según la escena):

| Tarjeta | DNG comprimido | DNG sin comprimir |
| --- | --- | --- |
| 4 GB | ~220 | ~110 |
| 8 GB | ~440 | ~220 |
| 16 GB | ~880 | ~440 |
| 32 GB | ~1770 | ~880 |

8 GB o 16 GB es lo que la comunidad usa habitualmente: suficiente para
un día entero sin meter meses de fotos en una tarjeta que se puede
perder. 32 GB también funciona, solo es algo más lenta al formatear y
revisar (experiencia de la comunidad). Las SD viejas de 2 GB son
demasiado pequeñas para fotografiar, pero sirven como tarjeta dedicada
a actualizar el firmware.

## Velocidad: una tarjeta rápida ayuda poco

El cuello de botella es la propia cámara: procesar un DNG lleva unos
segundos, la especificación oficial es de unas 2 fotos/s durante al
menos 8 fotos seguidas (el número real varía según el formato), y que la luz roja de
escritura siga encendida unos segundos es normal. Pruebas ya de 2009
mostraron que una tarjeta más rápida apenas cambia los tiempos de
escritura en la cámara; una tarjeta rápida acelera sobre todo la copia
al ordenador. Por tanto:

- No necesitas tarjetas de gama alta para la M9; una SDHC de marca y
  velocidad media basta.
- Las SDHC nuevas suelen ser UHS-I; en la M9 funcionan a la velocidad
  de la cámara y en general van bien, pero tarjetas concretas aún
  pueden dar problemas (ver la nota histórica). Pruébala antes de una
  sesión importante.
- Señales de tarjeta demasiado lenta o defectuosa: la luz roja sigue
  encendida mucho tras una ráfaga, o revisar fotos va muy lento.
  Descarta antes la edad y los contactos sucios.

## Compatibilidad y versión de firmware

Cuanto más nuevo el firmware, mejor la compatibilidad con tarjetas: la
1.174, la 1.176 y la 1.196 trabajaron todas en ello. Si una tarjeta da
problemas, comprueba primero que el firmware está en la
[1.216](actualizar-firmware.md) antes de culpar a la tarjeta.

Nota histórica: en 2011 Leica no recomendaba explícitamente las
SanDisk Extreme Pro SDHC I UHS-I y Extreme HD Video SDHC I (anomalías
en las pruebas de entonces); a partir de la 1.176 las tarjetas SanDisk
pasaron pruebas de compatibilidad. Las tarjetas viejas o muy rápidas
aún pueden dar problemas individualmente: prueba una antes de una
sesión importante. Era una conclusión sobre las tarjetas de aquella
época; no garantiza que una tarjeta nueva con el mismo nombre hoy sea
buena ni mala.

Este sitio no mantiene una «lista de tarjetas compatibles»: los lotes
y controladores bajo un mismo nombre comercial cambian con el tiempo y
esas listas caducan pronto. Compra SDHC de marca en un vendedor fiable
y pruébala al recibirla.

## Formateo y hábitos diarios

- **Formatea la tarjeta en la cámara**, no en el ordenador. Una
  tarjeta usada en otra cámara debe formatearse en la M9 antes de
  fotografiar.
- Mientras se escribe en la tarjeta (luz roja encendida), no apagues,
  no abras la tapa inferior para sacar la tarjeta ni revises fotos;
  espera a que se apague la luz (experiencia de la comunidad,
  especialmente importante con firmware antiguo).
- Copia y respalda las fotos del día y luego formatea la tarjeta; no
  dejes que una tarjeta acumule meses de fotos.
- Varias tarjetas pequeñas en rotación son más seguras que una grande;
  al viajar, guarda las tarjetas llenas separadas de la cámara.
- Evita borrar fotos una a una en la cámara; selecciona en el ordenador
  y limpia la tarjeta formateando (costumbre de la comunidad).

## Señales de que una tarjeta está fallando

Deja de usar la tarjeta y copia lo que puedas si ves alguna de estas:

- La cámara indica error de tarjeta, dice que está llena sin estarlo, o
  no la reconoce;
- Faltan fotos, están corruptas, con franjas o no se pueden abrir al
  revisar;
- Los tiempos de escritura se alargan de repente, o la luz roja no se
  apaga;
- El ordenador da errores al leer, o la copia falla a mitad;
- El cuerpo de la tarjeta está agrietado, los contactos oxidados o el
  interruptor de protección contra escritura está flojo.

Si los datos importan, escanea primero la tarjeta en modo de solo
lectura con software de recuperación; no escribas nada más en ella ni la
formatees antes. Tras recuperar, retira la tarjeta: no vuelvas a
confiarle nada importante.

## Notas

- Reformatear una SDXC en el ordenador no la hace compatible; no te
  juegues una sesión importante con eso.
- Compra en vendedores fiables: las tarjetas falsificadas con capacidad
  y velocidad falsas son una causa frecuente de «las fotos no se
  guardan».
- La tarjeta para actualizar el firmware también debe cumplir los
  límites anteriores (ver
  [Pasos para actualizar el firmware de la M9 / M Monochrom](actualizar-firmware.md)).

## Errores frecuentes

- «Cuanto más grande, mejor» — la M9 llega hasta 32 GB, y perder una
  tarjeta grande pierde más.
- «Una tarjeta más rápida da ráfagas más rápidas» — el cuello de
  botella es el procesado de la cámara; las tarjetas rápidas ayudan
  sobre todo al copiar al ordenador.
- «Formatear en el ordenador es más rápido» — lo es, pero los detalles
  del sistema de archivos pueden no coincidir con lo que la cámara
  espera; formatea en la cámara.
- «Las SanDisk nunca funcionan en la M9» — fue una nota de 2011 sobre
  dos modelos concretos; después vinieron las pruebas de compatibilidad
  de la 1.176. Prueba la tarjeta nueva al recibirla.

## Fuentes

- Datos técnicos oficiales de la M9 (límites de la ranura, tamaños de
  archivo, disparo continuo): PDF de Leica
  https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf
  y vía Leica Wiki:
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&diff=cur&oldid=6992
- Notas de firmware 1.174 / 1.176 / 1.196 (compatibilidad SD, nota
  SanDisk): la misma entrada M9 de Leica Wiki; la 1.196 también en
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- Prueba de velocidad de tarjetas SD de 2009 (el cuello de botella de
  la M9 es el procesado):
  https://www.kenrockwell.com/tech/sd-speed-test-2009-10.htm
- Resumen de especificaciones de la M9 (tamaños de archivo, límites
  de la ranura):
  https://www.capstan.at/Photography/R_Leicam9.html
- Manual de la M Monochrom, datos técnicos (SD hasta 2 GB, SDHC hasta 32 GB): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0166
