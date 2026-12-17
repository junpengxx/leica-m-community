<p align="center"><a href="../../03-指南与自查/红移与广角偏色.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/borde-rojo.md">🇪🇸 Español</a></p>

# M9 / M9-P / M-E red edge and wide-angle colour shift

> Model：跨机型 ｜ Type：Guides & Troubleshooting ｜ Tags：colour

[Back to home](../README.md) | Keywords: red edge, Italian flag, colour shading, wide-angle cast

> **Applies to: M9 / M9-P / M-E (the colour models). Not applicable to the M Monochrom (CCD version)**: it has no Bayer/colour filter array and records luminance only, so the red-one-side, cyan-the-other red edge cannot occur (see Sources). Wide-angles on the M Monochrom still vignette and lens detection still matters — but it corrects vignetting only, there is no colour shift to fix; if brightness is clearly asymmetric left-to-right, check lens detection and the lens itself instead of following this page's colour-shift flow.

**In short: red on one side, cyan on the other usually means the wide-angle lens model is set wrong — fix lens detection before post-processing.**

## The symptom

On even subjects like sky or white walls, one edge goes red/magenta and the
other cyan/green (sources disagree on which side is red; it can flip with
lens and in-camera correction), like the Italian flag — hence "red edge" / "Italian flag".
Distinguish it from ordinary vignetting: vignetting darkens all sides
symmetrically, while red edge is an **asymmetric left–right colour shift**.
Symmetric darkening with no cast is not this page's problem; stop down a
little or de-vignette in post.

When it appears (community experience):

- Wide-angles of 28mm and shorter, especially 21mm, 18mm and wider.
- Compact older wides and symmetric designs whose rear element sits close
  to the sensor (early ultra-wides, for example): steeper incidence, worse cast.
- Usually invisible at 35mm and longer, though slight magenta edges at 35mm are on record. If a 35/50mm shows a clear
  left–right cast, suspect wrong lens detection or a filter first, not
  red edge itself.
- Most visible on even pale backgrounds (sky, white walls, snow); busy,
  dark scenes often hide it completely.

## Why (simply put)

Edge rays from a wide-angle hit the sensor at a steep angle and travel a
longer path through the cover glass, producing a cyan colour shading. The
body corrects this shading based on the lens model; wrong model, wrong
correction. The exact mechanism behind the left–right asymmetry is
unsettled: the leading community theory is the inherent asymmetry of the
Bayer filter array with angled light leaking between neighbouring pixels,
but Leica has not published an explanation and there is no consensus
(to be verified), but troubleshooting does not depend on it: the variables
that matter are **focal length, lens design, and the lens-detection setting**.

## Check in this order (don't skip steps)

1. **Confirm the symptom**: shoot a white wall or sky with the problem
   wide-angle, then the same wall with a 35/50mm. Wide casts, standard
   doesn't: the body is fine and it's a wide-angle correction issue.
   Both cast: check steps 3 and 4 below first.
2. **Lens detection correct?** Coded lens on Auto, uncoded selected manually
   — see [lens detection](lens-detection-6bit.md). Confirm you
   actually pressed SET to save the manual choice; unsaved means unselected.
   Note the manual list only contains older lens models; newer lenses rely
   on coding, so not finding your exact model in the list is normal.
3. **No M8 UV/IR filter fitted**: the M9 doesn't need one; it can cause the
   cast itself. Also remove any no-name cheap filter and compare a shot
   without it.
4. **Third-party wides: try similar Leica models one by one**, same focal
   length first, comparing white-wall shots. Keep the setting with the
   lightest cast and write it down (and remember to change it back when you
   swap lenses). Coding certain 18–25mm third-party wides as a nearby Leica
   21/24mm model is a common community practice, but there is no universal
   best pairing — your own white-wall comparison decides
   (community experience).
5. **Vary aperture and distance**: cast strength may change with aperture
   and focus distance (community experience). If it only shows in one
   combination, avoiding that combination is a practical answer.
6. Still clearly cast after all this, on an ultra-wide (18mm or shorter):
   this is most likely inherent to that lens on the M9 sensor and settings
   won't cure it. Move to post-processing, or reserve the lens for busy scenes.

## Fixing in post

- **Shoot DNG** to keep correction headroom; in-camera JPEG bakes the cast in.
- Lightroom lens corrections and de-vignetting only partly help: they mainly
  address symmetric vignetting and distortion, not asymmetric cast.
- **Flat-field correction** does it properly: shoot a reference frame of an
  even white wall / grey card with the same lens at a similar aperture and
  focus distance, let the software build a correction profile from it, then
  apply it to your real photos. CornerFix-style tools were made for exactly
  this (community experience), and some editors include flat-field
  correction. The cost: a separate profile per lens and per common aperture.
- Without dedicated tools, gradient masks that pull red down on the red side
  and cyan down on the cyan side can hide the cast on even backgrounds;
  busy scenes expose the trick.
- Pragmatic workaround (community experience): avoid large even pale
  backgrounds, or convert to black and white. That dodges the problem
  rather than solving it — fine if you use an ultra-wide only occasionally.

## Notes

- Change one variable at a time: model setting, filter removal, and
  aperture changes must not happen together, or you won't know what worked.
- Keep the white-wall test shots, labelled with lens, model setting, and
  aperture. They are your reference if you change bodies or reinstall software.
- Do not attack red edge via the hidden menu's Colour Shading item; that is
  a service calibration, not a user setting — see
  [shutter count](shutter-count.md).

## Common misconceptions

- "Cast means a faulty/corroded sensor": red edge is a left–right colour
  gradient; corrosion is white-halo spots at small apertures. Different
  problems — see the [CCD corrosion check](ccd-corrosion.md).
- "Same focal length in the menu must be right": correction also depends on
  lens design; same focal length, different model can differ a lot. Compare
  test shots.
- "One click in post fixes it": flat-field correction needs a reference
  frame shot in advance; old photos without one can only be roughly masked.
- "A UV/IR filter cures the cast": that is M8 practice; on the M9 it adds
  trouble instead.

## Sources

- CornerFix documentation (Italian flag phenomenon, flat-field principle and steps): http://sites.google.com/site/cornerfix/
- L-Camera-Forum, Italian flag cause discussion (mechanism unsettled): https://www.l-camera-forum.com/topic/153464-towards-an-explanation-of-the-italian-flag-phenomenon/page/2/
- Older ultra-wides' left–right cast on the M9, with examples: https://www.kenrockwell.com/leica/m9/lens-compatibility.htm
- GetDPI forum, community experience on coding third-party wides as nearby Leica models and CornerFix: https://forum.getdpi.com/forum/index.php?threads/how-to-remove-color-shift-and-keep-vignetting.41259/
- Listed in this archive: [CornerFix wide-angle colour-shift correction](../02-tools-repair/cornerfix.md) (flat-field correction tool page)
- 3d-kraft ultra-wide tests (M Monochrom has no Bayer colour filter array, so colour shift is absent by default; vignetting remains): https://www.3d-kraft.com/index.php?option=com_content&view=article&id=148&catid=40&Itemid=2
- M Monochrom manual/technical data (no colour filters, records luminance only): https://manualmachine.com/leica/10771/1339199-user-manual/
