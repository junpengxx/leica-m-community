<p align="center"><a href="../../02-工具与修复/libgphoto2联机库.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/libgphoto2.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# libgphoto2, biblioteca de conexión [herramienta M9]

> Modelo：M9 ｜ Tipo：Herramientas y reparación

[Volver a herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: tethering, USB, PTP, disparo remoto, gphoto2, código abierto

En una frase: la biblioteca abierta de conexión de cámaras cuya lista
de compatibilidad incluye la M9; la única vía abierta madura para
conectar una M9 al ordenador, transferir y disparar a distancia.

| Dato | Contenido |
|---|---|
| Autor | Proyecto gphoto (mantenido por la comunidad) |
| Repositorio | https://github.com/gphoto/libgphoto2/ |
| Licencia | LGPL-2.1 |
| Tipo | Biblioteca de conexión (pieza para software, no una app lista para usar) |
| Compatibilidad | La M9 figura en la lista (Image Capture, Configuration); sistemas tipo Unix, sobre todo Linux, sin soporte de Windows |

## Qué es

La M9 nunca tuvo software oficial de conexión. libgphoto2 es la
biblioteca abierta, mantenida desde hace años, que usa gran parte del
software de cámaras en Linux (y la herramienta de línea de comandos
gphoto2) para hablar con las cámaras por USB/PTP, y su lista de
compatibilidad incluye expresamente la M9.

En lenguaje llano: es una pieza, no un producto terminado. El usuario
normal usa un programa ya hecho basado en ella o la línea de comandos
gphoto2; quien programa puede llamarla directamente.

Qué puede hacer (según el alcance real del soporte de la M9: aquí
conectar significa transferir y disparar a distancia, no flashear ni
tocar datos internos de la cámara):
- Transferir fotos directamente de la cámara al ordenador
- Disparar desde el ordenador (la base del disparo conectado)
- Leer información básica de la cámara

Para quién: desarrolladores y usuarios dispuestos a usar la línea de
comandos. Para conexión lista para usar en Windows, mira M9
USB-Tethertool más abajo.

## Notas

- Es una biblioteca, no una app: decide antes qué programa o línea de
  comandos vas a usar.
- El soporte PTP de la M9 es limitado: transferir y disparar no
  significa cambiar ajustes, y menos flashear firmware. El firmware
  se actualiza por tarjeta SD, como debe ser.
- Este archivo solo enlaza al repositorio original; descargas y
  documentación están allí.

## Proyectos relacionados

- [M9 USB-Tethertool](m9-usb-tethertool.md): conexión lista para usar en Windows, la alternativa a esta biblioteca
- [leica-m9-research-public, interior de la cámara](../04-investigacion/leica-m9-research-public.md): investigación de la propia interfaz USB/PTP de la M9

## Copyright

Este proyecto pertenece a la comunidad gphoto, licencia LGPL-2.1.
Esta página es una presentación comunitaria; usa y descarga desde el
repositorio original. Autores que quieran reclamar, actualizar o
retirar su obra: contactad con el mantenedor.
