<p align="center"><a href="../../03-指南与自查/常见报错自查.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/common-errors.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# Familia M9: errores comunes, primeras comprobaciones

> Modelo：跨机型 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: error de tarjeta SD, error de obturador, bloqueo, archivos corruptos, batería

> **Modelos aplicables: M9 / M9-P / M-E / M Monochrom (versión CCD).** El orden tarjeta → batería → reinicio y la tabla de mensajes valen para las cuatro. Diferencias: los números de firmware del final (1.174 / 1.176 / 1.196, etc.) pertenecen solo al firmware compartido por la M9 / M9-P / M-E; la M Monochrom usa otro firmware con otra numeración, no actualices guiándote por estos números. La M-E no tiene puerto USB, así que las comprobaciones relacionadas con USB no le aplican.

**En resumen: cambia tarjeta, cambia batería, reinicia; la mayoría de «averías» son tarjeta o energía, no el cuerpo.**

## Regla general: respeta el orden

La M9 ya no es joven. Recorre «tarjeta → energía → reinicio → cuerpo» en ese
orden, cambia una cosa cada vez y anota el mensaje de error exacto y cuándo
aparece (al encender, en ráfagas, al escribir, con batería baja). Esas notas
valen mucho más que «está rota» si acaba necesitando reparación. No
reinstales firmware al primer error y no abras el cuerpo.

## Errores SD / no reconoce la tarjeta / escritura lenta

1. Debe ser SD/SDHC, ≤ 32 GB; SDXC (64 GB+) no es compatible — ver
   [tarjetas SD](tarjetas-sd.md). Si la capacidad es correcta y
   sigue fallando, continúa abajo. Ojo: tarjetas muy nuevas y rápidas
   (p. ej. UHS-II) de capacidad correcta también han causado errores e
   incluso el mensaje de «fallo de obturador»: descártalo primero con una
   SDHC normal.
2. Comprueba que el interruptor de protección contra escritura no esté
   bloqueado y que la tarjeta esté insertada del todo y en la orientación
   correcta (la tabla de averías del manual empieza por la inserción).
3. Prueba una tarjeta buena conocida; si funciona, era la tarjeta. No
   dispares nada importante con la tarjeta mala otra vez.
4. Formatea **en la cámara** (MENU → Format SD card), no solo en el
   ordenador; copia antes las fotos: formatear borra toda la tarjeta.
5. Contactos sucios: apaga, saca la tarjeta, limpia sus contactos con paño
   seco y vuelve a insertarla. No soples en la ranura ni metas nada en ella.
6. Escritura lenta o atascos tras unas fotos en ráfaga: sospecha primero una
   tarjeta lenta/vieja y luego el nivel de batería: los fallos de escritura
   con batería baja se parecen exactamente a una tarjeta moribunda
   (experiencia de la comunidad).
7. Una tarjeta que no se formatea ni en la cámara está efectivamente muerta.
   El manual dice consultar al distribuidor/servicio Leica; en la práctica,
   sustituye la tarjeta en vez de reformatear una y otra vez esperando.

## Error de obturador / no responde

1. Revisa la carga; prueba una batería llena.
2. Confirma que la tapa inferior está puesta y hay tarjeta insertada y no
   llena: con tarjeta y búfer llenos la cámara no puede disparar, y eso no
   es una avería del obturador (la tabla del manual lo cubre).
3. Quita el objetivo y mira las cortinillas: completas y sin suciedad (solo
   mirar; no tocar ni soplar). Cortinillas arrugadas, rotas u obstruidas
   significan directo a reparación; no dispares de prueba.
4. Prueba otra tarjeta: una escritura bloqueada parece cámara muerta.
5. Si se repite con tarjeta y batería buenas: anota el mensaje exacto y
   envíala a reparar. No fuerces el disparador una y otra vez; cada intento
   forzado puede agravar el daño de cortinillas o del mecanismo de armado.

## Bloqueos / pantalla congelada

1. Apaga, espera unos segundos, enciende.
2. Si sigue: saca la batería, vuelve a colocarla y enciende (método del
   manual para fallos por campos electromagnéticos; el manual no fija
   tiempo de espera: esperar unas decenas de segundos es costumbre de la
   comunidad).
3. LED rojo parpadeando = escribiendo: deja que termine antes de sacar la
   batería; sácala solo si no pasa nada en mucho rato. Cortar la energía a
   mitad de escritura es causa común de archivos corruptos.
4. Bloqueos frecuentes: sospecha primero de la tarjeta; cámbiala, formatea
   en cámara y observa (experiencia de la comunidad). Después, de la batería:
   una batería vieja puede mostrar carga sana y caer bajo carga,
   interrumpiendo escrituras y bloqueando la cámara. Compara con una batería
   nueva y llena.
5. Se apaga sola nada más encender: el manual dice revisar la carga y vigilar
   la condensación: al entrar del frío, deja que la condensación desaparezca
   antes de encender; no la pruebes húmeda.

## Problemas de batería: no enciende, indicador errático, fecha reiniciada

1. No enciende: comprueba que la batería está bien insertada, cargada y con
   la tapa inferior puesta (las tres comprobaciones del manual). Luego cruza
   pruebas con una batería llena conocida y otro cargador para separar
   batería, cargador y cuerpo — ver [batería y cargador](bateria-cargador.md).
2. Batería hinchada, caliente o con fugas: deja de usarla de inmediato. No
   la cargues ni la vuelvas a meter en la cámara. Recíclala según las normas
   locales, no en la basura doméstica.
3. Descarga rápida o indicador que salta: común en baterías envejecidas de
   alta resistencia interna, sobre todo en ráfagas, escrituras y frío.
   Verifica con una batería nueva antes de concluir que el cuerpo consume de más.
4. Fecha/hora reiniciadas tras guardar mucho tiempo: según el manual, tras
   unos tres meses sin uso se agota la carga interna de reserva que
   mantiene el reloj; pon una batería llena y
   reajusta fecha y hora. No es avería. Pero si se reinicia en cada cambio de
   batería y rápidamente, anótalo y menciónalo en la reparación
   (por verificar).
5. Las baterías de terceros funcionan, pero la precisión del indicador y el
   rendimiento en frío pueden fallar (experiencia de la comunidad). Para
   diagnosticar, usa siempre una batería original llena como referencia y
   evita conclusiones falsas.

## Archivos corruptos / fotos que no abren

1. No formatees esa tarjeta; sigue con otra y guarda la mala para recuperar
   datos. Escribir fotos nuevas en ella sobrescribe archivos recuperables.
2. Prueba otro lector de tarjetas y otro ordenador para descartarlos.
3. Una o dos fotos malas suelen ser escritura interrumpida (apagar, sacar la
   tarjeta o batería agotada antes de tiempo); tarjeta entera mala es fin de
   su vida útil. Causas distintas, arreglos distintos: hábito para lo primero,
   tarjeta nueva para lo segundo.
4. Para recuperar, haz primero una imagen completa de la tarjeta y recupera
   desde la imagen, no desde la tarjeta original. El programa de recuperación
   no garantiza nada; las fotos importantes dependen de la doble copia previa.
5. Hábito: espera a que se apague el LED rojo antes de apagar o sacar la
   tarjeta; doble copia de lo importante; formatea en cámara antes de una
   nueva ronda de disparos.

## Mensajes: referencia rápida

| Mensaje | Significado | Primero |
|---|---|---|
| `Sd` / `Attention No memory card` | Sin tarjeta (manual) | Insertar tarjeta, revisar orientación |
| `Full` | Tarjeta llena (manual) | Cambiar tarjeta o borrar fotos |
| `Attention Bottom cover removed` | Tapa inferior no puesta (manual) | Colocar la tapa |
| `Attention Battery too low for sensor cleaning` | Carga insuficiente para limpieza del sensor (manual; exige ≥60 %) | Cargar la batería |
| `Attention Shutter Fault` | Mensaje de fallo de obturador (registro de la comunidad; no está en el manual) | Cambiar tarjeta y batería llena primero; si se repite, a reparar, sin forzar el disparador |

## Cuándo enviarla a reparar

Deja de diagnosticar tú mismo si se da cualquiera de estos casos:

- Tarjeta buena, batería buena y reinicio no resuelven, o el mismo error vuelve.
- Daño visible en cortinillas o suciedad en ellas, o sonido del obturador
  claramente anormal (dudoso, arrastrado).
- Cuerpo que se calienta, batería hinchada o cualquier olor inusual: apaga,
  deja de usarla y contacta un reparador.
- Errores acompañados de defectos de imagen (líneas muertas enteras, bloques
  grandes de color) que persisten con tarjeta y batería buenas.

Antes de enviarla, prepara: foto de la pantalla de error, mensaje exacto y
cuándo ocurre, número de serie del cuerpo y pasos ya probados. No abras el
cuerpo tú mismo; una vez abierto, al reparador le cuesta mucho más juzgar la
avería original.

## Notas

- Cambia una cosa cada vez. Cambiar tarjeta y batería a la vez puede
  arreglarlo sin decirte cuál era culpable, y la mala saboteará la próxima sesión.
- El firmware no es una cura universal. Los firmware 1.174 / 1.176 / 1.196 de la M9 sí
  corrigió algunos problemas de compatibilidad de tarjetas, pero termina
  primero las comprobaciones de arriba; si actualizas, sigue
  [actualizar firmware](actualizar-firmware.md) con batería
  llena, nunca con poca carga o con la cámara fallando.
- En una inspección de segunda mano, si aparece un error, que el vendedor
  cambie tarjeta y batería y demuestre el funcionamiento normal en el acto
  antes de hablar de precio. «Se arreglará formateando en casa» no es una
  demostración.

## Errores comunes

- «Un bloqueo significa placa principal muerta»: la mayoría de bloqueos son
  tarjeta o batería y desaparecen al cambiarlas.
- «La tarjeta se lee bien en mi ordenador, luego la cámara tiene la culpa»:
  ordenadores y cámaras exigen cosas distintas a una tarjeta. Una tarjeta que
  sigue fallando tras formatear en cámara debe retirarse.
- «Sacar la batería lo arregla todo»: sacarla a mitad de escritura corrompe
  archivos, y necesitar sacarla repetidamente significa que la causa sigue
  sin encontrarse.
- «El mensaje exacto no importa»: él, y cuándo aparece, es de lo que
  diagnostica un reparador. «Una vez mostró un error» no dice nada.

## Fuentes

- Puntos de la tabla de averías del manual de la M9 (no enciende, no puede disparar, condensación, reinicio de fecha, etc.): https://leica.manymanuals.com/film-cameras/m9/instruction-manual-19977
- Leica Wiki, especificaciones de la M9 y registros de compatibilidad de tarjetas/firmware: https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M9&direction=prev&oldid=31141
- Foro GetDPI, experiencia de la comunidad sobre batería baja que causa escrituras interrumpidas y bloqueos: https://www.getdpi.com/forum/index.php?threads/major-frustration.27879/
