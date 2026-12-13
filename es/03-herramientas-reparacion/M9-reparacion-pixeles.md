<p align="center"><a href="../../03-修复工具/M9亮点坏线简单修复工具.md">🇨🇳 中文</a> | <a href="../../en/03-repair-tools/M9-hot-pixel-repair.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9

> **Aviso del autor (2026-12-12): herramienta en mantenimiento; enlaces y descargas pausados, ficha conservada como registro.**

[Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)

> Esta página detalla el método 1 (tabla fija escrita en la cámara). Para la otra ruta (tabla en tarjeta + firmware mejorado) y la comparación, ver la página general: [Reparación de defectos en cámara: dos métodos](reparacion-defectos-en-camara.md).

Palabras clave: reparación de píxeles calientes, línea defectuosa, tabla de defectos, fotograma oscuro, eeprom, enmascarado en cámara

En una línea: fotografía DNG de fotograma oscuro (dark frame), la
herramienta localiza píxeles calientes y líneas verticales en el navegador
de tu propio ordenador, y genera un paquete que escribe los resultados en
la tabla de defectos de tu propia cámara. **Es una herramienta de
enmascarado en cámara, no de retoque fotográfico.**

| Dato | Detalles |
|---|---|
| Autor | @Dabuliuxiansen (Xiaohongshu) |
| Publicación original | Publicación de Xiaohongshu «徕卡M9系列亮点坏线简易清除工具» (herramienta sencilla de eliminación de píxeles calientes / líneas defectuosas de la Leica M9) 🔴 **（链接暂停，作者维护中）** ; Baidu Netdisk del autor 🔴 **（链接暂停，作者维护中）** |
| Copyright y permiso | El copyright pertenece al autor original; **redistribución aquí aprobada por el autor** (2026-12-11). Descarga: 🔴 **下载暂停（作者维护中）** (31.481 bytes, SHA-256 `7c7b51c5c6c1be4203f227b0b51e2bc85fb51591d490e5a3092c2ed9cb182d8e`); canales originales arriba |
| Tipo | Enmascarado en cámara (escribe la tabla de defectos EEPROM de la cámara) |
| Cómo se ejecuta | HTML de un solo archivo; doble clic para abrirlo en un navegador en Windows / macOS / Linux; se ejecuta totalmente en local |
| Archivos | LeicaM9HotPixelRepair.html (92.060 bytes); archivo comprimido LeicaM9HotPixelRepair.zip (31.481 bytes, contiene el mismo HTML) |
| SHA-256 (medido por el mantenedor el 2026-12-11) | HTML: 79d5fc3c47912993b8c3bd08e11177e2a586b29eb3cb34e16ab938ee393a75d8 ; ZIP: 7c7b51c5c6c1be4203f227b0b51e2bc85fb51591d490e5a3092c2ed9cb182d8e |
| Nivel de riesgo | **Alto**: sobrescribe toda la EEPROM. Debes hacer antes copia de seguridad del eeprom.bin de referencia de tu propia cámara y trabajar con la batería llena; método de vuelta atrás más abajo |

> Comprobación del mantenedor (2026-12-11): este HTML no tiene referencias
> a recursos externos ni código de peticiones de red, en consonancia con lo
> que afirma el autor de que no sube datos y se ejecuta en local. Procesar
> cuatro DNG de unos 36 MB cada uno necesita aproximadamente 1 GB de
> memoria en el pico: hazlo en un ordenador.

## El principio en una línea

El firmware de la M9 tiene un canal de depuración: pon `M9DbgCmd.ini` en la
raíz de la tarjeta SD y la cámara ejecuta sus comandos línea a línea al
encenderse. La herramienta lo usa para exportar/escribir la tabla de
defectos (eeprom.bin, 262.144 bytes); los píxeles calientes se añaden al
segmento A, las líneas verticales se escriben en el segmento D (cada una
con 4 sobrescrituras), y los registros de fábrica se conservan.

## Pasos de uso (resumen de las instrucciones dentro de la herramienta del autor)

Preparación: tapa del objetivo bien puesta, DNG sin comprimir, abertura
F11, ISO 800, cámara bien firme; fotografía fotogramas oscuros de
**2 × 1 segundo + 2 × 8 segundos**, en orden (primero los de 1 segundo,
después los de 8 segundos, mientras el sensor aún está frío). Si el cuerpo
ya está caliente, fotografía dos fotogramas extra de 8 segundos.

1. **Exporta la referencia de tu propia cámara**: descarga `M9DbgCmd.ini`
   desde la herramienta, ponlo en la raíz de la tarjeta SD, inserta la
   tarjeta y enciende; cuando el zumbador toque «Popcorn» el comando se
   habrá ejecutado: espera a que termine la melodía (unos 8 segundos),
   luego 2 segundos más, apaga y retira la tarjeta. El `eeprom.bin`
   adicional que ahora hay en la tarjeta es la referencia; **cópialo a tu
   ordenador inmediatamente: es tu única base para volver atrás.** La tabla
   de defectos de cada cámara es única; nunca uses el bin de otra persona
   como base.
2. **Importa la referencia y los DNG de fotograma oscuro**: en la página de
   la herramienta, importa por turnos el eeprom.bin y los cuatro fotogramas
   oscuros (DNG sin comprimir de la M9, 5216×3472, unos 36 MB cada uno).
3. **Detecta**: haz clic en «开始检测» (Iniciar detección); el
   desplazamiento y la sensibilidad a líneas verticales normalmente no
   necesitan cambios.
4. **Genera el paquete de escritura**: puedes renderizar primero una vista
   previa simulada para ver qué queda tras la escritura; después de
   generarlo, descarga los dos archivos a la raíz de la tarjeta y enciende
   con la batería llena para realizar la escritura. La escritura sobrescribe
   toda la tabla; perder la alimentación a mitad deja un estado a medio
   escribir.
5. **Segunda escritura**: usa como referencia el eeprom.bin del paquete que
   escribiste por última vez en la cámara; no uses uno recién leído de la
   cámara (la tabla leída ya está vacía con el CRC a cero, y perderías lo
   que ya habías reparado).

## Vuelta atrás

Renombra la referencia archivada en el paso 1 a `eeprom.bin`, ponla en la
raíz de la tarjeta, mantén el ini como `ep l 0 0`, y enciende para
restaurar.

## Precauciones conocidas

- El ruido de corriente oscura en una cámara caliente ahoga los píxeles
  calientes débiles; fotografía los fotogramas oscuros con la cámara fría.
- Una sola pasada de interpolación elimina solo alrededor del 80 %; la
  herramienta añade registros extra para los puntos que siguen detectándose
  (hasta 4 veces).
- El autor advierte de que es una versión de prueba: la captura de píxeles
  calientes en la MM monocroma puede marcar puntos incorrectamente por falta
  de muestras; los usuarios de la MM deben tener cuidado.
- Los pasos de esta página son un resumen; lee las instrucciones completas
  dentro de la página de la herramienta antes de operar.


## Puntos clave de la propia herramienta (recopilados el 2026-12-12)

- **La toma decide la detección**: tapa bien cerrada, cámara firme; dos tomas de
  1 s y luego dos de 8 s, antes de que el sensor se caliente. Con el cuerpo
  caliente, dos tomas extra de 8 s (cuatro en total); ese grupo exige al menos 3.
- **Lógica de detección**: por velocidad, luego frío/caliente según el ruido.
  En frío debe aparecer en todas las tomas, y también cuenta un solo fotograma
  por encima de 40 ADU. En caliente se exigen al menos 3 coincidencias.
- **Parámetros**: desplazamientos ox/oy en coordenadas del sensor; sensibilidad
  de línea vertical z (menor = más sensible). Normalmente no se tocan.
- **Comprobaciones**: se valida la estructura de eeprom.bin; un CRC final que
  no coincide solo avisa. Una imagen con cero registros no sirve de base.
- **Generación**: píxeles a la sección A, líneas a la D (4 escrituras cada una),
  registros de fábrica intactos; puntos que persisten reciben otro registro
  (máx. 4), una interpolación solo quita ~80 %. Usa la vista previa simulada.
- **Escritura**: dos archivos en la raíz de la tarjeta, batería llena, encender.
  Sobrescritura completa; un corte deja estado a medias. La melodía Popcorn indica
  ejecución; espera a que acabe (~8 s) más 2 s y apaga.
- **Vuelta atrás**: base archivada como eeprom.bin en la raíz, ini `ep l 0 0`.
- **Solo local**: un HTML, sin red ni instalación ni subidas; ~1 GB de RAM con
  cuatro DNG de 36 MB. No lo abras/guardes con un editor de texto enriquecido.
## Fork personal (en curso, no público)

La herramienta original repara solo píxeles calientes y líneas. Un
fork personal de @junpengxx, inspirado en la investigación de
@Dabuliuxiansen (Xiaohongshu) y construido sobre ella, añade
detección de píxeles oscuros
en campo plano (pared blanca), de modo que se reparan píxeles
calientes, oscuros y líneas, además de un flujo de escritura corregido
(borrar + escribir; omitir el borrado corrompe el archivo de
calibración). Su repositorio es privado por ahora y sigue en
refinamiento, no público y sin descarga todavía; el enlace se añadirá aquí cuando
se haga público.

## Proyectos relacionados

- [FixBadPixels, reparación en posproducción](fixbadpixels.md): Arreglar la cámara o la foto: esta cubre las fotos futuras, aquella las ya hechas
- [leica-bedrock, emulador de la M9](../06-investigacion/leica-bedrock.md): El mismo canal de servicio M9DbgCmd.ini: estúdialo primero en el emulador

## Declaración de copyright

Esta herramienta es obra de su autor, Dabuliuxiansen, y el copyright
pertenece al autor; en la publicación original el autor afirma que es una
herramienta gratuita, basada en información pública de GitHub y construida
con ayuda de herramientas de IA, y no se encontró ninguna licencia de código
abierto explícita. Esta página es una presentación comunitaria; los enlaces
a la publicación original están en la tabla de arriba. Autores que quieran
reclamar, actualizar o retirar su obra, contactad con el mantenedor.
