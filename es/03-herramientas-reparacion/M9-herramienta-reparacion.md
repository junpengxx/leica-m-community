# ⭐ Método en placa: reparación de píxeles calientes, negros y líneas M9

| Autor | @junpengxx |
|---|---|
| Repositorio | https://github.com/junpengxx/leica-m9-hotpixel-repair |
| Descarga | [Releases](https://github.com/junpengxx/leica-m9-hotpixel-repair/releases) |
| Licencia | Ver repositorio |
| Modelos | M9 (M9-P / M-E comparten plataforma, aún sin verificar) |

Inspirado por @Dabuliuxiansen (Xiaohongshu).

## Qué es

Una herramienta de un solo archivo que funciona en el navegador, sin instalación. Haz unas fotos de prueba, súbelas, y detecta los defectos del sensor, genera un paquete de reparación y lo escribe en la cámara para que las fotos futuras salgan limpias.

## Cómo funciona (en breve)

La M9 ya lleva dentro una tabla de defectos de fábrica: en cada foto la cámara parchea esos píxeles con los vecinos. Los defectos nuevos por envejecimiento no están en la tabla y aparecen en las fotos. Esta herramienta los encuentra, los añade a la tabla y la escribe de nuevo en la zona de calibración interna. Sobrevive a cambios de tarjeta y restablecimientos.

La detección usa dos series: las fotos oscuras buscan píxeles calientes y líneas; las blancas buscan en una sola pasada píxeles negros, puntos blancos y puntos de color rojo/verde/azul. El polvo se separa automáticamente: se ve con diafragma cerrado y desaparece abierto. Los puntos fuertes que solo aparecen a máxima apertura se juzgan aparte; los reflejos de la pared se mueven y no pasan la repetición en la misma posición.

## Qué repara

- **Píxeles calientes**: píxeles brillantes en zonas oscuras
- **Píxeles negros**: píxeles oscuros fijos, incluidos grupos de defectos
- **Puntos de color**: píxeles brillantes rojos/verdes/azules fijos (Lightroom los oculta; el JPEG de la cámara los muestra)
- **Líneas defectuosas**: columnas enteras (verticales) o filas enteras (horizontales) oscuras o brillantes, escritas solo sobre el rango defectuoso medido; selector «solo líneas visibles (recomendado) / también las débiles». Las líneas dobles adyacentes usan una referencia lejana y también se detectan líneas en el borde del encuadre. **Nota: los segmentos horizontales largos aún no están verificados en una cámara con una línea horizontal real; guarda el paquete de restauración.**

## Uso en detalle

**Respalda primero tu tarjeta SD**: no dejes otras fotos ni archivos en la tarjeta; haz copia de todo antes de empezar.

**Paso 1: Respaldo (una sola vez)**
Descarga el paquete guía en la herramienta, pon sus dos archivos en la raíz de la tarjeta, insértala, enciende, espera el sonido y apaga. La tarjeta tendrá el archivo de calibración original; súbelo a la herramienta para crear el paquete de restauración y guárdalo.

**Paso 2: Fotos oscuras (píxeles calientes y líneas)**
Primero las oscuras, tapa bien cerrada. DNG sin comprimir, diafragma mínimo, 1 segundo; ISO 2500 x2 y luego ISO 800 x2, 4 en total. Compensación a cero, sin revisión, espera a que el LED rojo se apague antes de cada foto.

**Paso 3: Fotos blancas (píxeles negros, puntos blancos y de color)**
Después las blancas: frente a una pared blanca, enfoque a infinito, a menos de 1 m; desplaza ligeramente o gira un poco el trípode entre fotos. DNG sin comprimir, ISO 160: exposición normal, dos a máxima apertura y dos a la mínima; +1 EV, dos de cada una. Ocho en total. Más fotos, más precisión; mínimo dos por grupo. Todas entran en una detección conjunta; la exposición solo mueve el gris y no se descarta ninguna. La M9 no registra el diafragma; la herramienta separa por velocidad.

**Paso 4: Subir**
Arrastra los 12 DNG a la página (solo DNG sin comprimir; los comprimidos se marcan en rojo con error). Clasifica, detecta defectos, separa el polvo y muestra el mapa y la simulación. La revisión de fotos solo marca las sospechosas (saturadas localmente, no planas, con fuga de luz, tamaño distinto) para que las borres tú, nunca las rechaza automáticamente; la exposición que se aparta de la receta solo avisa y puede causar falsos positivos. Una base anormal se rechaza al importar, y varios archivos .bin a la vez se rechazan (importa de uno en uno, vale el último); las coordenadas están fijas para la Leica M9 (selector de modelo). «Solo detectar» no puede generar paquete; la lista de escritura se reinicia con cada paquete nuevo.

**Paso 5: Escribir en la cámara**
Formatea la tarjeta y carga la cámara al máximo. Descomprime el paquete, pon solo eeprom.bin + M9DbgCmd.ini en la raíz, enciende, espera el sonido más 5 segundos. Formatea la tarjeta en la cámara y apaga. Enciende, espera a que el LED rojo se apague, apaga y enciende de nuevo — así carga la nueva tabla — y dispara normal.

**Alineación de la tabla**
La longitud de la tabla de defectos debe ser múltiplo de 4; si no, las secciones siguientes se desplazan, la cámara no puede generar imágenes y muestra error de tarjeta SD. Ocurre con un número impar de líneas verticales nuevas; la herramienta divide un segmento al generar para restaurar la alineación, sin cambiar la cobertura.

**Verificar**
Repite las fotos y elige «solo comprobar». Si queda algo, usa «verificar / reforzar». Cada ronda tiene su propia página y las anteriores se ven en color; en la página de verificación, mantén pulsado el botón para ver el mapa de la ronda anterior (solo en la misma sesión continua) y suelta para volver. Repetir la detección en la misma ronda sobrescribe el resultado. Cambiar líneas débiles no repite la detección.

## Proyectos relacionados

- [Reparación en cámara: dos métodos](reparacion-defectos-en-camara.md)
- [Método en cámara: herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md)
- [Método en tarjeta](tabla-defectos-tarjeta-firmware-mejorado.md)
