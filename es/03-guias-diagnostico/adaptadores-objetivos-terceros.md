<p align="center"><a href="../../03-指南与自查/镜头转接与副厂镜头.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/lens-adapters-third-party.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Adaptadores y objetivos de terceros

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: adaptador LTM a M, Voigtländer, Zeiss ZM, terceros, 6-bit

**En resumen: Los objetivos de rosca (LTM) funcionan en la M9 con acoplamiento telemétrico completo mediante anillo adaptador; los objetivos M de terceros se montan directos. Importan tres cosas: adaptador con los marcos correctos, selección manual del modelo más cercano y precisión del acoplamiento.**

## Antecedentes

La distancia de brida M es 27,8 mm y la de rosca Leica (LTM/M39) 28,8 mm: justo 1 mm de diferencia, así que un anillo de 1 mm permite enfocar a infinito en un cuerpo M manteniendo el acoplamiento telemétrico. Voigtländer VM, Zeiss ZM y los objetivos M chinos (TTArtisan, 7Artisans, etc.) son montura M nativa y no necesitan adaptador.

## Elegir el adaptador LTM a M

Hay tres tipos según marcos: **28/90, 35/135 y 50/75**; una pestaña del anillo decide qué par de marcos muestra el cuerpo. Empareja con el objetivo: 50 mm → tipo 50/75, 35 mm → 35/135, 28 mm → 28/90. Para roscas más anchas que 28 mm los marcos no sirven: cualquier tipo y visor accesorio.

Orden de montaje: **enrosca primero el adaptador bien firme en el objetivo y luego monta el conjunto en el cuerpo**. Al revés, la pestaña de bloqueo a infinito de objetivos antiguos puede chocar con la palanca de marcos.

Con bloqueo a infinito ojo a la muesca: los anillos antiguos (Tipo I) tienen un recorte (para el bloqueo) justo donde lee el código 6-bit y no se pueden codificar; los Tipo II rellenan esa zona y se pueden codificar, pero son incompatibles con objetivos con bloqueo a infinito; los Tipo III hacen ambas cosas: rebajes de codificación y hueco para el bloqueo. Si necesitas codificar y usas objetivos con bloqueo, compra Tipo III.

Objetivos de réflex (Nikon, Canon FD, etc.) en una M no tienen acoplamiento telemétrico y la M9 no tiene live view: solo enfoque por zonas. No recomendado (experiencia de la comunidad).

## Precauciones con objetivos de terceros

**Precisión del acoplamiento**: los objetivos de terceros y adaptados varían más que los Leica. Comprueba la coincidencia del telémetro a infinito y de cerca (1 m aprox.): ver [comprobación del telémetro](comprobar-telemetro.md). Los tele luminosos delatan errores primero.

**Marcos**: la pestaña de la montura decide los marcos; focales raras como 40 mm suelen mostrar el marco de 50 mm: deja margen al componer.

**Elemento trasero saliente**: objetivos colapsables o con elemento muy trasero: confirma que no toca la cortinilla antes de montar; si dudas, consulta compatibilidad con M digital (no fuerces un objetivo sin verificar).

Tacto de apertura/enfoque y distancia mínima varían por marca; el acoplamiento suele llegar a unos 0,7 m y distancias menores marcadas pueden no acoplar.

## Codificación 6-bit y selección manual

La mayoría de objetivos de terceros no traen código 6-bit: el cuerpo no los identifica, sin corrección de viñeteo/borde rojo y sin focal en EXIF. Dos soluciones con el mismo efecto:

**Selección manual (gratis, empieza por aquí)**: activa la detección manual en el menú y elige el modelo Leica más cercano en focal y apertura. Los angulares (28 mm o más) deben ser exactos: elegir mal hace dañina la corrección. Ver [detección de objetivo y 6-bit](deteccion-objetivo-6bit.md).

**Codificar montura/adaptador**: pintar el patrón blanco/negro con plantilla y rotulador (temporal, se desgasta) o montar una brida con rebajes. El código debe coincidir con el tipo de marcos: el cuerpo lee «código + marcos actuales» juntos, así que marcos equivocados implican identificación equivocada.

Recuerda cambiar la selección manual al cambiar de objetivo; si un objetivo de terceros vive en la cámara, codificarlo ahorra viajes al menú.

## Notas

- La precisión del adaptador afecta al foco a infinito y los anillos baratos varían: comprueba la coincidencia a infinito tras montarlo.
- Al pintar códigos, mantén la pintura en la cara de la brida y fuera de la ventana lectora del cuerpo.

## Errores frecuentes

- Un 50 mm de rosca en adaptador 35/135: marcos totalmente equivocados.
- Montar el adaptador en el cuerpo antes de enroscar el objetivo y atascar la pestaña en la palanca de marcos.
- Angular de terceros sin modelo seleccionado ni codificado, culpando al cuerpo del borde rojo.
- Cambiar de objetivo y olvidar actualizar la selección manual.

## Fuentes

- [CameraQuest: adaptadores LTM a M y tipos de marcos](https://cameraquest.com/adaptltm.htm)
- [La Vida Leica: códigos de objetivos y codificar terceros](https://lavidaleica.com/content/leica-lens-codes)
- [Leica FAQ: distancias de brida y adaptadores](https://leica.nemeng.com/017e.php)
