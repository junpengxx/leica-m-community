<p align="center"><a href="../../03-修复工具/机内坏点修复两种方法.md">🇨🇳 中文</a> | <a href="../../en/03-repair-tools/in-camera-defect-repair.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Reparación de defectos en cámara: dos métodos

[Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: reparación de defectos, píxel caliente, píxel oscuro, línea defectuosa, tabla de defectos, enmascarado en cámara

El CCD de la M9 trae de fábrica una tabla de defectos guardada en el archivo
de calibración de la placa del sensor; al fotografiar, el firmware sustituye
cada píxel registrado por un valor calculado de los vecinos del mismo color.
Con la edad aparecen defectos nuevos (píxeles calientes, píxeles oscuros,
líneas defectuosas) y la tabla de fábrica no se actualiza sola: hay que
añadir los nuevos. La comunidad tiene hoy dos rutas. Ambas reparan la misma
clase de defectos fijos con la misma interpolación de fábrica entre vecinos
del mismo color; difieren en dónde se detecta, dónde vive la tabla, qué se
puede reparar y dónde está el riesgo.

## Las dos rutas

- **[Método 1: escribir una tabla fija en la cámara](M9-reparacion-pixeles.md)** —
  detectar en ordenador y escribir los defectos nuevos en la tabla del
  archivo de calibración de la placa del sensor; después funciona con el
  firmware de fábrica y cualquier tarjeta SD. La herramienta original (@Dabuliuxiansen (Xiaohongshu)) repara solo píxeles calientes y líneas; la herramienta de @junpengxx, inspirada en esa investigación, añade detección de píxeles oscuros y puntos de color en campo plano, cubriendo píxeles calientes, oscuros, puntos de color y líneas, descargable públicamente. Unos 16.300 registros, con cobertura
  múltiple para puntos fuertes. El coste: borrar y reescribir todo el
  archivo de calibración, el mayor riesgo, y hay que guardar antes la
  base original.
- **[Método 2: tabla de defectos en la tarjeta + firmware mejorado](tabla-defectos-tarjeta-firmware-mejorado.md)** —
  instalar un firmware mejorado; la cámara detecta los defectos, la tabla
  vive en la tarjeta SD y se carga al encender, y el archivo de
  calibración queda intacto byte a byte. Todo en cámara, borrar el archivo
  lo desactiva, y la reparación por foto puede corregir píxeles calientes
  transitorios. El coste: depende del firmware mejorado, la tabla viaja
  con la tarjeta, solo puntos sueltos, límite de 4.096 puntos.

### Comparación

| Aspecto | Método 1: tabla fija escrita en cámara | Método 2: tabla en tarjeta + firmware mejorado |
|---|---|---|
| Detección | Ordenador: fotogramas oscuros + campo plano, coincidencia entre fotogramas, por grupos | En cámara: 3 DNG de campo plano, umbral único, 2 de 3 |
| Repara | Original: píxeles calientes y líneas verticales (segmentos completos); la versión de @junpengxx añade píxeles oscuros y puntos de color | Píxeles calientes y oscuros (solo puntos sueltos) |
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

## Ruta recomendada

**Paso 1: escribe en la cámara con el método en placa.** Una escritura, efecto duradero, sobrevive a cambios de tarjeta y restablecimientos; repara píxeles calientes, negros y líneas.

👉 [⭐ Herramienta de reparación M9](M9-herramienta-reparacion.md)

**Paso 2: cubre los defectos posteriores con el método en tarjeta.** Aplica la tabla de la tarjeta en cada foto sin tocar la cámara. El polvo rebelde también queda enmascarado; al limpiarlo, basta repetir la detección.

En resumen: **método en placa como base, método en tarjeta para el día a día**.
