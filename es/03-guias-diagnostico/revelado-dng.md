<p align="center"><a href="../../03-指南与自查/DNG后期入门.md">🇨🇳 中文</a> | <a href="../../en/03-guides-troubleshooting/dng-processing.md">🇬🇧 English</a> | 🇪🇸 Español</p>

> **Esta página se ha fusionado en [Exposición y medición](exposicion-medicion.md) y ya no se actualiza.** Para los rasgos ISO/DNG propios de la M9, ver «Rango ISO utilizable y rasgos del DNG» allí.

# Revelado DNG de la M9 para principiantes

> Modelo： M9 ｜ Tipo：Guías y diagnóstico

[Volver al inicio](../README.md) | Palabras clave: DNG, Lightroom, Capture One, balance de blancos, color CCD

**En resumen: La M9 guarda DNG, un formato abierto que Lightroom y Capture One abren directamente. Orden básico: balance de blancos → exposición protegiendo altas luces → curva → color, con poca saturación.**

## Antecedentes

La M9 registra el RAW como DNG de Adobe (5212×3472, unos 18 MP), sin comprimir (unos 36 MB) o con compresión ligera (unos 18 MB). El DNG es un estándar abierto: no hace falta software de Leica. En su día la cámara incluía Lightroom, y Capture One también procesa DNG. Disparar DNG+JPG da un JPG para previsualizar/compartir y el DNG para revelar en serio.

## Cómo son los DNG de la M9

Sin filtro antialiasing: detalle muy nítido, pero los patrones finos (tejidos, edificios) pueden dar moiré; ambos editores tienen herramienta para quitarlo.

Carácter de color CCD (experiencia de la comunidad): colores densos, rojos y azules con presencia, piel que tiende al rojo con luz cálida. Ese aspecto es el motivo de compra de mucha gente. Revela con suavidad: poca o ninguna saturación añadida; mejor Intensidad (Vibrance) que Saturación.

El rango dinámico queda por detrás del CMOS moderno: las altas luces quemadas apenas se recuperan y levantar sombras con fuerza trae ruido y bandas (ver [ruido a ISO alto](exposicion-medicion.md)). Expón algo por debajo y no cuentes con grandes levantados después.

## Flujo básico (Lightroom / Capture One)

1. **Importar y respaldar**: copia los DNG al ordenador y haz copia de seguridad antes de editar; nunca sobrescribas los originales.

2. **Correcciones de objetivo**: los objetivos Leica codificados ya se corrigen en cámara (viñeteo/dominante); con objetivos de terceros o adaptados elige el perfil más cercano en el software o corrige el viñeteo a mano (ver [adaptadores y objetivos de terceros](adaptadores-objetivos-terceros.md)).

3. **Balance de blancos**: cuentagotas sobre algo que deba ser gris/blanco neutro (pared blanca, carta gris, lado en sombra de una camisa blanca) y ajuste fino de temperatura. El balance automático de la M9 deriva con tungsteno y luz mixta, pero en DNG se cambia después sin pérdida: no te obsesiones en cámara.

4. **Exposición**: mira el histograma, recupera primero las altas luces y luego fija la exposición general; levanta las sombras solo un poco o vendrán ruido y dominantes.

5. **Curva y contraste**: una curva en S suave basta; el archivo CCD ya tiene contraste. No aplastes los negros; deja detalle en sombras.

6. **Color**: prueba primero a bajar un poco la saturación; si los rojos se saturan, baja solo saturación/luminancia del rojo. Para conservar el aspecto M9, evita presets fuertes (experiencia de la comunidad).

7. **Enfoque y ruido**: enfoque moderado a ISO bajo; desde ISO 800, primero reducir ruido (el de color primero) y luego enfocar.

8. **Exportar**: JPG sRGB para web; archiva los DNG originales con sus ajustes.

## ¿Capture One o Lightroom?

Ambos procesan el DNG de la M9 por completo. Lightroom tiene más perfiles de cámara y presets; el editor de color y las curvas de Capture One son más finos. Ninguno es «oficialmente más exacto»: elige el que te guste y mantén un flujo constante por serie (experiencia de la comunidad).

Ojo: Capture One no lee perfiles .dcp de Adobe; comprueba para qué programa es cualquier perfil de color M9 que descargues.

## Notas

- El DNG comprimido usa compresión no lineal y ocupa la mitad; hay opiniones diversas sobre su efecto: para trabajo importante usa sin comprimir (experiencia de la comunidad).
- Balance y exposición se editan sobre los datos brutos del DNG; en JPG las mismas correcciones pierden mucho más. Cuando importe, dispara en DNG.

## Errores frecuentes

- Subir sombras y saturación a lo bestia y arruinar color CCD y sombras a la vez.
- Editar el JPG y culpar al color de la cámara: comprueba que disparaste en DNG.
- Enterrar el aspecto M9 bajo presets fuertes de cámaras modernas.
- Guardar solo las exportaciones y no los DNG originales.

## Fuentes

- [Especificaciones M9 y formato DNG (Photography Bay)](https://photographybay.com/2009/09/06/leica-m9/)
- [Luminous Landscape: primera mirada a la M9 (DNG y Lightroom)](https://luminous-landscape.com/leica-m9-first-look/)
