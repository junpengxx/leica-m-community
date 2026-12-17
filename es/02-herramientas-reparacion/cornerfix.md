<p align="center"><a href="../../02-工具与修复/CornerFix广角偏色校正.md">🇨🇳 中文</a> | <a href="../../en/02-tools-repair/cornerfix.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# CornerFix, corrección de color en gran angular [herramienta M8/M9]

> Modelo：跨机型 ｜ Tipo：Herramientas y reparación ｜ Etiquetas：color

[Volver a herramientas de reparación](README.md) | [Volver al inicio](../README.md)
Palabras clave: borde rojo, esquina cian, bandera italiana, desplazamiento de color, campo plano, CornerFix

En una frase: el remedio clásico contra el desplazamiento de color en
los bordes con gran angulares en la M8/M9 (el efecto «bandera
italiana»: cian a un lado, rojo al otro), corregido en el RAW con un
perfil de campo plano.

| Dato | Contenido |
|---|---|
| Autor | Sandy McGuffog |
| Publicación original | https://sites.google.com/site/cornerfix/ |
| Licencia | GPL (código abierto; algunas partes con copyright de Adobe, según la página del autor) |
| Tipo | Corrección en posproducción (trabaja sobre RAW/DNG ya fotografiados, sin tocar la cámara) |
| Compatibilidad | M8 / M9 y otros cuerpos convertibles a DNG con gran angular; Windows XP o posterior / Mac (Intel, OS X 10.6 o posterior desde 1.4.2.1) |

## Qué es

Los gran angulares antiguos y de terceros en la M9 suelen teñir los
bordes del encuadre de cian a un lado y rojo al otro: el efecto borde
rojo / bandera italiana; causas y remedios están en
[borde rojo y desplazamiento de color](../03-guias-diagnostico/borde-rojo.md).
Elegir el perfil correcto en cámara arregla una parte; el resto es
posproducción, y CornerFix es la herramienta veterana para eso.

En lenguaje llano: fotografías una referencia de una pared blanca o
carta gris con luz uniforme; la herramienta mide cuánto desplaza ese
objetivo en ese cuerpo el color y el brillo en los bordes y crea un
perfil de corrección. Aplicas ese perfil a las fotos del mismo
objetivo y diafragma y los bordes vuelven a neutro. Un perfil por
combinación de objetivo y diafragma.

Para quién: usuarios normales que fotografían con gran angular o
ultra gran angular (sobre todo ópticas de terceros y antiguas) y les
molesta el color en los bordes. No toca la cámara; riesgo bajo.

## Notas

- Primero el perfil correcto en cámara, después la corrección en
  posproducción, no al revés (mira la página de borde rojo).
- La referencia debe tener luz uniforme; si no, la corrección añade
  problemas en vez de quitarlos.
- Proyecto antiguo: interfaz y compatibilidad, según el estado actual
  de la página del autor. Este archivo solo enlaza allí.

## Proyectos relacionados

- [Borde rojo y desplazamiento de color](../03-guias-diagnostico/borde-rojo.md): entiende el efecto y el orden de comprobación, y termina con esta herramienta
- [Detección de objetivo y código 6-bit](../03-guias-diagnostico/deteccion-objetivo-6bit.md): el perfil correcto en cámara arregla media desviación antes de la posproducción

## Copyright

Esta herramienta pertenece a su autor, Sandy, licencia GPL. Esta
página es una presentación comunitaria; descarga desde la página del
autor. Autores que quieran reclamar, actualizar o retirar su obra:
contactad con el mantenedor.
