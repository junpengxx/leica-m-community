<p align="center"><a href="../../03-指南与自查/DNG后期入门.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/revelado-dng.md">🇪🇸 Español</a></p>

> **This page has been merged into [Exposure and metering](exposure-metering.md) and is no longer updated.** For the M9-specific ISO/DNG traits, see "Usable ISO range and DNG traits" there.

# M9 DNG processing basics

> Model： M9 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: DNG, Lightroom, Capture One, white balance, CCD colour

**In short: The M9 writes open-standard DNG files that Lightroom and Capture One both open directly. Keep the order: white balance → exposure protecting highlights → curve → colour, and go easy on saturation.**

## Background

The M9 records RAW as Adobe DNG (5212×3472, about 18 MP), uncompressed (about 36 MB) or lightly compressed (about 18 MB). DNG is an open standard, so no Leica software is needed; Lightroom was bundled with the camera when new, and Capture One handles DNG too. Shooting DNG+JPEG gives a JPEG for preview/sharing and the DNG for real processing.

## What M9 DNG files are like

No anti-aliasing filter: detail is crisp, but fine patterns (fabrics, buildings) can moiré — both editors have a moiré removal tool.

CCD colour character (community experience): colours run rich, reds and blues are assertive, and skin can go red under warm light. That look is why many people buy an M9. Process gently: little or no added saturation, prefer Vibrance over Saturation.

Dynamic range trails modern CMOS: blown highlights are essentially unrecoverable, and hard shadow lifting brings noise and banding (see [high ISO noise](exposure-metering.md)). Expose slightly under rather than over, and don't plan on big lifts later.

## Basic workflow (Lightroom / Capture One)

1. **Import and back up**: copy the DNGs to the computer and back them up before editing; never overwrite originals.

2. **Lens corrections**: coded Leica lenses are already corrected in-camera for vignetting/colour shift; for third-party or adapted lenses pick the closest lens profile in software or fix vignetting manually (see [lens adapters and third-party lenses](lens-adapters-third-party.md)).

3. **White balance**: click the eyedropper on something that should be neutral grey/white (white wall, grey card, shaded side of a white shirt), then fine-tune temperature to taste. M9 auto WB drifts under tungsten and mixed light, but DNG white balance can be changed losslessly afterwards, so don't obsess in camera.

4. **Exposure**: check the histogram, pull highlights back from clipping first, then set overall exposure; lift shadows only moderately or noise and colour casts come with them.

5. **Curve and contrast**: a gentle S-curve is enough — CCD files already have contrast. Don't crush the blacks; keep some shadow detail.

6. **Colour**: try slightly reducing saturation first; if reds clip, lower red saturation/luminance alone. To keep the M9 look, skip heavy presets (community experience).

7. **Sharpening and noise**: moderate sharpening at low ISO; from ISO 800 up, denoise first (colour noise first), then sharpen.

8. **Export**: sRGB JPEG for the web; archive the DNG originals plus your settings.

## Capture One or Lightroom?

Both process M9 DNG fully. Lightroom has the broader camera-profile and preset ecosystem; Capture One's colour editor and curves are finer-grained. Neither is "officially more accurate" — pick the one you like and use one consistent workflow per set (community experience).

Note: Capture One cannot read Adobe .dcp camera profiles, so check which software any downloaded M9 colour profile is meant for.

## Notes

- Compressed DNG uses non-linear compression at half the size; opinions on quality impact differ — use uncompressed for important work (community experience).
- White balance and exposure edits work on the DNG's raw data; the same edits on JPEG lose far more. Shoot DNG when it matters.

## Common mistakes

- Cranking shadows and saturation first and wrecking both CCD colour and the shadows.
- Editing the JPEG and blaming the camera's colour — check you shot DNG.
- Burying the M9 look under heavy modern-camera presets.
- Keeping only exports, not the DNG originals, leaving nothing to re-edit.

## Sources

- [M9 specifications and DNG format (Photography Bay)](https://photographybay.com/2009/09/06/leica-m9/)
- [Luminous Landscape: M9 first look (DNG and Lightroom)](https://luminous-landscape.com/leica-m9-first-look/)
