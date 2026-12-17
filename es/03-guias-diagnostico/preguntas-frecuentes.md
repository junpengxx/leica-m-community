<p align="center"><a href="../../03-指南与自查/常见问题.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/faq.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# 08 · Preguntas frecuentes de la M9

> Modelo： Familia M9 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: preguntas frecuentes, dudas comunes, firmware más reciente, SDXC, corrosión

Las preguntas más habituales de quien empieza, unas frases por respuesta,
con los detalles enlazados a las guías de este repositorio. «Experiencia
de la comunidad» marca conclusiones de usuarios a lo largo del tiempo, no
la posición oficial de Leica; «por verificar» marca afirmaciones que este
repositorio no ha confirmado: no las des por seguras.

## Firmware

**¿Cuál es el firmware más reciente?**
Hecho: el 1.216 (2017-11-29), para la M9 / M9-P / M-E; no hay una
versión oficial posterior. Descargas y versiones de firmware de la M9:
[01-firmware](../01-firmware/firmware-oficial.md).

**¿Dónde descargo el firmware?**
Hecho: comprobado el 2026-12-11, la zona oficial de descargas de Leica
sigue ofreciendo el 1.202 / 1.210 / 1.216; prefiere la web oficial. Los
enlaces están en [01-firmware](../01-firmware/firmware-oficial.md) y
[07-enlaces](../05-enlaces/README.md).

**¿Cómo actualizo?**
Sigue los [pasos para actualizar el firmware](actualizar-firmware.md);
lleva unos 3 minutos: batería llena, archivo de firmware en la carpeta
raíz de la tarjeta SD, encender, esperar el aviso y confirmar la versión.
Hecho: los ajustes vuelven a los valores por defecto después (carpeta,
numeración de archivos y perfiles de usuario se reinician); no apagues ni
retires la batería a mitad de la actualización.

**¿Puedo volver a un firmware anterior?**
Por verificar: las instrucciones oficiales de Leica solo describen la
actualización y no prometen poder bajar de versión. Hay informes de la
comunidad de volver atrás, pero que sea seguro en todos los cuerpos no
está confirmado aquí; sin un motivo claro, no bajes de versión: busca
antes informes probados de tu modelo exacto en los foros.

**¿Qué es el 1.204 del que se habla en los foros?**
Versión de la comunidad: el 1.204 lo instalaban los talleres al sustituir
sensores CCD; nunca fue una descarga pública y no está confirmado
oficialmente. No sirve para saber si un sensor fue sustituido; consulta
la sección de corrosión más abajo y [01-firmware](../01-firmware/firmware-oficial.md).

**¿Hay firmware modificado para color de película directo de cámara?**
Sí: consulta [02-firmware-comunitario](../01-firmware/README.md):
firmware con aspecto de película de autores de la comunidad, presentado
aquí con enlaces a los propios repositorios de los autores. El flasheo
conlleva riesgo; prepara primero el firmware oficial y confirma los
modelos admitidos y el método de vuelta atrás del autor antes de flashear.

## Corrosión (delaminación del CCD)

**¿Qué es el problema de corrosión?**
Hecho: en la M9 / M9-P / M-E / M Monochrom (versión CCD), el
recubrimiento del cristal protector del sensor puede corroerse y dejar en
las fotos pequeñas manchas con halo blanco, más visibles con aberturas
pequeñas. Leica lo reconoció públicamente a finales de 2014 y anunció un sensor
mejorado a mediados de 2015; las sustituciones en servicio pasaron
entonces a la versión mejorada. Detalles:
[comprobación de corrosión del CCD](corrosion-ccd.md).

**¿Cómo compruebo la corrosión?**
Con el ISO más bajo y una abertura pequeña (f/16 o f/22), fotografía el
cielo o una pared clara desenfocada y busca ampliado al 100 % en un
ordenador manchas con halo de borde blanco; los puntos oscuros suelen ser
polvo y desaparecen al limpiar, las manchas de corrosión permanecen.
Pasos: [comprobación de corrosión del CCD](corrosion-ccd.md).

**¿Puede la versión de firmware demostrar que el sensor fue sustituido?**
No. Usa el CCD ID (regla práctica de la comunidad: ≥15 es la versión
mejorada) + la documentación de sustitución del vendedor + tu propia
prueba del cielo; lo que cuenta es el conjunto de las tres cosas. El CCD
ID está en el menú oculto; consulta
[cómo consultar el contador de disparos](contador-disparos.md).

**¿Y si encuentro corrosión?**
Hecho: la página oficial de reparación de Leica indica que este CCD está
descatalogado, que los sensores defectuosos ya no pueden sustituirse, que
en su lugar hay una oferta de recompra, y que las demás reparaciones aún
se aceptan por ahora (leído el 2026-12-11). Contacta primero con atención
al cliente de Leica para confirmar la política vigente; las vías de
contacto están en [07-enlaces](../05-enlaces/README.md). La sustitución
independiente del cristal protector es la otra vía; pregunta qué cristal
se monta, si la calibración está incluida y cuánto dura la garantía.

**¿Puedo limpiar el sensor de un cuerpo corroído?**
Experiencia de la comunidad: nada de limpieza húmeda, ni frotar fuerte,
ni bastoncillos adhesivos: puede desprenderse más recubrimiento corroído;
solo soplador para el polvo suelto. El orden normal de limpieza está en
[limpieza del sensor](limpieza-sensor.md).

## Tarjetas, batería y uso diario

**¿Puedo usar una tarjeta de 64 GB?**
No. Hecho: solo se admiten SD (≤2 GB) y SDHC (≤32 GB); la SDXC no se
reconoce. Consulta [elegir una tarjeta SD](tarjetas-sd.md).

**Tarjeta no reconocida, escritura lenta, cámara bloqueada: ¿qué miro primero?**
Prueba una tarjeta que sepas que funciona, una batería bien cargada y
reinicia; la mayoría de las «averías» son problemas de tarjeta y de
energía. Formatea la tarjeta en la cámara y no apagues ni retires la
tarjeta mientras la luz roja de escritura esté encendida. Comprobaciones
paso a paso: [errores comunes](errores-comunes.md).

**¿Qué batería debería comprar?**
Hecho: la BP-SCL1 (14464), cargador 14470; la BP-SCL2 es para la M240: no
la compres. Experiencia de la comunidad: las baterías originales de
segunda mano suelen ser existencias de hace años con la capacidad mermada;
pregunta antes por el año de producción y las devoluciones. Consulta
[batería y cargador](bateria-cargador.md).

**¿Dónde está el contador de disparos?**
No está en el menú normal: NumExposures, bajo Body Debug Data en el menú
oculto. Mira el número y apaga; no cambies los ajustes de calibración de
ese menú. Secuencia de teclas:
[cómo consultar el contador de disparos](contador-disparos.md).

**¿Cómo fecho un cuerpo u objetivo por su número de serie?**
Los números de cuerpo y de objetivo son sistemas separados; el resultado
es el año de asignación del lote, con un margen de ±1 año, no la fecha
exacta de producción. Los sitios están reunidos en
[consulta de número de serie](numero-de-serie.md); un número no
demuestra autenticidad, originalidad ni ausencia de reparaciones: recorre
igualmente la
[lista de comprobación de segunda mano](comprar-de-segunda-mano.md).

## Calidad de imagen, píxeles defectuosos y telémetro

**¿Y los píxeles calientes, puntos rojos o líneas verticales en las fotos?**
Distingue primero la corrosión de los píxeles muertos/líneas defectuosas:
puntos rojos/blancos en posición fija, peores con ISO alto y a veces
estirados en una línea vertical, apuntan a píxeles/líneas defectuosos. Las
herramientas son de dos tipos — reparación en posproducción y enmascarado
en cámara — con distintos niveles de riesgo; consulta
[03-herramientas-reparacion](../02-herramientas-reparacion/README.md) y la
[comprobación de corrosión del CCD](corrosion-ccd.md).

**¿Y si el parche telemétrico está desalineado?**
Usa primero la [comprobación del telémetro](comprobar-telemetro.md)
para distinguir error en infinito, error a corta distancia y
desalineación vertical, y cambia de objetivo para descartar el objetivo.
En la mayoría de los casos envíala a calibrar en lugar de girar tornillos
primero.

**Una pared blanca sale roja por un lado y cian por el otro: ¿está rota?**
Probablemente no. Hecho y experiencia de la comunidad: con angulares de
28 mm y menos, la luz de los bordes llega muy inclinada y el cuerpo
corrige según el modelo de objetivo, así que esta coloración (red edge)
es frecuente; una detección equivocada la agrava: corrígela primero, y
si persiste con el ajuste correcto puede ser inherente al diseño del
objetivo, quedando la posproducción.
Consulta [borde rojo](borde-rojo.md) y
[detección de objetivo y codificación 6-bit](deteccion-objetivo-6bit.md).

**¿Qué debo saber de la posproducción DNG?**
Hecho: la M9 dispara en DNG (comprimido o sin comprimir) y JPEG; el DNG
conserva mucho más margen para corregir exposición y color que el JPEG.
Experiencia de la comunidad: dispara DNG+JPEG en trabajos importantes — el
JPEG para juzgar el aspecto directo, el DNG como archivo maestro — y
mantén el ISO lo más bajo posible, porque el ruido a ISO alto crece
rápido. Las herramientas de estilo de color están en
[06-investigacion](../todos-los-proyectos.md).

**¿Hasta qué ISO se puede llegar?**
Hecho: el rango especificado es ISO 80–2500, con 160 como valor normal
más bajo (80 es un valor reducido por software). Experiencia de la
comunidad: 160–640 es la zona segura, el ruido sube claramente desde 800,
y de noche abrir el diafragma gana a subir el ISO; cuánto ruido aceptas es
personal.

## Diferencias entre modelos y elección de objetivo

**M9, M9-P o M-E: ¿cuál elijo?**
Hecho: las tres comparten sensor, calidad de imagen y firmware, y el
mismo riesgo de corrosión; difieren en aspecto, materiales y pequeños
detalles como la palanca de previsualización de encuadre y el puerto USB.
Elige por estado, estado del sensor y precio, no pagues mucho más por la
insignia; tabla comparativa en [M9 / M9-P / M-E](m9-m9p-me.md).

**¿En qué se diferencia la M9 de la M8 y la M10?**
Hecho: la M8 es una CCD de 10,3 MP en formato APS-H (recorte de unas
1,33×): el ángulo de visión hay que multiplicarlo, y en color suele
necesitar un filtro UV/IR externo; la M9 es una CCD de formato completo de 18 MP y no necesita
filtro UV/IR. La M10 es una CMOS de formato completo de 24 MP con visión
en directo, ISO alto y pantalla muy superiores, pero sin sensor CCD. La
elección es el carácter CCD de formato completo frente al rendimiento
moderno.

**¿Qué focal para un primer objetivo?**
Experiencia de la comunidad: 35 mm o 50 mm es el comienzo más seguro,
coincide con los dos pares de líneas de encuadre más usados del visor
(28/90, 35/135, 50/75) y mantiene el enfoque manual fácil de aprender. Los
angulares de 28 mm y menos necesitan el ajuste correcto de detección de
objetivo para evitar la coloración en los bordes, y de 90 mm en adelante
las líneas son pequeñas y enfocar cuesta más: evita ambos al principio.
Codificación y detección:
[detección de objetivo y codificación 6-bit](deteccion-objetivo-6bit.md).

**¿Funcionan objetivos antiguos y de otras marcas?**
La mayoría encaja, con excepciones: el manual indica que no pueden
usarse el Hologon 15 mm f/8, el Summicron 50 mm f/2 con ajuste de
aproximación ni el Elmar 90 mm f/4 retráctil de 1954–1968, y los
objetivos retráctiles nunca deben retraerse dentro del cuerpo (salvo el
actual Macro-Elmar-M 90 mm f/4). Sin codificación 6-bit, selecciona a
mano el modelo equivalente en el menú: con el modelo angular
equivocado, el viñeteado y la coloración salen mal a la vez. En angulares
de otras marcas, prueba el modelo original más cercano en focal y diseño
(experiencia de la comunidad). No pongas un filtro UV/IR de M8 en una M9;
puede causar dominantes de color.

**¿Tiene enfoque automático y visión en directo?**
No. Hecho: la M9 es una telemétrica de enfoque manual: se enfoca con el
parche y se encuadra con líneas, sin visión en directo ni vídeo. Decide
antes de comprar si esa forma de fotografiar te conviene; las
comprobaciones de compra están en la
[lista de comprobación de segunda mano](comprar-de-segunda-mano.md).

## Vías de reparación

**¿Dónde la reparo?**
Pregunta primero a atención al cliente de Leica: la página oficial dice
que las reparaciones que no son del sensor aún se aceptan por ahora, y los
cuerpos corroídos van por la política de recompra; las vías oficiales y
los directorios de reparadores independientes están en
[07-enlaces](../05-enlaces/README.md). Este repositorio no recomienda
talleres concretos; antes de enviar una cámara, confirma piezas,
calibración, garantía, precio total y plazo.

**¿Qué importa más al comprar de segunda mano?**
Tres cosas fijan el precio: corrosión del CCD, contador de disparos y
enfoque del telémetro; después recorre el resto (píxeles/líneas
defectuosos, visor, medición, tapa inferior, ranura de tarjeta, etc.).
Lista completa:
[lista de comprobación de segunda mano](comprar-de-segunda-mano.md).
