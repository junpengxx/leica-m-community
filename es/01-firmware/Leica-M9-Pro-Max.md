# Firmware mejorado Leica M9 Pro Max

> Modelo: M9 ｜ Tipo: Firmware ｜ Etiquetas: comunitario

| Autor | @LiJianle |
|---|---|
| Repositorio | https://github.com/LiJianle/leica-m9 |
| Descarga | [Releases](https://github.com/LiJianle/leica-m9/releases) |
| Licencia | Código y documentos MIT; Releases con firmware Leica modificado, copyright de Leica |
| Versión actual | v1.3 (archivo M9-2_013.UPD; el menú sigue mostrando 1.216 tras actualizar) |
| Modelos | Verificado por el autor solo en M9; usuarios lo han instalado con éxito en M9-P y M-E; M9 Monochrom sin probar, no recomendado; M (Typ 240) y posteriores no se pueden actualizar |

Mejora no oficial del 1.216 oficial que modifica el código principal BF547. El repositorio incluye un simulador propio, herramientas de desempaquetado/empaquetado y notas de ingeniería inversa; cada versión se prueba antes en el simulador (arranque, actualización y vuelta al oficial).

## Funciones

- **Interfaz rediseñada**: menús, página INFO, diálogos y reproducción; las tres celdas inferiores de INFO son elegibles y editables en el sitio
- **Optimización de rango dinámico**: Estándar / Reforzado, levanta sombras según la escena, reconstrucción de altas luces de unos 0.5 EV más; solo JPG
- **Mejora AWB y desplazamiento WB**: balance automático refinado con gris neutro; frío/cálido y verde/magenta ±9 pasos
- **Reducción de ruido ISO alto**: desde ISO 400, quita el ruido de color y conserva el grano de luminancia; solo JPG
- **JPG de alta calidad**: calidad Fine 97 → 99, archivos unas 1.5× mayores
- **Simulación de película**: 5207, 800T (halo en altas luces), grano, fecha impresa; solo JPG, DNG sin cambios
- **Enmascarado de píxeles calientes en cámara (en tarjeta)**: tapa puesta, ISO 400, 1/30 s, 3 DNG y detección desde el menú; los píxeles calientes evidentes se guardan en `PIXMAP.BIN` en la raíz de la SD, hasta 4.096 puntos. La reparación usa interpolación con la rutina oficial, en DNG y JPG, solo en fotos posteriores a la detección. No toca la tabla de fábrica ni la calibración; borrar el archivo o formatear la tarjeta lo desactiva, y el archivo debe acompañar a la tarjeta. Una nueva detección sobrescribe la tabla anterior; si las fotos no cumplen, se conserva la anterior. Solo puntos sueltos, no líneas
- **Vista previa rápida** en reproducción
- **Cinco objetivos nuevos** en la tabla: Noctilux 50 f/1.2 reedición 11686, Summilux 35 f/1.4 aro de acero 11301, APO-Summicron 35 f/2 11699, Noctilux 35 f/1.2 11635, Summicron 66 f/2 11099

Los interruptores de imagen están en «Ajustes de imagen» y «Simulación de película», se recuerdan al apagar y apagados equivalen al oficial; salvo el enmascarado, siguen los perfiles de usuario.

## Descarga e instalación

Descarga: [Releases](https://github.com/LiJianle/leica-m9/releases)

Comprobar antes que el menú muestra 1.216; si no, instalar primero el 1.216 oficial. Archivo en la raíz de la SD (nombre sin cambiar, un solo .UPD en la tarjeta), batería llena, encender y confirmar, unos 3 minutos sin apagar ni retirar la tarjeta; borrar el archivo después. Para volver, instalar el 1.216 oficial igual.

## Riesgo

Modifica el código principal; si la cámara no arranca, se pierde la actualización por SD y solo queda servicio técnico o interfaz de depuración. Verificado por el autor solo en M9; M9-P/M-E son casos de usuarios; M9 Monochrom sin probar, no recomendado.

## Proyectos relacionados

- [Firmware de película Leica-M-FilmLab](Leica-M-FilmLab.md)
- [Reparación de defectos en cámara M9: dos métodos](../02-herramientas-reparacion/reparacion-defectos-en-camara.md)
