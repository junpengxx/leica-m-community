<p align="center"><a href="../../03-指南与自查/固件升级步骤.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/firmware-update.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Pasos para actualizar el firmware de la M9 / M Monochrom

> Modelo： M9 / M Monochrom ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | [Descargas de firmware](../01-firmware/firmware-oficial.md)
Palabras clave: actualización de firmware, flasheo, upd, 1.216

**En resumen: casi todo el mundo debería actualizar directamente a la
última versión oficial, la 1.216. Batería totalmente cargada + tarjeta
formateada en la cámara + archivo .upd en el directorio raíz + encender
y confirmar el aviso. Unos 3 minutos en total, y nunca cortes la corriente
a mitad de camino.**

## Contexto

El firmware es el software interno de la cámara: controla los menús, la
detección de objetivos, la compatibilidad con tarjetas SD, etc. La M9,
la M9-P y la M-E comparten el mismo firmware; la última versión oficial
es la **1.216** (publicada el 2017-11-29). La M Monochrom usa otro
firmware (última versión 1.022): los archivos no son intercambiables,
así que comprueba el modelo al descargar.

Para ver tu versión actual: pulsa **MENU** y baja hasta **Firmware**;
la versión mostrada es la instalada.

## Qué versión instalar

Cambios principales de las versiones recientes (notas oficiales):

| Versión | Cambios principales |
| --- | --- |
| 1.174 / 1.176 / 1.196 | Correcciones sucesivas de compatibilidad con tarjetas SD (ver [Elegir una tarjeta SD para la familia M9](tarjetas-sd.md)); la 1.196 también mejoró la gestión de energía, apagando la cámara automáticamente si una batería vieja es inestable |
| 1.202 | Detección de los Summarit-M 35/50/75/90mm f/2.4 |
| 1.210 | Detección del Summaron-M 28mm f/5.6 |
| 1.216 | Detección del Thambar-M 90mm f/2.2 y del Noctilux-M 75mm f/1.25 ASPH. |

Es decir, las versiones posteriores a la 1.196 añaden sobre todo datos
de detección para objetivos nuevos; no hay un gran cambio en calidad de
imagen ni en funciones. La experiencia de la comunidad es que puedes
saltar directo a la 1.216 sin pasar por las intermedias (Leica no
detalla si es acumulativo); salvo motivo concreto, ve a la última.

Algo que se menciona en la comunidad: los cuerpos que recibieron el
sensor de repuesto más nuevo volvieron a veces del servicio técnico de
Leica con un firmware 1.204 que nunca se ofreció para descargar
(varios informes en foros, sin confirmar oficialmente, por verificar). Ver
la 1.204 no es un problema, y actualizar a la 1.216 no afecta al
sensor (experiencia de la comunidad).

## Antes de empezar

- **Una batería totalmente cargada** (ver [Familia M9: batería y cargador](bateria-cargador.md)).
  Las instrucciones de Leica solo dicen que la cámara muestra un aviso
  si la carga es insuficiente (sin publicar el umbral); si aparece, para
  y carga del todo. Las baterías viejas pueden indicar mal la carga.
- Una tarjeta SD/SDHC (máximo 32 GB, ver [Elegir una tarjeta SD para la familia M9](tarjetas-sd.md)).
  Copia antes las fotos importantes: la tarjeta se formatea en la
  cámara antes de actualizar.
- Un lector de tarjetas y un ordenador.
- El archivo de firmware: tras descomprimir, el que termina en **.upd**.
- Anota los ajustes que hayas cambiado (ver «Los ajustes se
  restablecen» más abajo).

## Pasos

1. Formatea la tarjeta de memoria en la cámara.
2. Apaga, saca la tarjeta y ponla en el lector de tarjetas del ordenador.
3. Copia el archivo de firmware (.upd) al **nivel más externo**
   (directorio raíz) de la tarjeta; no lo pongas en una carpeta ni le
   cambies el nombre.
4. Expulsa la tarjeta de forma segura, vuelve a ponerla en la cámara y
   cierra la tapa inferior.
5. Enciende la cámara directamente y espera al menos 3 segundos;
   aparecerá el aviso de actualización (no hace falta mantener pulsado
   ningún botón; las instrucciones en inglés de Leica solo piden esperar
   al menos 3 segundos tras encender).
6. La pantalla pregunta si quieres actualizar y muestra la versión que
   instalará. **Comprueba que es la versión que quieres** y confirma.
7. Espera unos 180 segundos (cifra de Leica; puede tardar menos) sin
   tocar nada: no apagues, no retires la
   batería, no abras la tapa inferior, no quites el objetivo.
8. Cuando se te pida reiniciar, apaga y vuelve a encender. Listo.

## Después de actualizar: los ajustes se restablecen

Anota (o fotografía) tus ajustes habituales antes y vuelve a ponerlos
después. Leica indica que la cámara vuelve a los ajustes por defecto,
incluidos carpeta, numeración de archivos y perfiles de usuario (los
perfiles se borran). Los más comunes: formato de archivo (DNG/JPEG),
ISO, detección de objetivo, apagado automático, idioma y perfiles;
tras reiniciarse la numeración, cuidado con sobrescribir fotos viejas
con el mismo nombre. Al final comprueba la versión en MENU → Firmware
y haz una foto de prueba. Formatear otra vez la tarjeta de actualización
en la cámara, para borrar el .upd y que no active una actualización por
accidente, es una buena costumbre (práctica de la comunidad).

## ¿Se puede bajar de versión (rollback)?

Leica nunca ha publicado un procedimiento de downgrade ni ha dicho que
esté soportado (por verificar). Algunos propietarios cuentan que han
instalado un .upd antiguo con los mismos pasos (casos aislados, por
verificar), pero no es algo
garantizado oficialmente y un cuerpo concreto podría negarse o dar
problemas. Rara vez hay motivo: las versiones posteriores a la 1.196
solo se diferencian en datos de detección de objetivos, así que volver
atrás no gana nada. Salvo motivo concreto (por ejemplo conservar la
1.204 como prueba de un sensor de repuesto al vender), déjalo estar.

## Riesgo de brickeo y seguridad eléctrica

Actualizar reescribe el software interno de la cámara. Las instrucciones
de Leica advierten explícitamente de que apagar, retirar la tarjeta o
quitar el objetivo durante la actualización puede dañar gravemente la
cámara; en el peor caso necesita servicio técnico. Por tanto:

- Actualiza solo con la batería totalmente cargada; no te la juegues
  con una casi vacía.
- Deja la cámara sobre una mesa y no la lleves de un lado a otro
  durante la actualización, para no golpear el interruptor.
- Que la pantalla no cambie durante los 180 segundos no significa que
  esté bloqueada; espera con paciencia el aviso de reinicio.
- Si la corriente se cortó de verdad y la cámara no enciende: prueba
  una vez con una batería totalmente cargada. Si sigue sin responder,
  deja de intentarlo y contacta con el servicio de Leica o un taller
  de confianza, explicando lo ocurrido.

## Notas

- El .upd debe estar en el directorio raíz de la tarjeta. Dentro de
  DCIM o de cualquier otra carpeta la cámara no lo encontrará, y no
  aparecerá ningún aviso de actualización al encender.
- Usa solo firmware de una fuente fiable (la página de descargas de
  Leica, o los archivos verificados de
  [Descargas de firmware](../01-firmware/firmware-oficial.md) de este sitio).
  No uses archivos renombrados de origen desconocido.
- El firmware de M9/M9-P/M-E y el de la M Monochrom no son
  intercambiables. Leica no indica si la cámara rechaza un archivo de
  otro modelo (por verificar): no lo pongas a prueba.

## Errores frecuentes

- «Hay que actualizar versión a versión» — no; la experiencia de la
  comunidad es que puedes saltar directo a la 1.216 desde una antigua.
- «Actualizar mejora la calidad de imagen» — después de la 1.196 es
  sobre todo detección de objetivos; la calidad de imagen no cambia.
  El firmware corrige compatibilidad y reconocimiento.
- «Actualizar borra mis fotos» — solo las que dejes en la tarjeta que
  formatees; cópialas antes. La cámara en sí no guarda fotos.
- «No aparece el aviso al encender, la cámara está rota» — comprueba antes
  que el .upd está en el directorio raíz, que el nombre no ha cambiado
  y que la tarjeta se formateó en la cámara.

## Fuentes

- Instrucciones oficiales de Leica para actualizar el firmware de
  M8/M9/M Monochrom/M-E (PDF chino/inglés):
  https://leica-camera.com/sites/default/files/Instruction%20Firmware%20Update%20M8_M9_MM%20_ME_Chi.pdf
- Página de descargas de Leica (1.202 / 1.210 / 1.216 y notas):
  https://leica-camera.com/en-US/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_language=984&page=1
- Notas oficiales de la 1.216 (detección Thambar-M 90, Noctilux-M 75):
  https://leica-camera.com/sites/default/files/Improvments%20Firmware%20Updates%201_216_1022_en.pdf
- Cambios de la 1.196 (compatibilidad SD, gestión de energía, consejo
  sobre baterías):
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- Entrada M9 de Leica Wiki (L-Camera-Forum), historial de firmware y
  notas sobre SD:
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&diff=cur&oldid=6992
