<p align="center"><a href="../../03-指南与自查/高ISO噪点与可用范围.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/iso-alto-ruido.md">🇪🇸 Español</a></p>

> **This page has been merged into [Exposure and metering](exposure-metering.md) and is no longer updated.** For the M9-specific ISO/DNG traits, see "Usable ISO range and DNG traits" there.

# M9 high ISO noise and usable range

> Model： M9 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: ISO, noise, banding, usable limit, pushing underexposure

**In short: M9 ISO runs 160–2500 (plus pull 80). Community consensus, roughly: clean to 640, noise visible from 800, 1250–1600 usable depending on scene, 2500 for emergencies or black-and-white.**

## Background

Sensitivity is ISO 160–2500 in 1/3 steps, manual or auto (with a settable ceiling); there is also a pull ISO 80 with less highlight headroom, mainly for wide apertures in bright light. This is a 2009 CCD — high ISO is its clear weakness versus modern CMOS, so set expectations before buying.

## By ISO step (community experience)

**ISO 160–320**: cleanest, best colour and detail; the everyday choice.

**ISO 640**: still clean; the ceiling many owners leave set.

**ISO 800**: noise becomes visible, colour noise in shadows first; usable with accurate exposure.

**ISO 1250–1600**: noise and colour loss both obvious; usable after noise reduction depending on scene. Some stop at 800, others use 1600 — it depends on output size and tolerance.

**ISO 2500**: heavy colour noise and banding; most verdicts call it an emergency setting. Converting to black-and-white helps a lot.

## Noise and banding

High-ISO noise is mostly colour noise: reduce colour noise first in post, then luminance, and don't flatten detail with one slider.

Lifting shadows hard can reveal banding — regular horizontal/vertical stripes. Forum tests suggest reviewing while the buffer writes, certain SD cards and battery voltage can worsen it; single shots, letting writes finish, helps (community experience, not an official finding).

Exposures of 2 seconds or longer trigger automatic dark-frame subtraction, doubling the wait. That is normal.

## Pushing underexposure: possible, not a routine

Tests suggest the M9 is near "ISO-less" above ISO 640: at the same aperture/shutter, underexposing at low ISO and pushing in post looks similar to shooting high ISO, with better highlight protection. The costs: near-black review images, a useless histogram, and more banding/colour shift when pushing 3–4 stops (community experience).

Safer approach: expose correctly first (open up, slow the shutter to your hand-holding limit) and raise ISO to 800–1250 as needed; deliberately underexpose by about a stop only to protect highlights or in emergencies.

Either way, light is what decides noise: less light from aperture and shutter means more noise. The ISO number cannot create light.

## Practical settings

Auto ISO ceiling at 640 or 800 with a minimum shutter speed matched to focal length (e.g. 1/60 for 35mm) is the common everyday setup (community experience).

In low light, open the aperture and use the rangefinder's slower hand-holdable speeds (no mirror slap) before raising ISO.

Reduce colour noise before output; black-and-white conversion is the usual rescue for ISO 1600–2500.

## Notes

- Individual bodies, temperature and software versions shift results; the steps above are rough community consensus, not official figures.
- Banding that shows reliably at low ISO with normal exposure is not a high-ISO trait — see [common errors](common-errors.md) and the hot-pixel repair page.

## Common mistakes

- Expecting clean ISO 6400 like a modern camera — the M9 stops at 2500.
- Routinely underexposing 3 stops and pushing: black reviews and banding risk.
- Stopping down for depth of field at high ISO until shutter speeds blur — noise plus blur.

## Sources

- [Leica M9/M9-P technical data (official PDF, ISO range)](https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf)
- [GetDPI forum: M9 ISO 800 vs 640, pushing discussion](https://www.getdpi.com/forum/index.php?threads/leica-m9-iso-800-vs-640.42690/)
- [Jim Kasson: M9 progressive underexposure tests](https://blog.kasson.com/the-last-word/leica-m9-progressive-underexposure-examples/)
- [L-Camera-Forum: M9 banding and noise tests](https://www.l-camera-forum.com/topic/188757-m9-banding-and-noise-issues-are-gone/page/5/)
