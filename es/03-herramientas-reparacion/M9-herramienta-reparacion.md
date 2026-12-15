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
- **Líneas defectuosas**: líneas verticales y horizontales oscuras o brillantes; selector «solo líneas visibles (recomendado) / también las débiles». Las horizontales se escriben sobre el rango defectuoso medido; los segmentos largos aún no están verificados en una cámara con una línea horizontal real, guarda el paquete de restauración

## Uso en detalle

**Respalda primero tu tarjeta SD**: no dejes otras fotos ni archivos en la tarjeta; haz copia de todo antes de empezar.

**Paso 1: Respaldo (una sola vez)**
Descarga el paquete guía en la herramienta, pon sus dos archivos en la raíz de la tarjeta, insértala, enciende, espera el sonido y apaga. La tarjeta tendrá el archivo de calibración original; súbelo a la herramienta para crear el paquete de restauración y guárdalo.

**Paso 2: Fotos oscuras (píxeles calientes y líneas)**
Primero las fotos oscuras con la cámara fría. Tapa puesta, visor cubierto. ISO 2500, 1 segundo, 2 fotos; ISO 800, 1 segundo, 2 fotos; 4 en total. Compensación a cero, sin revisión, espera a que el LED rojo se apague antes de cada foto.

**Paso 3: Fotos blancas (píxeles negros, puntos blancos y de color)**
Después las blancas. Apunta a una pared blanca uniforme; desenfocado vale. ISO 160: exposición normal, dos fotos a máxima apertura y dos a la mínima; luego +1 EV, dos de cada una. Ocho fotos en total, misma posición. Más fotos, más precisión; mínimo dos por grupo. Todas entran en una detección conjunta; la exposición solo mueve el gris y no se descarta ninguna. La M9 no registra el diafragma; la herramienta separa por velocidad.

**Paso 4: Subir**
Arrastra los 12 DNG a la página. Clasifica, detecta defectos, separa el polvo y muestra el mapa y la simulación. Las fotos se revisan primero: las saturadas localmente, no planas o con fuga de luz solo se marcan, elimínalas de la lista antes de detectar; la exposición fuera de la receta solo se avisa, no se bloquea, y disparar fuera de la receta puede causar falsos positivos.

**Paso 5: Escribir en la cámara**
Formatea la tarjeta y carga la cámara al máximo. Descomprime el paquete, pon solo eeprom.bin + M9DbgCmd.ini en la raíz, enciende, espera el sonido más 5 segundos. Formatea la tarjeta en la cámara y apaga. Enciende, espera a que el LED rojo se apague, apaga y enciende de nuevo — así carga la nueva tabla — y dispara normal.

**Alineación de la tabla**
La longitud de la tabla de defectos debe ser múltiplo de 4; si no, las secciones siguientes se desplazan, la cámara no puede generar imágenes y muestra error de tarjeta SD. Ocurre con un número impar de líneas verticales nuevas; la herramienta divide un segmento al generar para restaurar la alineación, sin cambiar la cobertura.

**Verificar**
Repite las fotos y elige «solo comprobar». Si queda algo, usa «verificar / reforzar».

## Proyectos relacionados

- [Reparación en cámara: dos métodos](reparacion-defectos-en-camara.md)
- [Método en tarjeta](tabla-defectos-tarjeta-firmware-mejorado.md)
