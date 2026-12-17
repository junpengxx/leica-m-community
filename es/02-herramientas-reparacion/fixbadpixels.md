<p align="center"><a href="../../02-工具与修复/FixBadPixels后期修复.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/fixbadpixels.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# FixBadPixels, reparación en posproducción [herramienta M9]

> Modelo：M9 ｜ Tipo：Herramientas y reparación

[Volver a herramientas de reparación](README.md) ｜ [Volver al inicio](../README.md)
Palabras clave: reparación de píxeles muertos, columna defectuosa, línea vertical, posproducción, DNG, fotos ya hechas

En una línea: repara fotos que **ya has hecho**: escribe las coordenadas
del píxel muerto / la columna defectuosa en el DNG, y Lightroom / Camera
Raw interpola sobre ellas al abrir el archivo. No toca la cámara, así que
el riesgo es bajo.

| Elemento | Detalle |
|---|---|
| Autor | Eric Chan (ingeniero de Adobe Camera Raw, nombre en foros: madmanchan) |
| Publicación original | Documentación: https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.pdf · Descarga: https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.zip (v1.0, 2012-02-16) |
| Licencia | Herramienta gratuita; la publicación original no indica una licencia concreta. Este archivo solo incluye una presentación y los enlaces originales, y no redistribuye el archivo |
| Tipo | Reparación en posproducción (trabaja sobre archivos DNG ya fotografiados, no toca la cámara) |
| Se aplica a | Archivos DNG de cuerpos CCD como la M9; solo Mac (Intel de 64 bits, probado en la época de Snow Leopard / Lion; si funciona en macOS moderno está por verificar) |

## Presentación en lenguaje sencillo

Un píxel muerto en un sensor CCD es más que un punto brillante en la foto:
por la forma en que un CCD lee la imagen, a menudo se arrastra hasta
formar una línea vertical completa (una columna defectuosa).

Hay dos maneras de tratar los píxeles muertos; conviene saber cuál necesitas:

- **Enmascarado en cámara** (p. ej. la [herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md) recogida aquí):
  escribe las coordenadas del defecto en la cámara para que las fotos
  futuras lo eviten. Cubre las **fotos que hagas a partir de ahora**; no
  puede salvar las ya hechas, y modifica datos dentro de la cámara, así
  que el riesgo es alto.
- **Reparación en posproducción** (este FixBadPixels): trabaja en tu
  ordenador sobre archivos DNG que **ya has fotografiado**, sin tocar la
  cámara. Si fotos antiguas tienen una línea defectuosa, o no quieres
  arriesgarte con el enmascarado en cámara, empieza por aquí.

Cómo funciona, en palabras sencillas: no reescribe los datos de píxeles de
la foto. Escribe en el archivo DNG una instrucción de corrección «estas
coordenadas están defectuosas» (el opcode FixBadPixelsList de DNG 1.3).
Cuando Lightroom / Camera Raw abre después ese DNG, sigue la instrucción e
interpola sobre el píxel muerto / la columna defectuosa usando los píxeles
vecinos. Los datos originales de la imagen quedan intactos: es como una
nota de parche adjunta al archivo.

Un apunte: los píxeles calientes aislados suelen eliminarse automáticamente
cuando Lightroom / Camera Raw abre un DNG (consenso de la comunidad), así
que para esos quizá no necesites ninguna herramienta. Una columna
defectuosa arrastrada en forma de línea es lo que el mapeo automático no
puede resolver: ahí es donde entra esta herramienta, o el enmascarado en
cámara.

Para quién es: para quien quiera rescatar fotos ya hechas con una línea
vertical fija o píxeles muertos, o cuyo cuerpo tenga defectos pero prefiera
no modificar datos dentro de la cámara por ahora. No hace falta saber
programar, pero sí encontrar coordenadas de píxel (pasos abajo) y tener un Mac.

## Cómo usarla

1. **Encuentra las coordenadas**: arrastra un DNG que muestre la línea
   defectuosa / el píxel muerto sobre MakeDiagnostic, en el paquete de la
   herramienta; generará un TIFF de diagnóstico. Abre ese TIFF en
   Photoshop u otro editor que lea coordenadas de píxel, amplía al 100 %,
   localiza el defecto y anota las coordenadas de píxel (X, Y) de sus
   esquinas superior izquierda e inferior derecha.
2. **Escribe la instrucción**: arrastra el DNG que quieres reparar sobre
   FixBadPixels e introduce las coordenadas en el diálogo que aparece
   (X,Y superior izquierda y X,Y inferior derecha); escribe un DNG aparte con sufijo `_fixed` y no modifica el original.
3. **Por lotes**: los defectos están en posiciones fijas en el mismo
   cuerpo, así que solo buscas las coordenadas una vez; arrastra muchos
   archivos DNG juntos para procesarlos de una vez.
4. **Comprueba**: abre un DNG procesado en Lightroom / Camera Raw y
   verifica que la línea defectuosa ha desaparecido.

## Notas

- **Haz copia de seguridad de los DNG originales primero**: según el
  autor escribe un archivo `_fixed` aparte, no modifica el original ni
  los datos de píxeles; aun así guarda una copia intacta antes de
  procesar por lotes.
- Solo DNG; JPEG / TIFF no son compatibles. La M9 dispara DNG de forma
  nativa, justo lo necesario; los RAW de otros formatos pueden convertirse
  antes con Adobe DNG Converter.
- Solo Mac, y es una herramienta de 2012 (Intel de 64 bits, probada en la
  época de Snow Leopard / Lion). Si funciona en macOS moderno
  (especialmente en máquinas con Apple silicon) está por verificar; si no
  arranca, prueba con un Mac antiguo o una máquina virtual, o toma la vía
  del enmascarado en cámara.
- Acierta con las coordenadas: asegúrate de que las unidades de la regla
  sean píxeles antes de leer los números en la imagen de diagnóstico; unos
  pocos píxeles de error y la reparación cae en el sitio equivocado.
- Repara archivos, no la cámara: las fotos nuevas seguirán mostrando la
  línea defectuosa y cada lote necesitará procesamiento. Para una solución
  permanente hace falta el enmascarado en cámara o un servicio de reparación.

## Proyectos relacionados

- [Herramienta de reparación de píxeles calientes / líneas defectuosas de la M9](M9-reparacion-pixeles.md): Arreglar la foto o la cámara: esta cubre las fotos ya hechas, aquella las futuras

## Copyright

Esta herramienta es obra de Eric Chan; el copyright es del autor, que la
describe como herramienta gratuita en la publicación original. Esta página
es una presentación de la comunidad; descarga desde el enlace original del
autor. Si el autor quiere reclamar, actualizar o retirar esta ficha, que
contacte con los mantenedores.
