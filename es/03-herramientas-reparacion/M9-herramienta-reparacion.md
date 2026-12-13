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

## Uso

La página guía paso a paso: exporta y respalda el archivo de calibración original, sube las fotos oscuras y blancas, y escribe el paquete desde la tarjeta SD. Después repite para verificar.

## Proyectos relacionados

- [Reparación en cámara: dos métodos](reparacion-defectos-en-camara.md)
- [Método en tarjeta](tabla-defectos-tarjeta-firmware-mejorado.md)
