<p align="center"><a href="../../04-研究与逆向/anycam-offlinem9.md">🇨🇳 中文</a> | <a href="../../en/04-research/anycam-offlinem9.md">🇬🇧 English</a> | 🇪🇸 Español</p>

# AnyCam + OffLineM9 [Color M9]

> Modelo：M9 ｜ Tipo：Investigación e ingeniería inversa ｜ Etiquetas：color

[Volver a la lista de proyectos de investigación](../todos-los-proyectos.md) | [Volver al inicio](../README.md)

**En una línea:** Dos proyectos del mismo autor: OffLineM9 recrea sin conexión, en un ordenador, el proceso «Leica Moment · M9» del Xiaomi 17 Ultra; AnyCam va más lejos y «trasplanta» el color del CCD de la M9 y de otras cámaras a cualquier foto RAW.

| Dato | Detalle |
|---|---|
| Autor | @benbaobaoshigemi |
| Repositorios originales | [OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) \| [AnyCam](https://github.com/benbaobaoshigemi/AnyCam) |
| Licencia | AnyCam: GPL-3.0-or-later; OffLineM9: no indicada en el repositorio original |
| Cámaras / plataforma | Un ordenador (Python, desde la línea de comandos); la entrada es una foto RAW/DNG (el archivo original de la cámara) y la salida una imagen terminada, por ejemplo JPG. No es una app de móvil ni se instala nada en una cámara |

## Introducción sencilla

En palabras simples: ninguno de los dos proyectos es para el cuerpo de la M9. Son para fotos hechas con *otras* cámaras: revelan archivos RAW de otra cámara (o de un móvil) para que los colores salgan parecidos a los de una M9.

**OffLineM9** estudia el modo «Leica Moment · M9» del móvil Xiaomi 17 Ultra. El autor desmontó ese proceso paso a paso (ingeniería inversa) y lo reconstruyó en un ordenador: le das un DNG y revela la foto localmente siguiendo los mismos pasos, sin móvil Xiaomi y sin internet. El repositorio incluye además un análisis del estilo M9 y una «lista de comprobación de nodos» que repasa qué hace cada paso del original, hasta dónde llega la versión sin conexión y dónde se hicieron concesiones. Sirve a quien quiera entender qué hace realmente el modo M9 de Xiaomi con el color, y a quien quiera aplicar ese aspecto a muchas fotos en el ordenador.

**AnyCam** parte de una idea más general, el «sensor virtual»: primero convierte el RAW de tu cámara en «cómo habrían sido los datos originales si esta foto la hubiera hecho el CCD de una M9», y luego deja que el proceso de color de la M9 la revele. Además del color y el blanco y negro de la M9, conecta las simulaciones de película de la Fujifilm X100VI (las 20), las Leica M240/M10-R, el HNCS de la Hasselblad X2D II 100C, el modo Master del OPPO Find X9 Ultra, ARRI LogC3, Leica L-Log, película espectral FotuFilm y más. Sirve a quien tenga otra cámara y quiera probar el carácter de color de una M9 o de otras cámaras.

Si ya disparas en DNG con una M9, no necesitas ninguno de los dos: tus fotos ya tienen el color de la M9. Están pensados para quien no tiene una M9 o quiere el color M9 en fotos de otras cámaras. Ninguno tiene interfaz gráfica; ambos se ejecutan desde la línea de comandos en un ordenador. No hace falta saber programar para seguir el README paso a paso, pero reserva algo de tiempo para preparar el entorno.

## Qué puede hacer

- **OffLineM9**: entra un DNG, sale un JPG; dos ajustes — teleobjetivo (por defecto) y cámara principal — correspondientes a dos objetivos del Xiaomi 17 Ultra; incluye el análisis del estilo M9 y la lista de comprobación de nodos del proceso original.
- **AnyCam**: trasplanta el color CCD y el blanco y negro de la M9, las simulaciones de película de Fujifilm, el HNCS de Hasselblad y otros procesos a cualquier archivo RAW; el módulo M9 incluye balance de blancos automático (preajustes y 63 pasos de temperatura de color) y ampliación opcional del rango dinámico.

## Cómo usarlo / notas

- Necesitas un ordenador con Python, desde la línea de comandos (por ejemplo `python -m m9.render input.dng -o out.jpg` en OffLineM9; en AnyCam, `python run_anycam.py <subcomando> --help` lista todas las opciones). El autor de AnyCam sugiere que lo más fácil es dejar que un asistente de IA lea primero `FORAGENT.md` en el repositorio y te ayude a configurar el entorno y localizar los archivos de perfil.
- Ambos proyectos necesitan **archivos DCP** (el perfil de color de Adobe para cada cámara: piensa en él como el «documento de identidad de color» de la cámara). Para un color exacto, OffLineM9 requiere el `.dcp` Adobe Standard oficial tanto del destino (el objetivo del Xiaomi 17 Ultra en cuestión) como de la cámara de la que viene tu foto; sin el DCP de la cámara de origen, colores como el de la hierba pueden amarillear notablemente con algunos objetivos. AnyCam no incluye archivos del fabricante ni datos de perfiles de Adobe; el `.dcp` que necesita se lee de tu propio ordenador al ejecutarlo.
- OffLineM9 tiene concesiones conocidas: no hace pasos propios del objetivo Xiaomi como la reducción de ruido multifotograma, la eliminación de franjas púrpura o la corrección de distorsión, y la mezcla de matrices por categoría con IA de la cámara principal no está recreada; los detalles están en la lista de comprobación de nodos del repositorio original.
- Ambos proyectos solo procesan archivos de fotos. No modifican ninguna cámara ni flashean firmware, y no tienen ningún efecto sobre un cuerpo M9.

## Proyectos relacionados

- [leica-m9-style-lut](leica-m9-style-lut.md): Otra vía al color M9: un LUT extraído del firmware
- [m9-simulation, LUT de simulación del color](m9-simulation.md): Un LUT de simulación del color con demo web para ver el resultado
- [Leica M Darkroom, app de cuarto oscuro](../02-herramientas-reparacion/leica-m-darkroom.md): Revela RAW con color M9 en un móvil Android

---

Ve a los repositorios originales y dales una estrella para apoyar al autor: [OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) | [AnyCam](https://github.com/benbaobaoshigemi/AnyCam)
