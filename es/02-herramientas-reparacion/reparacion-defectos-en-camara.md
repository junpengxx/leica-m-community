<p align="center"><a href="../../02-工具与修复/机内坏点修复两种方法.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/in-camera-defect-repair.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Reparación de defectos en cámara M9: dos métodos

> Modelo： M9 ｜ Tipo：Herramientas y reparación

[Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: reparación de defectos, píxel caliente, píxel oscuro, línea defectuosa, tabla de defectos, enmascarado en cámara

El CCD de la M9 trae de fábrica una tabla de defectos guardada en el archivo
de calibración de la placa del sensor; al fotografiar, el firmware sustituye
cada píxel registrado por un valor calculado de los vecinos del mismo color.
Con la edad aparecen defectos nuevos (píxeles calientes, píxeles oscuros,
líneas defectuosas) y la tabla de fábrica no se actualiza sola: hay que
añadir los nuevos. La comunidad tiene hoy dos rutas. Ambas reparan la misma
clase de defectos fijos con la misma interpolación de fábrica entre vecinos
del mismo color; difieren en dónde vive la tabla, su estado actual y dónde
está el riesgo.

## Las dos rutas

- **[Método 1: escribir una tabla fija en la cámara](M9-reparacion-pixeles.md)** —
  los defectos nuevos se escriben en la tabla del archivo de calibración de
  la placa del sensor; después funciona con el firmware de fábrica y
  cualquier tarjeta SD. La herramienta original (@达不溜先森（小红书）)
  repara solo píxeles calientes y líneas defectuosas; ahora está en pausa
  por mantenimiento según el aviso del autor, con enlaces y descargas
  pausados y sin fecha de vuelta todavía (2026-12-12), y este archivo
  conserva la ficha. La herramienta de @junpengxx, inspirada en esa
  investigación, ha sido retirada y ya no se puede descargar; contacta
  con el autor para una reparación gratuita.
  El coste: borrado/escritura de todo el archivo de calibración, el mayor
  riesgo, y hay que guardar antes la base original.
- **[Método 2: tabla de defectos en la tarjeta + firmware mejorado](tabla-defectos-tarjeta-firmware-mejorado.md)** —
  instalar un firmware mejorado (actualmente M9 Pro Max v1.4); la cámara
  detecta los defectos, la tabla (PIXMAP.BIN) vive en la tarjeta SD y se
  carga al encender, y el archivo de calibración queda intacto byte a
  byte. Todo en cámara, borrar el archivo lo desactiva. El coste: depende
  del firmware mejorado, la tabla viaja con la tarjeta, solo píxeles
  calientes evidentes sueltos, límite de 4.096 puntos; la M9 Monochrom no
  está probada y no se recomienda instalarlo en ella.

### Comparación

| Aspecto | Método 1: tabla fija escrita en cámara | Método 2: tabla en tarjeta + firmware mejorado |
|---|---|---|
| Estado actual | Herramienta original en pausa por mantenimiento, enlaces y descargas pausados (vuelta pendiente del aviso del autor); herramienta de @junpengxx retirada, contacta con el autor para una reparación gratuita | Firmware mejorado M9 Pro Max v1.4 disponible para descargar e instalar |
| Detección | En ordenador (ver la página de la herramienta original; descargas pausadas ahora) | En cámara: tapa puesta, ISO 400, 1/30, 3 DNG |
| Repara | Herramienta original: píxeles calientes y líneas defectuosas | Solo píxeles calientes evidentes sueltos (no oscuros, tenues ni líneas) |
| Capacidad | — | Límite de 4.096 puntos |
| Puntos fuertes | — | Una interpolación, residuo de ~19,5 % |
| Píxeles calientes transitorios | No se reparan (tabla de coordenadas fijas) | No se reparan (tabla de coordenadas fijas) |
| Depende de | Una vez escrita, basta el firmware de fábrica | Exige firmware mejorado; la tabla viaja con la tarjeta |
| Riesgo para el archivo de calibración | Alto: borrado/escritura de todo el archivo; sin borrado o con corte se corrompe (la base recupera) | Ninguno: calibración intacta, borrar el PIXMAP.BIN de la tarjeta lo desactiva |
| Riesgo al instalar firmware | Ninguno: no se instala firmware | Existe: el firmware mejorado modifica el código del procesador principal; si la cámara no arranca, se pierde la actualización por SD y solo queda servicio técnico o interfaz de depuración; M9 Monochrom sin probar, no recomendado |
| Reversibilidad | Reescribir la base original al estado de fábrica | Borrar la tabla de la tarjeta o reinstalar firmware de fábrica |
| Actualizar | Redetectar y reescribir (herramienta original en pausa ahora; para la retirada, contacta con el autor) | Redetectar en el menú, unos 10 segundos; la tabla nueva sobrescribe la antigua |

### Elegir / combinar

- Líneas defectuosas o no querer depender de firmware de terceros: el
  método 1 dura una vez escrito, pero la herramienta original está en
  pausa y la de @junpengxx ha sido retirada: contacta con el autor para
  una reparación gratuita. Lo haga quien lo haga, guarda antes la base
  original en varios sitios.
- Pocos defectos, recelo del archivo de calibración, busca comodidad:
  elige el método 2, a cambio del firmware mejorado y de una tabla que
  viaja con la tarjeta; la M9 Monochrom no está probada: no lo instales
  en ella.
- Ambos pueden coexistir: la tabla interna del método 1 funciona con
  cualquier firmware, y la tabla en tarjeta del método 2 la complementa. El mismo defecto en ambas tablas solo se
  interpola una vez más, sin daño; pero desactiva el enmascarado del método
  2 antes de detectar para el método 1, o los defectos ya estarán reparados
  en tus fotos y no se podrán detectar.
- Elijas lo que elijas, exporta y guarda para siempre la base original; es
  la única copia completa de la calibración de esta cámara.

## Ruta recomendada

**Paso 1: cuando haya que escribir una tabla en la cámara, contacta con el autor.**
Las herramientas del método 1 están ahora en pausa / retiradas y ya no se
pueden descargar; quien necesite reparar su M9 puede contactar con el
autor, que lo hace gratis. Una vez escrita, el efecto es duradero y
sobrevive a cambios de tarjeta y restablecimientos.

👉 [⭐ Herramienta de reparación de píxeles calientes, negros y líneas M9 (retirada; contacta con el autor)](M9-herramienta-reparacion.md)

**Paso 2: cubre los píxeles calientes evidentes posteriores con el método en tarjeta.**
El método en tarjeta (M9 Pro Max v1.4) repara desde el PIXMAP.BIN de la
tarjeta sin escribir en la cámara; cuando aparezcan píxeles calientes
nuevos, basta repetir la detección con tapa (ISO 400, 1/30, 3 tomas) para
actualizar la tabla: la nueva sobrescribe la antigua. La M9 Monochrom no
está probada y no se recomienda instalarlo en ella.

En resumen: **método en placa como base, método en tarjeta para el día a día**.
