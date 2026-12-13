<p align="center"><a href="../../03-修复工具/M9亮点坏线简单修复工具.md">🇨🇳 中文</a> | <a href="../../en/03-repair-tools/M9-hot-pixel-repair.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9

> **Aviso del autor (2026-12-12): herramienta en mantenimiento; enlaces y descargas pausados, ficha conservada como registro.**

[Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)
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

## Dos formas de reparar defectos en cámara, comparadas

El CCD de la M9 trae de fábrica una tabla de defectos guardada en el archivo
de calibración de la placa del sensor; al fotografiar, el firmware sustituye
cada píxel registrado por un valor calculado de los vecinos del mismo color.
Con la edad aparecen defectos nuevos (píxeles calientes, píxeles oscuros,
líneas defectuosas) y la tabla de fábrica no se actualiza sola: hay que
añadir los nuevos. La comunidad tiene hoy dos rutas. Ambas reparan la misma
clase de defectos fijos con la misma interpolación de fábrica entre vecinos
del mismo color; difieren en dónde se detecta, dónde vive la tabla, qué se
puede reparar y dónde está el riesgo.

### Método 1: escribir una tabla fija en la cámara (la ruta de esta herramienta)

Detección en ordenador: fotogramas oscuros para píxeles calientes y líneas
verticales, campo plano para píxeles oscuros, con criterio de coincidencia
entre fotogramas. Los registros nuevos se escriben en la tabla BLEMISH del
archivo de calibración de la placa del sensor (segmento A para puntos
sueltos, D para líneas verticales; límite de 65.536 bytes, unos 16.300
registros), conservando los de fábrica y reconstruyendo todo el archivo con
CRC nuevo. Las coordenadas son absolutas del sensor; las del DNG se
convierten con un desplazamiento de x +26, y +22. Una pasada de
interpolación solo elimina alrededor del 80 % (residuo de ~19,5 %);
escribir la misma coordenada varias veces hace que la cámara interpole
repetidamente, con el residuo cayendo por potencias y sin pasarse nunca a
un punto de color contrario. La edición comunitaria escribe como máximo 2
registros nuevos por punto y ronda, y termina en dos rondas. Una vez
escrita, funciona con el firmware de fábrica y cualquier tarjeta SD.

**Riesgo clave**: la placa del sensor es SPI Flash y el comando de escritura
`ep l` solo programa páginas, no borra; antes de escribir hay que borrar
todo el chip con `ep e`. Escribir sin borrar convierte los datos internos en
el AND bit a bit de los datos viejos y los nuevos: el archivo se corrompe,
los Hardware ID muestran 0 y las actualizaciones de firmware fallan
(probado por desensamblado del firmware, con comparación byte a byte). El
ini de la herramienta original carecía del comando de borrado; la edición
comunitaria lo corrige, y la vuelta atrás también exige borrar primero. Un
corte de alimentación durante la escritura se recupera con la copia de la
base, siempre que la base original siga existiendo: guárdala en varios
sitios y para siempre.

Medido en una M9 calibrada en 2010: 3.481 píxeles calientes, 485 píxeles
oscuros, 1 línea vertical; el segmento A pasó de 773 registros de fábrica a
8.705.

### Método 2: tabla de defectos en la tarjeta + firmware mejorado

Otra ruta viable es modificar el firmware: instalar un firmware mejorado con
parches sobre el de fábrica, añadiendo una opción de enmascarado de defectos
en el menú. Así funciona:

1. **Detección en cámara**: fotografía 3 DNG desenfocados de una pared blanca
   o cielo nublado y elige la detección en el menú; la cámara lee los 3 DNG
   más recientes, compara cada píxel con sus 8 vecinos del mismo color y lo
   declara defecto si supera el umbral de brillo/oscuridad en al menos 2 de
   los 3 fotogramas. Resultado en unos 10 segundos.
2. **Tabla en la tarjeta**: el resultado se escribe en un archivo de tabla de
   defectos en la raíz de la tarjeta SD (coordenadas del sensor, misma
   conversión DNG +26/+22), con límite de 4.096 puntos, solo puntos sueltos
   y sin formato para líneas defectuosas. Repetir la detección fusiona con la
   tabla anterior; borrar el archivo desactiva el enmascarado, y cambiar de
   tarjeta exige copiar el archivo o volver a detectar.
3. **Carga y reparación**: en cada encendido o inserción de tarjeta, el
   firmware carga la tabla en memoria (puede alojarse en un hueco de datos
   que el firmware de fábrica no usa); al fotografiar, la rutina de
   reparación de fábrica hace una segunda pasada tras la tabla de fábrica
   para reparar los puntos del usuario, en DNG y JPEG. La tabla de fábrica
   y toda la calibración quedan intactas byte a byte.
4. **Reparación de píxeles calientes en cada foto**: el firmware de fábrica
   contiene una búsqueda de píxeles calientes (Blinker) diseñada solo para
   fotogramas oscuros de larga exposición; el firmware mejorado puede
   cambiar su condición para que corra en cada foto, sustituyendo cualquier
   píxel suelto aproximadamente el doble de brillante que sus 8 vecinos del
   mismo color por su media. Así repara al momento píxeles calientes
   transitorios (fallos por calor, puntos de un solo fotograma por rayos
   cósmicos), pero no distingue un defecto de un brillo real de un píxel:
   estrellas y reflejos lejanos pueden borrarse como falsos positivos (más
   riesgo en la M9, sin filtro paso bajo), así que actívalo según la escena.

Ventajas: calibración intacta, sin riesgo de corromper el archivo, todo en
cámara sin ordenador, y borrar el archivo o reinstalar el firmware de
fábrica lo restaura todo. Limitaciones: depende del firmware mejorado, la
tabla viaja con la tarjeta, solo puntos sueltos (sin líneas), el límite de
4.096 puntos no basta para un sensor muy envejecido, y detectar solo con 3
fotogramas de campo plano puede perder píxeles calientes que solo aparecen
en fotogramas oscuros, sin cobertura múltiple para puntos fuertes.

### Comparación

| Aspecto | Método 1: tabla fija escrita en cámara | Método 2: tabla en tarjeta + firmware mejorado |
|---|---|---|
| Detección | Ordenador: fotogramas oscuros + campo plano, coincidencia entre fotogramas, por grupos | En cámara: 3 DNG de campo plano, umbral único, 2 de 3 |
| Repara | Píxeles calientes, oscuros y líneas verticales (segmentos completos) | Píxeles calientes y oscuros (solo puntos sueltos) |
| Capacidad | Unos 16.300 registros | Límite de 4.096 puntos |
| Puntos fuertes | Cobertura múltiple, dos rondas hasta bajo el ruido | Una interpolación, residuo de ~19,5 % |
| Píxeles calientes transitorios | No se reparan (tabla de coordenadas fijas) | La reparación por foto puede, arriesgando estrellas |
| Depende de | Basta el firmware de fábrica; ordenador para detectar/generar | Exige firmware mejorado; la tabla viaja con la tarjeta |
| Riesgo | Alto: borrado/escritura de todo el archivo; sin borrado o con corte se corrompe (la base recupera) | Bajo: calibración intacta, borrar el archivo lo desactiva |
| Reversibilidad | Reescribir la base original al estado de fábrica | Borrar la tabla de la tarjeta o reinstalar firmware de fábrica |
| Actualizar | Refotografiar, redetectar, reescribir; normalmente dos rondas | Redetectar en el menú, unos 10 segundos |
| Para quién | Muchos defectos, líneas, quiere hacerlo a fondo y hará copias | Pocos defectos, recela de la calibración, busca comodidad |

### Elegir / combinar

- Muchos defectos, líneas defectuosas o no querer depender de firmware de
  terceros: elige el método 1, siempre que antes guardes la base original
  en varios sitios y sigas estrictamente el procedimiento de borrar y luego
  escribir.
- Pocos defectos, recelo del archivo de calibración, mucha larga exposición
  y preocupación por píxeles calientes transitorios: elige el método 2, a
  cambio del firmware mejorado y de una tabla que viaja con la tarjeta.
- Ambos pueden coexistir: la tabla interna del método 1 funciona con
  cualquier firmware, y la tabla en tarjeta y la reparación por foto del
  método 2 la complementan. El mismo defecto en ambas tablas solo se
  interpola una vez más, sin daño; pero desactiva el enmascarado del método
  2 antes de detectar para el método 1, o los defectos ya estarán reparados
  en tus fotos y no se podrán detectar.
- Elijas lo que elijas, exporta y guarda para siempre la base original; es
  la única copia completa de la calibración de esta cámara.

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
