<p align="center"><a href="../../02-工具与修复/卡上坏点表增强固件.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/card-defect-table-enhanced-firmware.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Tabla de defectos en la tarjeta M9 + firmware mejorado (método 2)

> Modelo： M9 ｜ Tipo：Herramientas y reparación

[Volver a la página general: dos métodos](reparacion-defectos-en-camara.md) | [Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: enmascarado de defectos, firmware mejorado, tabla en tarjeta, detección en cámara, píxeles calientes transitorios

En una línea: instalar un firmware mejorado con parches sobre el de
fábrica; la cámara detecta los defectos, guarda la tabla en la tarjeta SD,
la carga en cada encendido y hace que la rutina de reparación de fábrica
dé una segunda pasada al fotografiar. La tabla de fábrica y toda la
calibración quedan intactas byte a byte.

## Cómo funciona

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

## Pasos en resumen

1. Instalar el firmware mejorado según sus instrucciones (reinstalar el
   de fábrica lo elimina todo).
2. Fotografiar 3 DNG desenfocados de una pared blanca o cielo nublado,
   con exposición normal, sin quemar.
3. Elegir la detección de defectos en el menú y esperar unos 10 segundos;
   cuando la pantalla informe del número de puntos y muestre el
   enmascarado activo, ya funciona y el archivo de tabla está escrito en
   la raíz de la tarjeta SD.
4. Al cambiar de tarjeta, copiar el archivo de tabla o volver a detectar
   en la nueva; borrar el archivo desactiva el enmascarado.
5. Cuando aparezcan defectos nuevos, repetir la detección en el menú de
   vez en cuando; sin ordenador y sin reinstalar firmware.

## Ventajas, límites y riesgos

**Ventajas**: calibración intacta, sin riesgo de corromper el archivo ni
de que los Hardware ID muestren 0; borrar el archivo o reinstalar el
firmware de fábrica lo restaura todo; todo en cámara, con detección
actualizable en cualquier momento; la reparación por foto corrige
píxeles calientes transitorios, algo que la ruta de tabla fija no puede.

**Límites / riesgos**: depende del firmware mejorado — si deja de
mantenerse o reinstalas el de fábrica, el enmascarado desaparece con él;
la tabla viaja con la tarjeta SD; solo puntos sueltos, sin líneas; el
límite de 4.096 puntos no basta para un sensor muy envejecido; detectar
solo con 3 fotogramas de campo plano puede perder píxeles calientes que
solo aparecen en fotogramas oscuros, el umbral único en cámara es menos
fino que la detección por grupos en ordenador, y no hay cobertura
múltiple para puntos fuertes; la reparación por foto puede borrar brillos
reales de un píxel como estrellas y reflejos lejanos, así que actívala
según la escena. Evalúa el riesgo de instalar firmware de terceros según
sus propias instrucciones, y confirma batería y vuelta atrás antes.

## Páginas relacionadas

- [Página general: dos métodos](reparacion-defectos-en-camara.md): comparación y elección
- [Método 1: herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md): tabla fija escrita en la cámara
