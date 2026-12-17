<p align="center"><a href="../../03-指南与自查/红移与广角偏色.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/red-edge.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# M9 / M9-P / M-E: borde rojo y dominante en gran angular

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: borde rojo, red edge, Italian flag, dominante de color, sombreado de color

> **Modelos aplicables: M9 / M9-P / M-E (los modelos en color). No aplicable a la M Monochrom (versión CCD)**: no tiene filtro Bayer/de color y solo registra luminancia, así que el borde rojo (rojo a un lado, cian al otro) no puede aparecer (ver Fuentes). Con gran angular la M Monochrom sigue teniendo viñeteo y la detección de objetivo sigue importando, pero solo corrige el viñeteo: no hay dominante que corregir. Si el brillo es claramente asimétrico entre izquierda y derecha, revisa la detección y el propio objetivo en vez de seguir el flujo de dominante de color de esta página.

**En resumen: rojo a un lado y cian al otro suele ser el modelo de gran angular mal elegido; corrige la detección antes que el revelado.**

## El síntoma

En cielos o paredes blancas, un borde se va a rojo/magenta y el otro a cian/verde (las fuentes no coinciden en qué lado va el rojo; puede invertirse según objetivo y corrección interna),
como la bandera italiana: de ahí «red edge» / «Italian flag». Distínguelo
del viñeteado ordinario: el viñeteado oscurece todos los lados
simétricamente, mientras que el borde rojo es una **dominante asimétrica
izquierda–derecha**. Oscurecimiento simétrico sin dominante no es el problema
de esta página; cierra un poco o quita el viñeteado en revelado.

Cuándo aparece (experiencia de la comunidad):

- Angulares de 28mm o menos, sobre todo 21mm, 18mm y más angulares.
- Angulares antiguos compactos y diseños simétricos cuyo elemento trasero
  queda cerca del sensor (ultraangulares tempranos, por ejemplo): incidencia
  más inclinada, peor dominante.
- Apenas visible desde 35mm, aunque hay registros de bordes magenta leves a 35mm. Si un 35/50mm muestra una dominante
  izquierda–derecha clara, sospecha primero detección errónea o un filtro,
  no el borde rojo en sí.
- Más visible sobre fondos claros y uniformes (cielo, paredes blancas,
  nieve); escenas oscuras y con detalle a menudo lo ocultan por completo.

## Por qué (en simple)

Los rayos del borde de un gran angular llegan muy inclinados al sensor y
recorren más cristal de cubierta, produciendo un sombreado cian. El cuerpo
corrige ese sombreado según el modelo de objetivo; modelo equivocado,
corrección equivocada. El mecanismo exacto de la asimetría
izquierda–derecha no está cerrado: la teoría principal de la comunidad es
la asimetría inherente de la matriz Bayer con fuga de luz inclinada entre
píxeles vecinos, pero Leica no ha publicado explicación ni hay consenso
(por verificar), pero el diagnóstico no depende de él: las
variables que importan son **focal, diseño del objetivo y ajuste de
detección de objetivo**.

## Comprueba en este orden (sin saltarte pasos)

1. **Confirma el síntoma**: fotografía una pared blanca o el cielo con el
   angular problemático y luego la misma pared con un 35/50mm. El angular
   tiñe y el estándar no: el cuerpo está bien y es corrección de angular.
   Ambos tiñen: revisa primero los pasos 3 y 4.
2. **¿Detección correcta?** Con código en Auto, sin código manual — ver
   [detección de objetivo](deteccion-objetivo-6bit.md). Confirma
   que pulsaste SET para guardar la elección manual; sin guardar no hay
   selección. Nota: la lista manual solo contiene modelos antiguos; los
   objetivos nuevos dependen del código, así que no encontrar tu modelo
   exacto en la lista es normal.
3. **Sin filtro UV/IR de M8**: la M9 no lo necesita y puede causar la
   dominante. Retira también cualquier filtro barato sin marca y compara una
   foto sin él.
4. **Angulares de terceros: prueba modelos Leica parecidos uno a uno**, misma
   focal primero, comparando fotos a una pared blanca. Quédate con el ajuste
   de dominante más leve y anótalo (y recuerda cambiarlo al cambiar de
   objetivo). Codificar ciertos angulares de terceros de 18–25mm como un
   Leica 21/24mm cercano es práctica común en la comunidad, pero no hay
   emparejamiento universalmente mejor: decide tu propia comparación a la
   pared blanca (experiencia de la comunidad).
5. **Varía abertura y distancia**: la intensidad puede cambiar con la
   abertura y la distancia de enfoque (experiencia de la comunidad). Si solo
   aparece en una combinación, evitarla es una respuesta práctica.
6. Sigue tiñendo claramente tras todo esto, en un ultraangular (18mm o
   menos): lo más probable es que sea inherente a ese objetivo sobre el
   sensor de la M9 y los ajustes no lo curen. Pasa al revelado o reserva el
   objetivo para escenas con detalle.

## Arreglo en revelado

- **Dispara en DNG** para conservar margen; el JPG de cámara fija la dominante.
- Las correcciones de objetivo y de viñeteado de Lightroom ayudan solo en
  parte: tratan sobre todo viñeteado simétrico y distorsión, no la dominante
  asimétrica.
- La **corrección de campo plano (flat-field)** lo hace bien: fotografía un
  fotograma de referencia de una pared blanca uniforme / tarjeta gris con el
  mismo objetivo a abertura y distancia parecidas, deja que el programa cree
  un perfil de corrección y aplícalo a tus fotos reales. Las herramientas
  tipo CornerFix se hicieron justo para esto (experiencia de la comunidad) y
  algunos editores incluyen corrección de campo plano. El coste: un perfil
  por objetivo y por abertura habitual.
- Sin herramientas dedicadas, máscaras en degradado que bajen el rojo en el
  lado rojo y el cian en el lado cian pueden ocultar la dominante sobre
  fondos uniformes; las escenas con detalle delatan el truco.
- Recurso práctico (experiencia de la comunidad): evita fondos claros y
  uniformes grandes, o convierte a blanco y negro. Eso esquiva el problema
  en vez de resolverlo: válido si usas el ultraangular solo de vez en cuando.

## Notas

- Cambia una variable cada vez: ajuste de modelo, retirada del filtro y
  cambios de abertura no deben ocurrir a la vez, o no sabrás qué funcionó.
- Guarda las fotos de prueba a la pared blanca, etiquetadas con objetivo,
  ajuste de modelo y abertura. Son tu referencia si cambias de cuerpo o
  reinstalas el programa.
- No ataques el borde rojo desde el elemento Colour Shading del menú oculto;
  es una calibración de servicio, no un ajuste de usuario — ver
  [contador de disparos](contador-disparos.md).

## Errores comunes

- «Dominante significa sensor averiado/corroido»: el borde rojo es un
  degradado de color izquierda–derecha; la corrosión son manchas con halo
  blanco a abertura pequeña. Problemas distintos — ver la
  [comprobación de corrosión del CCD](corrosion-ccd.md).
- «La misma focal en el menú debe ser correcta»: la corrección también
  depende del diseño; misma focal, otro modelo, puede diferir mucho. Compara
  fotos de prueba.
- «Un clic en revelado lo arregla»: la corrección de campo plano necesita un
  fotograma de referencia disparado de antemano; las fotos antiguas sin él
  solo se enmascaran a grandes rasgos.
- «Un filtro UV/IR cura la dominante»: eso es práctica de M8; en la M9 añade
  problemas.

## Fuentes

- Documentación de CornerFix (fenómeno Italian flag, principio y pasos del campo plano): http://sites.google.com/site/cornerfix/
- L-Camera-Forum, discusión sobre la causa del Italian flag (mecanismo sin resolver): https://www.l-camera-forum.com/topic/153464-towards-an-explanation-of-the-italian-flag-phenomenon/page/2/
- Dominante izquierda–derecha de ultraangulares antiguos en la M9, con ejemplos: https://www.kenrockwell.com/leica/m9/lens-compatibility.htm
- Foro GetDPI, experiencia de la comunidad codificando angulares de terceros como modelos Leica cercanos y CornerFix: https://forum.getdpi.com/forum/index.php?threads/how-to-remove-color-shift-and-keep-vignetting.41259/
- Incluido en este archivo: [CornerFix, corrección de color en gran angular](../02-herramientas-reparacion/cornerfix.md) (página de la herramienta de campo plano)
- Pruebas de ultra gran angular de 3d-kraft (la M Monochrom no tiene filtro Bayer de color, así que la dominante no existe por defecto; el viñeteo permanece): https://www.3d-kraft.com/index.php?option=com_content&view=article&id=148&catid=40&Itemid=2
- Manual/datos técnicos de la M Monochrom (sin filtros de color, solo registra luminancia): https://manualmachine.com/leica/10771/1339199-user-manual/
