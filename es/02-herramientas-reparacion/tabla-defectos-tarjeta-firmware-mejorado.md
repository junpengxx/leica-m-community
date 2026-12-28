<p align="center"><a href="../../02-工具与修复/卡上坏点表增强固件.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/card-defect-table-enhanced-firmware.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Tabla de defectos en la tarjeta M9 + firmware mejorado (método 2)

> Modelo： M9 ｜ Tipo：Herramientas y reparación

[Volver a la página general: dos métodos](reparacion-defectos-en-camara.md) | [Volver a la lista de herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: enmascarado de defectos, firmware mejorado, tabla en tarjeta, detección en cámara, píxeles calientes

En una línea: instalar un firmware mejorado con parches sobre el de fábrica;
la cámara detecta los píxeles calientes evidentes, guarda la tabla en la
tarjeta SD y los repara por interpolación con la rutina de fábrica al
fotografiar. La tabla de fábrica y toda la calibración quedan intactas
byte a byte.
Implementación actual: [Firmware mejorado Leica M9 Pro Max](../01-firmware/Leica-M9-Pro-Max.md) v1.4 (comprobado el 2026-12-28). Ruta de menú: «坏点屏蔽 → 检测坏点» (enmascarado de píxeles defectuosos → detectar píxeles defectuosos).

## Cómo funciona

1. **Detección en cámara**: tapa puesta, ISO 400, obturador a 1/30 (sin modo
   A), 3 DNG y detección desde el menú («坏点屏蔽 → 检测坏点»); la cámara encuentra los píxeles
   calientes evidentes e informa del número tras unos doce segundos. Si las
   fotos no cumplen, pide repetir y conserva la tabla anterior.
2. **Tabla en la tarjeta**: el resultado se escribe en `PIXMAP.BIN` en la
   raíz de la tarjeta SD, con límite de 4.096 puntos, solo puntos sueltos y
   sin formato para líneas defectuosas. Una nueva detección con éxito
   sobrescribe la tabla anterior (no la fusiona); borrar el archivo o
   formatear la tarjeta desactiva el enmascarado, y cambiar de tarjeta exige
   copiar el archivo o volver a detectar.
3. **Carga y reparación**: al fotografiar, la rutina de reparación de
   fábrica repara los puntos registrados por interpolación, en DNG y JPEG,
   solo en fotos posteriores a la detección. La tabla de fábrica y toda la
   calibración quedan intactas byte a byte.

Ventajas: calibración intacta, sin riesgo de corromper el archivo, todo en
cámara sin ordenador, y borrar el archivo o reinstalar el firmware de
fábrica lo restaura todo. Límites: depende del firmware mejorado, la tabla
viaja con la tarjeta, solo repara píxeles calientes evidentes sueltos — no
píxeles oscuros, ni calientes tenues, ni líneas — y el límite de 4.096
puntos no basta para un sensor muy envejecido.

## Pasos en resumen

1. Instalar el firmware mejorado según sus instrucciones (reinstalar el de
   fábrica lo elimina todo).
2. Tapa puesta, ISO 400, dial de obturador a 1/30, fotografiar 3 DNG.
3. Ejecutar la detección en el menú («坏点屏蔽 → 检测坏点») y esperar unos doce segundos; cuando la
   pantalla informe del número de puntos y muestre el enmascarado activo, ya
   funciona y el archivo de tabla está escrito en la raíz de la SD.
4. Al cambiar de tarjeta, copiar el archivo de tabla o volver a detectar en
   la nueva; borrar el archivo o formatear la tarjeta desactiva el
   enmascarado.
5. Cuando aparezcan píxeles calientes evidentes nuevos, repetir la detección
   en el menú de vez en cuando; sin ordenador y sin reinstalar firmware. La
   tabla nueva sobrescribe la anterior.

## Ventajas, límites y riesgos

**Ventajas**: calibración intacta, sin riesgo de corromper el archivo ni de
que los Hardware ID muestren 0; borrar el archivo o reinstalar el firmware
de fábrica lo restaura todo; todo en cámara, con detección actualizable en
cualquier momento.

**Límites / riesgos**: depende del firmware mejorado — si deja de mantenerse
o reinstalas el de fábrica, el enmascarado desaparece con él; la tabla viaja
con la tarjeta SD; solo repara píxeles calientes evidentes sueltos, no
píxeles oscuros, ni calientes tenues, ni líneas; el límite de 4.096 puntos
no basta para un sensor muy envejecido; los píxeles calientes transitorios
de un solo fotograma (calor, rayos cósmicos) no están en la tabla fija y no
se pueden reparar. Evalúa el riesgo de instalar firmware de terceros según
sus propias instrucciones, y confirma batería y vuelta atrás antes.

## Páginas relacionadas

- [Página general: dos métodos](reparacion-defectos-en-camara.md): comparación y elección
- [Método 1: herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md): tabla fija escrita en la cámara
- [Firmware mejorado Leica M9 Pro Max](../01-firmware/Leica-M9-Pro-Max.md): implementación actual
