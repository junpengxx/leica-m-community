<p align="center"><a href="../../03-指南与自查/曝光与测光.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/exposure-metering.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Exposición y medición en la M9

> Modelo：M9 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: medición ponderada al centro, compensación de exposición, histograma, bloqueo de medición, rango ISO utilizable, rasgos del DNG

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD), pero léela en dos mitades.** El principio de medición, el bloqueo de medición y la compensación valen para las cuatro (todas con medición ponderada al centro muy marcada). Diferencias: los tramos de ISO utilizable, el histograma RGB, el ruido de color, el balance de blancos y los pasajes sobre color de abajo valen solo para los modelos en color (M9 / M9-P / M-E, ISO 160–2500, pull 80). La M Monochrom va de ISO 320 a 10000 (pull 160), no tiene color ni balance de blancos y su histograma es de luminancia: no copies sus tramos de ISO alto de los modelos en color.

**En resumen: La M9 solo tiene medición ponderada al centro, muy marcada; nada de medición inteligente moderna. Recuerda: «sujeto claro, suma; sujeto oscuro, resta», mide primero sobre el sujeto y luego encuadra.**

## Antecedentes

La M9 ofrece prioridad de apertura (A) y exposición manual. La medición es TTL ponderada al centro, sobre las láminas claras de la primera cortinilla; el manual dice que es «fuertemente ponderada al centro: en esencia solo una zona central se calibra a un gris medio». No reconoce caras, cielos ni contraluces: ese juicio es tuyo.

## Cómo mide: la cámara solo conoce el gris 18 %

El fotómetro se calibra a una reflectancia del 18 % (gris medio): supone que el centro tiene un brillo medio y expone en consecuencia. Centro sobre una pared blanca: sale gris (subexpuesta). Centro sobre un abrigo negro: sale gris (sobreexpuesto).

De ahí la regla: sujeto más claro que el gris medio (nieve, paredes blancas, ropa clara en el centro), suma compensación; sujeto más oscuro (ropa negra, fondo oscuro), resta. No hay una cifra fija: empieza en ±0,7–1,3 EV y mira el histograma (experiencia de la comunidad).

## Tres formas de trabajar

**Bloqueo de medición (modo A)**: apunta el centro del visor al sujeto o a una zona de brillo medio, pulsa el disparador hasta el segundo punto para bloquear (aparece un punto rojo sobre las cifras), mantén, reencuadra y dispara. Ojo: cambiar la apertura tras bloquear no cambia la velocidad bloqueada y expondrá mal; con el disparo Soft el bloqueo no está disponible.

**Compensación de exposición**: ±3 EV en pasos de 1/3 EV, por menú, o con el dial tras activar ese método (o dial+disparador) en Exp. comp. setup del menú. Se mantiene hasta que la cancelas: olvidarla es la causa clásica de una serie entera sobreexpuesta.

**Exposición manual**: fija apertura y velocidad con las flechas/punto LED del visor. Con luz estable (interiores, calle nublada) una exposición manual fija es más predecible que el modo A saltando entre fotos (experiencia de la comunidad).

## Cómo leer el histograma

En reproducción, INFO muestra el histograma RGB. Pegado a la pared derecha: altas luces quemadas sin detalle; a la izquierda: negros aplastados. El CCD de la M9 tiene poco margen en altas luces: vale más subexponer un poco para protegerlas que sobreexponer, porque lo quemado no se recupera ni del DNG (experiencia de la comunidad).

El brillo de la pantalla no es fiable: que se vea oscura al sol no significa subexposición. Fíate del histograma. Al ampliar en reproducción, el histograma se recalcula para la zona mostrada, útil para revisar solo el sujeto.

## Diferencia con la medición moderna

Las cámaras modernas usan medición matricial con detección de escenas y caras y resuelven el contraluz solas. La M9 no tiene nada de eso: un retrato a contraluz con el centro claro subexpondrá la cara salvo que bloquees la medición en la cara o sumes compensación.

La ventaja es la previsibilidad total: el mismo brillo central da siempre la misma exposición. Cuando «centro en X, sumo/resto Y» se vuelve hábito, la exposición es más estable que con medición inteligente (experiencia de la comunidad).

## Rango ISO utilizable (discusión de la comunidad, recopilada)

Aquí no va el flujo general de posproducción; esto es el consenso de años de discusión en la comunidad, reunido en un solo sitio. Cada cuerpo, la temperatura y la versión del software afectan cómo se ve el ruido: estos niveles son un consenso aproximado, no cifras oficiales.

- **El ISO es solo 160–2500** en pasos de 1/3 (más un 80 forzado, con menos margen en altas luces; solo para diafragmas abiertos con mucha luz).
- **160–320**: lo más limpio, mejor color y detalle, la elección diaria. **640**: sigue limpio, el techo que la mayoría deja puesto. **800**: el ruido se hace visible, primero ruido de color en las sombras; utilizable si la exposición es precisa. **1250–1600**: ruido y pérdida de color evidentes; unos paran en 800 y otros llegan a 1600, según el tamaño de salida y la tolerancia. **2500**: mucho ruido de color y bandas, solo emergencia; pasar a blanco y negro se ve mucho mejor y es el rescate habitual de la comunidad (experiencia de la comunidad).
- **ISO automático**: techo en 640 u 800 y velocidad mínima según la focal (p. ej. 1/60 para 35 mm) es la configuración diaria de la mayoría (experiencia de la comunidad). Con poca luz, abre primero el diafragma y aprovecha que la telemétrica no tiene golpe de espejo para disparar a pulso más lento, y luego sube el ISO; no cierres el diafragma buscando profundidad de campo a ISO alto y acabes con ruido más desenfoque.
- **Lo que decide el ruido es cuánta luz dejas entrar**: menos luz de diafragma y velocidad, más ruido; el número ISO no crea luz. Exponer bien importa más que mantener el ISO bajo.
- **Subexponer y empujar ≈ ISO alto**: hay pruebas de que por encima de ISO 640, subexponer a ISO menor y empujar en posproducción da una calidad parecida a disparar directo a ISO alto, protegiendo las altas luces; el coste es una vista previa casi negra, histograma inútil y más riesgo de bandas y dominantes al empujar 3–4 pasos (experiencia de la comunidad). Lo seguro: expone bien primero y sube el ISO a 800–1250 si hace falta; subexpone un paso a propósito solo para proteger altas luces o en emergencias, no como rutina.
- **Levantar mucho las sombras trae bandas** (banding): el rango dinámico del CCD queda por debajo del CMOS moderno; las altas luces quemadas casi no se recuperan y subir mucho las sombras trae ruido y rayas horizontales/verticales. Pruebas en foros: revisar mientras la tarjeta aún escribe, algunas tarjetas SD y el estado de la batería pueden empeorar las bandas; disparar foto a foto y esperar a que termine de escribir ayuda (experiencia de la comunidad, no una conclusión oficial). Las exposiciones largas (manual: desde 1/30 s aprox., según otros ajustes) activan un fotograma oscuro de igual duración para reducir ruido y tardan el doble; es normal. Más lento que 2 s, la pantalla muestra el aviso de reducción de ruido en curso. Si las bandas aparecen siempre a ISO bajo con exposición correcta, no es un problema de ISO alto: mira [errores comunes](errores-comunes.md).
- **Orden de reducción de ruido**: el ruido a ISO alto es sobre todo de color; trata primero el ruido de color y luego el de luminancia, sin borrar el detalle de una pasada (experiencia de la comunidad).

## DNG frente a un RAW normal

DNG es el formato RAW abierto de Adobe, y la M9 escribe DNG directo de la cámara (5212×3472, ~18 MP): a diferencia de los RAW propietarios no depende del software del fabricante ni necesita conversión previa. Elige sin comprimir (~36 MB) o con compresión ligera (~18 MB, no lineal); hay opiniones divididas sobre el coste de calidad de comprimir: para trabajo importante, sin comprimir. Disparando DNG+JPEG, el JPEG sirve de vista previa y para compartir rápido; para trabajo serio guarda el DNG, porque el balance de blancos y la exposición se ajustan desde los datos brutos, donde el JPEG pierde mucho más.

Una línea sobre editores: Lightroom, Capture One y otros abren el DNG de la M9 directamente (Lightroom venía con la cámara); elige el que te convenga y mantén un mismo flujo por serie (experiencia de la comunidad). Ojo: los perfiles .dcp de Adobe no los lee Capture One; comprueba para qué programa es un perfil de color M9 que descargues. Cómo editar en concreto no se enseña aquí.

Rasgos del archivo M9 en sí (experiencia de la comunidad):

- **Sin filtro AA, color saturado**: el detalle es nítido pero las texturas de alto contraste (tejidos, arquitectura) pueden dar moiré; rojos y azules son intensos y la piel se enrojece con luz cálida, parte de por qué la gente compra la M9. Añade poca o ninguna saturación, usa intensidad en vez de saturación, controla el rojo aparte si se quema, y evita filtros fuertes o preajustes de cámaras modernas si quieres mantener el carácter M9; basta con ajustes pequeños.
- **El balance de blancos automático deriva con tungsteno/luz mixta**, pero en DNG se puede cambiar después sin pérdida, así que no te preocupes al disparar.
- **Los objetivos Leica codificados ya se corrigen en la cámara** (viñeteo y dominante de color); los de terceros o adaptados necesitan elegir a mano el perfil más cercano en el software (ver [adaptadores y objetivos de terceros](adaptadores-objetivos-terceros.md)).

## Notas

- En modo A la cámara elige la velocidad: vigila velocidades demasiado lentas para disparar a pulso; un techo de ISO automático ayuda (ver «Rango ISO utilizable» arriba).
- Contraluz, escenario y nieve: revisa el histograma en la primera foto, no al final de la serie.

## Errores frecuentes

- Esperar que la M9 detecte el contraluz: no lo hace; un centro claro subexpone todo.
- Dejar la compensación puesta para la siguiente serie.
- Juzgar la exposición por el brillo de la pantalla y no por el histograma.
- Cambiar la apertura tras bloquear la medición esperando que la velocidad siga: no sigue.

## Fuentes

- [Datos técnicos Leica M9/M9-P (PDF oficial)](https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf)
- [Manual de instrucciones M9 (bloqueo y compensación)](https://manualzilla.com/doc/7016181/leica-m9-instruction-manual)
- [Foro GetDPI: ISO 800 frente a 640 en la M9, discusión de subexponer y empujar](https://www.getdpi.com/forum/index.php?threads/leica-m9-iso-800-vs-640.42690/)
- [Jim Kasson: pruebas de subexposición progresiva en la M9](https://blog.kasson.com/the-last-word/leica-m9-progressive-underexposure-examples/)
- [L-Camera-Forum: pruebas de bandas y ruido en la M9](https://www.l-camera-forum.com/topic/188757-m9-banding-and-noise-issues-are-gone/page/5/)
- Manual de la M Monochrom, datos técnicos (medición ponderada al centro; ISO 320–10000, pull 160): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0166
