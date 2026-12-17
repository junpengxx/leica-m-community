<p align="center"><a href="../../03-指南与自查/镜头转接与副厂镜头.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/adaptadores-objetivos-terceros.md">🇪🇸 Español</a></p>

# Lens adapters and third-party lenses

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: LTM to M adapter, Voigtlander, Zeiss ZM, third-party, 6-bit

**In short: Screw-mount (LTM) lenses work on the M9 with full rangefinder coupling via an adapter ring; third-party M-mount lenses fit directly. Three things matter: the right frameline adapter, manually selecting the closest lens model, and checking coupling accuracy.**

## Background

The M mount flange distance is 27.8mm and Leica thread mount (LTM/M39) is 28.8mm — exactly 1mm difference, so a 1mm adapter ring lets screw-mount lenses focus to infinity on an M body with rangefinder coupling intact. Voigtländer VM, Zeiss ZM and Chinese M-mount lenses (TTArtisan, 7Artisans, etc.) are native M mount and need no adapter.

## Choosing an LTM-to-M adapter

Adapters come in three frameline types: **28/90, 35/135 and 50/75** — a tab on the ring decides which frameline pair the body shows. Match the lens: 50mm lens → 50/75 type, 35mm → 35/135, 28mm → 28/90. For screw-mount lenses wider than 28mm the framelines don't help; pick any type and use an accessory finder.

Mounting order: **screw the adapter firmly onto the lens first, then mount the assembly on the body**. Adapter-first can make an old lens's infinity-lock tab collide with the body's frameline selector.

Old lenses with infinity locks need care with the adapter notch: original Type I rings have a cut-out (clearance for the lock) exactly where the 6-bit reader sits and cannot be coded; Type II rings fill that area and can be coded but are incompatible with infinity-lock lenses; Type III rings do both — coding recesses plus lock clearance. If you need coding and use lock lenses, buy Type III.

SLR lenses (Nikon, Canon FD, etc.) on an M have no rangefinder coupling, and the M9 has no live view — zone focusing only. Not recommended (community experience).

## Third-party lens cautions

**Coupling accuracy**: third-party and adapted lenses vary more than Leica's own. Check rangefinder agreement at infinity and close distance (about 1m) — see the [rangefinder check](rangefinder-check.md). Fast long lenses reveal errors first.

**Framelines**: the lens mount tab decides the framelines; odd focal lengths like 40mm usually bring up the 50mm frame, so leave composition margin.

**Rear-element protrusion**: collapsible lenses or designs with very rearward elements — confirm clearance from the shutter curtain before mounting; if unsure, check compatibility records for digital M first (don't force an unverified lens).

Aperture/focus feel and minimum focus differ by maker; coupling typically runs to about 0.7m, and closer marked distances may not couple.

## 6-bit coding and manual lens selection

Most third-party lenses have no factory 6-bit code, so the body can't identify them: no vignetting/red-edge correction and no focal length in EXIF. Two fixes with the same effect:

**Manual selection (free, start here)**: enable manual lens detection in the menu and pick the Leica model closest in focal length and aperture. Wides (28mm and wider) must be right — a wrong pick makes red-edge/vignetting correction harmful. See [lens detection and 6-bit coding](lens-detection-6bit.md).

**Code the mount/adapter**: paint the black/white pattern with a template and marker (temporary, wears off) or fit a flange with coding recesses. The code must match the frameline type: the body reads "code + current framelines" together, so wrong framelines mean wrong identification however good the code.

Remember to change the manual selection when you swap lenses; if one third-party lens lives on the camera, coding it saves the menu trips.

## Notes

- Adapter precision affects infinity focus and cheap rings vary; check infinity patch agreement right after fitting.
- When painting codes, keep paint on the flange face and out of the body's code reader window.

## Common mistakes

- A 50mm screw-mount lens on a 35/135 adapter — completely wrong framelines.
- Mounting the adapter on the body before screwing in the lens, jamming the lock tab on the frameline lever.
- Third-party wide with no model selected or coded, then blaming the body for red edges.
- Swapping lenses but forgetting to update the manual lens selection.

## Sources

- [CameraQuest: LTM-to-M adapters and frameline types](https://cameraquest.com/adaptltm.htm)
- [La Vida Leica: lens codes and coding third-party lenses](https://lavidaleica.com/content/leica-lens-codes)
- [Leica FAQ: flange distances and adapters](https://leica.nemeng.com/017e.php)
