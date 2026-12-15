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
- **Líneas defectuosas**: columnas enteras oscuras o brillantes; selector «solo líneas visibles (recomendado) / también las débiles»

## Uso en detalle

**Respalda primero tu tarjeta SD**: no dejes otras fotos ni archivos en la tarjeta; haz copia de todo antes de empezar.

**Paso 1: Respaldo (una sola vez)**
Descarga el paquete guía en la herramienta, pon sus dos archivos en la raíz de la tarjeta, insértala, enciende, espera el sonido y apaga. La tarjeta tendrá el archivo de calibración original; súbelo a la herramienta para crear el paquete de restauración y guárdalo.

**Paso 2: Fotos oscuras (píxeles calientes y líneas)**
Haz primero las fotos oscuras con la cámara fría, sin revisión, esperando a que el LED rojo se apague tras cada foto. Tapa puesta, visor cubierto, diafragma mínimo, 1 segundo: ISO 2500 x2 para buscar líneas de ISO alto y después ISO 800 x2 (4 fotos; ISO 1600 no hace falta). Las fotos oscuras se agrupan por ISO, así una línea visible solo a ISO alto también se repara. Más fotos, más precisión; vertical u horizontal da igual.

**Paso 3: Fotos blancas (píxeles negros, puntos blancos y de color)**
Apunta a una pared blanca uniforme; desenfocado vale, paralelo a la pared, moviéndote ligeramente entre fotos. ISO 160: exposición normal y +1 EV, cada una a máxima y mínima apertura, 2 fotos por combinación (8 en total). Con exposición normal la pared queda en gris neutro y se ven los puntos blancos y de color; a +1 EV los píxeles negros se ven más. Todas entran en una detección conjunta; la exposición solo mueve el gris y no se descarta ninguna. La M9 no registra el diafragma; la herramienta separa por velocidad. Más fotos, más precisión.

**Paso 4: Subir**
Arrastra los 12 DNG a la página. Clasifica, detecta defectos, separa el polvo y muestra el mapa y la simulación.

**Paso 5: Escribir en la cámara**
Lista de escritura: 1) formatea la tarjeta (copia antes las fotos) y carga la batería al completo; 2) descomprime el paquete, pon solo eeprom.bin + M9DbgCmd.ini en la raíz, enciende, espera a que termine la melodía más 5 segundos; 3) formatea la tarjeta en la cámara y apaga; 4) enciende hasta que el LED rojo se apague y apaga; 5) enciende de nuevo (este arranque carga la nueva tabla) y dispara normal. Los clústeres de 3+ píxeles se escriben como registros de clúster de la sección E de fábrica; verificado en cámara el 2026-12-15, residuos de clústeres grandes eliminados (píxeles muertos estándar 521 a 1, puntos de color 39 a 1, líneas visibles 5 a 0).

**Alineación de la tabla**
La longitud de la tabla de defectos debe ser múltiplo de 4; si no, las secciones siguientes se desplazan, la cámara no puede generar imágenes y muestra error de tarjeta SD. Ocurre con un número impar de líneas verticales nuevas; la herramienta divide un segmento al generar para restaurar la alineación, sin cambiar la cobertura.

**Verificar**
Repite las fotos y elige «solo comprobar». Si queda algo, usa «verificar / reforzar»; el residuo se sigue reforzando, sin límite total. La intensidad por defecto es la estándar; el nivel sensible es para quien esté seguro de que su CCD está comparativamente limpio.

## Proyectos relacionados

- [Reparación en cámara: dos métodos](reparacion-defectos-en-camara.md)
- [Método en tarjeta](tabla-defectos-tarjeta-firmware-mejorado.md)
