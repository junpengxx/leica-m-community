<p align="center"><a href="../../03-指南与自查/M-Monochrom使用要点.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/m-monochrom-guide.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# M Monochrom (CCD original): qué la hace distinta

> Modelo：M9 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: M Monochrom, MM, blanco y negro, matriz Bayer, filtros B/N, filtro amarillo, filtro naranja, filtro rojo, filtro verde, altas luces quemadas, ISO 10000

**En resumen: La MM no es «el modo blanco y negro de la M9»: su sensor no tiene filtros de color en absoluto. Ganas nitidez e ISO alto utilizable; a cambio, la información de color se pierde para siempre y las altas luces quemadas se pierden de verdad.**

## Qué cámara es

Presentada el 10 de mayo de 2012, la M Monochrom es la versión en blanco y negro de la plataforma M9: mismo cuerpo, mismo CCD de formato completo de 18 MP (5212×3468), mismo visor y controles, n.º de pedido 10760 (negra). El nombre oficial de Leica es simplemente «M Monochrom», sin número Typ como los modelos posteriores; en anuncios de segunda mano y en la comunidad se escribe M9 Monochrom o MM, y algunos la etiquetan Typ 220 (la idea de que comparte el número de tipo con la M-E no está confirmada en documentos oficiales: por verificar). No la confundas con la M Monochrom (Typ 246) de 2015: es una cámara CMOS de 24 MP con Live View, otra máquina.

El riesgo de corrosión es el mismo que en la M9: haz la prueba del cielo antes de comprar de segunda mano, ver [Familia M9: comprobación de corrosión del CCD](corrosion-ccd.md). El firmware es una línea propia (archivos .upm, última versión 1.022); los .upd de la M9 no sirven, ver [Descargas de firmware](../01-firmware/firmware-oficial.md).

## Sin matriz Bayer: qué significa

En la M9 cada píxel está tras un filtro rojo, verde o azul (la matriz Bayer), así que cada píxel registra un solo color y el software interpola el resto (demosaicing). La MM elimina por completo esa capa de filtros de color (el filtro de corte infrarrojo permanece; sin filtro de paso bajo, igual que la M9), de modo que cada píxel registra un valor de luminancia real. Tres consecuencias directas:

- **Sin información de color**: el archivo nace en escala de grises. No hay balance de blancos que ajustar después ni canales de color que mezclar. Para cambiar cómo se relacionan en brillo el cielo azul, los labios rojos y las hojas verdes, hay que usar un filtro de color delante del objetivo antes de disparar (ver abajo): después no se puede cambiar.
- **Llega más luz al sensor**: sin filtros que absorban luz, la sensibilidad es aproximadamente un paso mayor: ISO base 320 (M9: 160), máximo 10000 (M9: 2500).
- **Sin interpolación**: cada píxel es medido, así que el detalle no se suaviza con el demosaicing ni el ruido se reparte a los píxeles vecinos por un algoritmo.

## Resolución y nitidez: mismos megapíxeles, más detalle

La MM y la M9 tienen ambas 18 MP y las mismas dimensiones de archivo, pero el poder de resolución real es claramente mayor. La afirmación de Leica en el lanzamiento fue «100 % más nítida que el blanco y negro de una cámara de color comparable»: eso es marketing. Una medición independiente (Erwin Puts, mismo objetivo y condiciones frente a la M9-P) encontró que la resolución límite pasa de unas 53 a unas 68 pares de líneas/mm, aproximadamente un cuarto más. En la práctica los bordes son limpios, la textura fina (pelo, tejidos, arquitectura lejana) se mantiene nítida sin dientes de sierra y la vista al 100 % aguanta bien (experiencia de la comunidad). Como en la M9 no hay filtro de paso bajo, los patrones regulares aún pueden dar moiré, pero nunca en color.

## Rango ISO y comportamiento a ISO alto

- **ISO 320–10000** en pasos de 1/3, más un ajuste Pull 160. El Pull 160 es en realidad ISO 320 con un paso extra de exposición y luego oscurecido, lo que cuesta aproximadamente un paso de margen en altas luces; para diafragmas abiertos con mucha luz usa un filtro ND (experiencia de la comunidad; misma lógica que el Pull 80 de la M9).
- **320–1250**: muy limpio, úsalo sin pensar. **2500**: sigue muy limpio, con solo un toque de ruido monocromo fino en las sombras; varios análisis encontraron que se parece aproximadamente al ISO 320 de la M9. **5000**: el ruido se ve pero recuerda al grano fino de película; la mayoría lo usa a gusto. **6400–10000**: el ruido en sombras y la pérdida de rango dinámico son evidentes, y 10000 es un ajuste de emergencia; la ventaja es que el ruido es solo de luminancia en todos los ajustes, sin ruido de color, así que se ve mucho más limpio que el ISO alto de la M9 convertido a blanco y negro (experiencia de la comunidad).
- Un techo de ISO automático de 2500 (conservador) a 5000 (prioridad a la noche) es una configuración habitual (experiencia de la comunidad). A ISO alto no levantes mucho las sombras después: ahí viven el ruido y las bandas; expone bien el sujeto desde el principio.

## Filtros blanco y negro: las relaciones tonales se deciden en el objetivo

Una regla: un filtro aclara los colores parecidos a él y oscurece los opuestos. Sin canales de color en el archivo, es la única manera de controlar cuánto brilla un color dado en blanco y negro, y hay que montarlo antes de la foto.

| Filtro | Efecto típico | Coste de exposición (aprox.) |
|---|---|---|
| Amarillo | Oscurece un poco el cielo azul, las nubes destacan, reduce la neblina; suave con la piel. El de llevar siempre puesto | ~1 paso |
| Naranja | Oscurece más el cielo y da más contraste a las nubes; arquitectura y roca ganan relieve | ~1,3 pasos |
| Rojo | El cielo va casi a negro, nubes dramáticas, el follaje se oscurece; la piel puede quedar demasiado pálida | ~3 pasos |
| Verde | El follaje se aclara; el cielo azul y los rojos (labios, imperfecciones) se oscurecen. Para vegetación y algunos retratos | ~2 pasos |

La MM mide TTL (a través del objetivo), así que la cámara compensa en gran medida el filtro automáticamente: no hace falta compensación manual. Solo con el rojo profundo dicen algunas fuentes que la medición se desvía y hace falta aproximadamente +1 paso extra; las fuentes no coinciden, así que con filtro rojo haz una foto de prueba y mira el histograma primero (experiencia de la comunidad). La pérdida de luz es real: un filtro amarillo se come aproximadamente un paso, devolviendo la ventaja de sensibilidad de la MM, así que con poca luz quita el filtro y gasta ISO en su lugar.

## Exposición y altas luces: quemado es quemado

Es la mayor diferencia de manejo frente a una cámara de color. En un sensor de color, las altas luces quemadas suelen significar que un canal se ha saturado mientras los otros dos aún guardan datos que la posproducción puede recuperar en parte. La MM tiene un único canal de luminancia: cuando un píxel se satura es blanco puro, y ningún deslizador del DNG lo devuelve. Sumado al escaso margen en altas luces del CCD, cielos, paredes blancas y brillos en la piel se queman con facilidad.

Puntos prácticos (experiencia de la comunidad):

- **Subexponer antes que sobreexponer**: con luz de alto contraste, marca −1/3 a −2/3 EV para proteger las altas luces. Los tonos medios y las sombras guardan mucha información, y levantarlos después cuesta mucho menos que perder las altas luces. La medición sigue siendo la ponderada al centro de la M9: «sujeto claro suma, sujeto oscuro resta» sigue valiendo, ver [Exposición y medición](exposicion-medicion.md).
- **Usa el histograma RAW y los avisos de recorte**: el histograma de la MM se basa en los datos brutos (sin influencia del balance de blancos ni de la vista previa, un punto que Leica destacó en el lanzamiento), así que un montón pegado a la pared derecha es recorte real; el cuerpo también tiene avisos de recorte en altas luces y sombras más finos que la M9. Revisa la primera foto, no al final de la serie.
- El brillo de la pantalla no es fiable; juzga la exposición por el histograma (igual que en la M9).

## Posproducción DNG, lo específico del blanco y negro

Solo lo que difiere de un RAW en color; aquí no va el flujo general de edición.

- **Sin balance de blancos ni mezcla de canales**: los deslizadores de balance de blancos no hacen nada útil en un archivo MM (no hay color en él) y los pesos de canal de un panel de conversión a blanco y negro no existen. Lo que puedes ajustar es exposición, curvas, contraste y brillo local: así que la elección de filtro y la exposición deciden casi toda la foto, y la posproducción es «imprimir», no volver a mezclar colores.
- **El contraste, la nitidez y el virado en cámara (sepia / frío / selenio, dos intensidades cada uno) solo afectan al JPEG**; el DNG siempre guarda los datos originales (lo dice el manual). Disparando DNG+JPEG, pon el JPEG con un virado que te guste como vista previa y guarda el DNG para el trabajo serio.
- **Los archivos DNG ocupan unos 36 MB** (sin comprimir). Las primeras hojas de datos oficiales también imprimían una línea de «18 MB comprimido», que entra en conflicto con los datos técnicos del manual (solo 36 MB sin comprimir) y con las pruebas prácticas; si existe opción de compresión está por verificar: comprueba el menú de tu cámara y calcula el espacio de la tarjeta a 36 MB por foto.
- **Enfoca (nitidez) con moderación**: sin la suavidad del demosaicing, la nitidez por defecto suele bastar; si te pasas aparecen primero los bordes blancos. La reducción de ruido es solo de luminancia, y muchos propietarios conservan el grano de ISO alto tal cual (experiencia de la comunidad).
- Lightroom y Nik Silver Efex Pro 2 venían incluidos con la cámara en su lanzamiento; los reveladores RAW actuales abren los DNG de la MM directamente.

## Frente a convertir un archivo M9 a blanco y negro

| | M Monochrom | M9 en color, convertido después |
|---|---|---|
| Información de color | Ninguna, irreversible | Se conserva; remezcla libre o salida en color |
| Control tonal | Filtro físico antes de la foto | Mezcla de canales después, pruebas ilimitadas |
| Detalle / nitidez | Cada píxel medido; claramente más nítida a igualdad de megapíxeles | Interpolación por demosaicing; detalle algo más suave |
| ISO | 320–10000, limpio a 2500, sin ruido de color | 160–2500, ruido de color evidente por encima de 800 |
| Altas luces quemadas | Un solo canal; lo recortado se pierde | Los canales no saturados suelen permitir recuperación parcial |
| Libertad en posproducción | Baja: exposición y curvas | Alta: mezcla de color y balance de blancos ajustables |

En una frase: si sabes que solo disparas en blanco y negro y quieres el detalle y el ISO alto, elige la MM; si quieres conservar la opción del color y decidir la mezcla en blanco y negro después, convertir archivos M9 es más flexible.

## Notas

- El ISO base 320 con un objetivo luminoso a pleno sol se queda sin velocidad enseguida (máximo 1/4000); un filtro ND gana al Pull 160.
- Los filtros rojo y naranja redistribuyen los tonos, así que vuelve a mirar el histograma tras montarlos en vez de fiarte de tus compensaciones sin filtro.
- El firmware es solo .upm (última versión 1.022), no intercambiable con los .upd de la M9; el firmware comunitario FilmLab tiene una versión MM con cuatro aspectos de película en blanco y negro, ver [Leica-M-FilmLab](../01-firmware/Leica-M-FilmLab.md).

## Errores frecuentes

- **«Puedo recuperar el color / remezclar tonos después»**: no puedes. El sensor nunca registró color; ningún programa lo inventa.
- **«Mismos 18 MP que la M9, misma nitidez»**: mismo número de píxeles, pero medidos frente a interpolados: el poder de resolución medido es aproximadamente un cuarto mayor.
- **«Las altas luces quemadas vuelven con un deslizador»**: un canal único saturado no guarda datos que recuperar; protege las altas luces al disparar.
- **«Pull 160 es un ISO bajo más limpio»**: sobreexpone un paso y oscurece, así que el margen en altas luces es menor, no mayor.
- **«Los filtros necesitan compensación manual»**: la medición TTL compensa automáticamente; solo el rojo profundo merece una foto de prueba.
- **«El firmware/accesorios de la Typ 246 sirven»**: la 246 es otra cámara CMOS; su firmware es completamente aparte.

## Fuentes

- Comunicado de lanzamiento y datos técnicos de Leica (10 de mayo de 2012; ISO 320–10000/Pull 160, 5212×3468, histograma RAW, virados): https://www.dpnow.com/articles/8682/
- Leica Wiki (L-Camera-Forum): datos técnicos de la M Monochrom, n.º de pedido 10760 https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M_Monochrom&oldid=38646
- DPReview: sin matriz Bayer, altas luces irrecuperables, cómo funciona Pull 160, DNG de ~34,7 MB https://www.dpreview.com/reviews/6230855503/leica-m-monochrom/
- Análisis de Red Dot Forum: aspecto a ISO 2500/6400, Pull 160 cuesta un paso de rango dinámico https://www.reddotforum.com/content/2012/05/leica-m-monochrom-review-529/
- Análisis de Amateur Photographer: mismo CCD KAF-18500 sin filtros de color, ISO base 160→320 https://amateurphotographer.com/review/leica-m-monochrom/
- Mediciones de Erwin Puts: resolución límite ~53 pares de líneas/mm (M9-P) frente a ~68 (MM) https://photo.imx.nl/camera/Leica-camera/
- La Vida Leica: efectos de los filtros B/N y factores de exposición, notas sobre medición TTL https://lavidaleica.com/content/using-filters-bw-photography
- Børge Indergaard, prueba práctica: cambios reales de exposición con filtros amarillo/naranja/rojo en la MM https://indergaard.net/2012/12/18/leica-m-monochrom-and-color-filters/?replytocom=1195
- Informe de campo de Ashwin Rao: las altas luces se queman fácil, −1/3 a −2/3 EV para protegerlas https://www.stevehuffphoto.com/2012/09/24/new-york-city-seen-through-the-leica-m-monochrom-a-review-by-ashwin-rao/
- Manual de la M Monochrom (contraste/nitidez/virado solo afectan al JPEG): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0120
