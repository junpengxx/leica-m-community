# ⭐ Método en placa: reparación de píxeles calientes, negros y líneas M9

| Autor | @junpengxx |
|---|---|
| Repositorio | https://github.com/junpengxx/leica-m9-hotpixel-repair |
| Descarga | [Releases](https://github.com/junpengxx/leica-m9-hotpixel-repair/releases) |
| Licencia | Ver repositorio |
| Modelos | M9 / M9-P / M-E |

Inspirado por @Dabuliuxiansen (Xiaohongshu).

## Qué es

Una herramienta de un solo archivo que funciona en el navegador, sin instalación. Haz unas fotos de prueba, súbelas, y detecta los defectos del sensor, genera un paquete de reparación y lo escribe en la cámara para que las fotos futuras salgan limpias.

## Cómo funciona (en breve)

La M9 ya lleva dentro una tabla de defectos de fábrica: en cada foto la cámara parchea esos píxeles con los vecinos. Los defectos nuevos por envejecimiento no están en la tabla y aparecen en las fotos. Esta herramienta los encuentra, los añade a la tabla y la escribe de nuevo en la zona de calibración interna. Sobrevive a cambios de tarjeta y restablecimientos.

La detección usa dos series: fotos oscuras con la tapa para píxeles calientes y líneas; fotos de una pared blanca para píxeles negros. El polvo se separa automáticamente: se ve con diafragma cerrado y desaparece abierto, los defectos reales no cambian.

## Qué repara

- **Píxeles calientes**: píxeles brillantes en zonas oscuras
- **Píxeles negros**: píxeles oscuros fijos, incluidos grupos de defectos
- **Líneas defectuosas**: columnas enteras oscuras o brillantes

## Uso en detalle

**Respalda primero tu tarjeta SD**: no dejes otras fotos ni archivos en la tarjeta; haz copia de todo antes de empezar.

**Paso 1: Respaldo (una sola vez)**
Descarga el paquete guía en la herramienta, pon sus dos archivos en la raíz de la tarjeta, insértala, enciende, espera el sonido y apaga. La tarjeta tendrá el archivo de calibración original; súbelo a la herramienta para crear el paquete de restauración y guárdalo.

**Paso 2: Fotos oscuras (píxeles calientes y líneas)**
Tapa puesta, visor cubierto. ISO 800, 1 segundo, 3 fotos. Compensación a cero; vertical u horizontal da igual.

**Paso 3: Fotos blancas (píxeles negros)**
Apunta a una pared blanca uniforme; desenfocado vale. ISO 160, compensación +1. Tres fotos a máxima apertura (o f/2.8) y tres a la mínima (f/16 o f/11), misma posición. La M9 no registra el diafragma; la herramienta separa por velocidad.

**Paso 4: Subir**
Arrastra los 9 DNG a la página. Clasifica, detecta defectos, separa el polvo y muestra el mapa y la simulación.

**Paso 5: Escribir en la cámara**
Descarga el paquete de reparación, pon sus dos archivos en la raíz, inserta, enciende, espera el sonido más 5 segundos, apaga y borra los dos archivos.

**Verificar**
Repite las fotos y elige «solo comprobar». Si queda algo, usa «verificar / reforzar».

## Proyectos relacionados

- [Reparación en cámara: dos métodos](reparacion-defectos-en-camara.md)
- [Método en tarjeta](tabla-defectos-tarjeta-firmware-mejorado.md)
