<p align="center"><a href="../../03-指南与自查/电池与充电器.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/battery-charger.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Familia M9: batería y cargador

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: batería, BP-SCL1, 14464, cargador, 14470, autonomía

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD)** (la batería BP-SCL1 / 14464 y el cargador 14470 sirven para las cuatro, y también para la M8 / M8.2). Diferencias: la nota sobre el firmware 1.196 y la gestión de energía pertenece solo al firmware compartido por la M9 / M9-P / M-E; la M Monochrom usa otro firmware sin ese número de versión. Ninguna de las cuatro carga por USB, y la M-E ni siquiera tiene puerto USB.

**En resumen: la batería es la BP-SCL1 (referencia 14464) y el cargador
es el 14470. Una carga completa da oficialmente unas 350 fotos: lleva
una de repuesto.**

## Contexto: acierta con los modelos

- Batería: **BP-SCL1, referencia 14464**, de iones de litio, 3,7 V.
  La capacidad nominal varía según fuente/lote (los datos técnicos de
  la M9 dicen 1900 mAh; las baterías originales actuales marcan
  1860 mAh): guíate por modelo y referencia, no por la cifra. Sirve
  para M8, M8.2, M9, M9-P, M-E y M Monochrom (CCD, no Typ 246).
- Cargador original: **BC-SCL1, referencia 14470** (el compacto
  incluido con la M9), para los mismos cuerpos. El cargador estándar
  antiguo **14463** de segunda mano también carga esta batería (el
  manual lo permite expresamente); no es el cargador equivocado.
- **No compres la equivocada: la BP-SCL2 es la batería de la M
  (Typ 240) y no se puede usar en la M9.** Las de M10 y M11 tampoco
  encajan.
- La M9 no carga por USB; la batería sale y va al cargador.

## Cómo leer los LED del cargador

Inserta la batería con los contactos hacia abajo y el extremo de la
flecha por delante, empujada hasta el fondo de la ranura (la forma
impide ponerla mal), y conecta la corriente. Según el manual:

| LED | Significado |
| --- | --- |
| LED verde CHARGE parpadeando | Cargando |
| LED amarillo 80% tras unas 2 horas | Carga de ~80 %, unas 280 fotos: vale si tienes prisa |
| LED verde fijo tras unas 3,5 horas | Carga completa (100 %), unas 350 fotos |

El cargador no sobrecarga. Desenchúfalo antes de sacar la batería.
El manual también indica que la batería debe estar a 0–35 °C para
cargar, y que ambos LED parpadeando rápido (>2 Hz) indican un error
de carga: desconecta, comprueba la temperatura y reintenta. El
manual también indica que una batería nueva alcanza su capacidad máxima
solo tras 2–3 ciclos completos de carga y descarga, y que ese ciclo
completo debe repetirse cada 25 ciclos.

Dentro del cuerpo hay una batería de respaldo integrada que conserva la
fecha y los ajustes (unos 3 meses). Al insertar la batería principal, la
de respaldo recupera la carga completa tras unas 60 horas (sin encender
la cámara). Para guardar mucho tiempo, el manual dice retirar la
batería principal; el coste es que a los ~3 meses la de respaldo se
agota y hay que rehacer los ajustes personales. No dejes la batería
principal en la cámara un año sin vigilancia (descarga profunda).

## Autonomía: cifras oficiales y experiencia de la comunidad

- Oficial: unas 350 fotos con carga completa (norma CIPA, revisando
  cada foto 4 s), unas 280 al 80 % (manual).
- Experiencia de la comunidad: los números reales varían mucho. Con
  baterías nuevas las pruebas suelen llegar a unas 400–500 fotos (más
  usando poco la pantalla); las baterías envejecidas pueden caer muy
  por debajo de las 350 oficiales. Revisar mucho en la
  pantalla trasera y el frío reducen la cuenta de forma notable;
  desactivar la revisión automática y mirar poco la pantalla la alarga.
- El firmware 1.196 mejoró la gestión de energía: la cámara vigila
  internamente la estabilidad de la batería y se apaga automáticamente
  si una batería vieja es inestable. El consejo de Leica entonces era
  sustituir las baterías de M8/M9 como máximo a los 3 años; si tras la
  actualización una batería da de repente muchas menos fotos, toca
  cambiarla (notas oficiales de la 1.196).
- El indicador de carga es una estimación. Una batería vieja puede
  mostrar carga restante y apagarse sin aviso: lleva repuesto para lo
  importante.

## Baterías originales frente a las de terceros

- BP-SCL1 original: indicador de carga preciso, contactos y
  construcción fiables; en contra, el precio y que mucho del stock en
  venta tiene años y puede haber perdido capacidad.
- Baterías de terceros: más baratas y a menudo recién fabricadas, pero
  la calidad varía: la capacidad puede estar inflada, el indicador
  puede fallar (por ejemplo marcar lleno hasta morir de golpe) y las
  mal fabricadas pueden encajar duras.
- En cualquier caso, pregunta por el año de fabricación y la política
  de devolución antes de comprar, y prueba la batería nueva uno o dos
  ciclos completos contando fotos reales antes de decidir quedártela
  (consejo práctico, no una conclusión oficial).
- Deja de usar cualquier batería hinchada, anormalmente caliente, con
  mal olor o con la carcasa dañada: no la cargues ni vueles con ella.

## Almacenamiento

- Para guardar mucho tiempo, deja la batería más o menos a media carga
  (ni llena ni vacía) en un lugar fresco y seco, y revísala y recárgala
  un poco cada pocos meses (práctica general con baterías de litio).
- No dejes una batería en la cámara sin vigilancia durante meses, y
  mantén las baterías fuera de coches calientes, lejos de radiadores y
  del sol directo.
- Contactos limpios y secos. Lleva los repuestos en una caja de
  batería o funda aislante, no sueltos con llaves y monedas.

## Viajar

- Según las normas aéreas generales, **las baterías de litio de
  repuesto (sin instalar) viajan solo en cabina, nunca en bodega**, con
  los terminales protegidos (caja o cinta); si una batería instalada en
  la cámara puede facturarse depende de la aerolínea. Comprueba las
  normas actuales de tu aerolínea y aeropuerto antes de salir.
- El cargador 14470 es multivoltaje; solo necesitas el adaptador de
  enchufe adecuado. Al comprar un cargador de segunda mano, comprueba
  con qué cable de red viene.
- Con frío, guarda la batería de repuesto en un bolsillo interior; una
  batería templada dura más (experiencia de la comunidad).

## Notas

- Carga del todo antes de una
  [actualización de firmware](actualizar-firmware.md) o una sesión
  larga; la cámara avisa con carga baja (Leica no publica el umbral):
  si aparece el aviso, no sigas.
- El modo de limpieza del sensor necesita al menos un 60 % de carga
  (ver [Familia M9: limpieza del sensor](limpieza-sensor.md)).
- Un ligero calor al cargar es normal. Si la batería o el cargador
  queman al tacto, huelen o la batería se hincha, desenchufa y deja de
  usarlos.

## Errores frecuentes

- «La BP-SCL2 tiene más capacidad, ¿puedo adaptarla?» — no. Es otra
  batería; la M9 solo acepta la BP-SCL1 (14464).
- «El LED amarillo significa lleno» — el amarillo es el 80 %; lleno es
  el LED verde fijo.
- «Hay que agotarla siempre antes de cargar» — las de litio no lo
  necesitan. Los ciclos completos del manual son para baterías nuevas
  y cada 25 ciclos, no para el uso diario.
- «Una batería original se conserva nueva en el estante» — las de
  litio también envejecen guardadas; el stock original de hace años
  puede haber perdido capacidad. Pregunta por el año.

## Fuentes

- Manual de la M9, «Carga de la batería» (LED, tiempos y fotos al
  80 %/100 %, ciclos de batería nueva, batería de respaldo integrada):
  https://leica.manymanuals.com/film-cameras/m9/instruction-manual-19977/21
- Leica Wiki: alimentación Digital-M (cargadores 14463/14470, batería
  14464):
  https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=DIGITAL-M_POWER_SUPPLY&oldid=32490
- Página de Leica USA del cargador 14470:
  https://www.leicacamerausa.com/leica-battery-charger-for-m8-m9-system-cameras.html
- Notas del firmware 1.196 (gestión de energía, sustitución a los
  3 años):
  https://blog.bergencountycamera.com/2012/08/leica-m9-firmware-v-1-196/
- Pruebas de autonomía de la comunidad (baterías nuevas, unas 400+
  fotos, más usando poco la pantalla): reseña de la M9 de Ken Rockwell
  https://KENROCKWELL.COM/leica/m9.htm ; reseña de Amateur
  Photographer (unas 400–500 fotos tras unos ciclos)
  https://other.kelsey.host/amateurphotographer/review/leica-m9/9/
- Batería original actual marcada 1860 mAh: página BP-SCL1 de Leica y B&H
  https://www.bhphotovideo.com/c/product/1864127-REG/leica_420_220_020_000_bp_scl1_lithium_ion_battery_pack.html
