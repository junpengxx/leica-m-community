<p align="center"><a href="../../03-指南与自查/曝光与测光.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/exposicion-medicion.md">🇪🇸 Español</a></p>

# M9 exposure and metering

> Model：M9 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: centre-weighted metering, exposure compensation, histogram, metering lock, usable ISO range, DNG traits

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version) — but read it in two halves.** Metering principle, metering lock and exposure compensation apply to all four (all strongly centre-weighted). Differences: the usable-ISO tiers, RGB histogram, colour noise, white balance and the colour passages below apply only to the colour models (M9 / M9-P / M-E, ISO 160–2500, pull 80). The M Monochrom runs ISO 320–10000 (pull 160), has no colour or white-balance issues, and its histogram is luminance — do not copy the colour models' high-ISO tiers onto it.

**In short: The M9 has only strongly centre-weighted metering — no modern multi-zone intelligence. Remember "bright subject: add; dark subject: subtract", meter on the subject first, then compose.**

## Background

The M9 offers aperture priority (A) and manual exposure. Metering is TTL centre-weighted, measured off the bright blades of the first shutter curtain; the manual says it is "strongly center-weighted, essentially only an area in the center of the picture is calibrated to an average gray scale value". It does not recognise faces, skies or backlight — that judgement is yours.

## How metering works: the camera only knows 18% grey

The meter is calibrated to 18% reflectance (mid grey): it assumes the centre is mid-bright and exposes accordingly. Centre on a white wall and it renders grey (underexposed); centre on a black coat and it renders grey (overexposed).

Hence the rule: subject brighter than mid grey (snow, white walls, pale clothes filling the centre) — add compensation; subject darker (black clothes, dark background) — subtract. There is no fixed amount; start around ±0.7–1.3 EV and check the histogram (community experience).

## Three ways to work

**Metering lock (A mode)**: aim the finder centre at the subject or a mid-bright area, press the release to the second pressure point to lock the reading (a small red dot appears above the digits), keep it held, recompose, then fire. Note: changing aperture after locking does not change the locked shutter speed and will mis-expose; metering lock is unavailable with the Soft release setting.

**Exposure compensation**: ±3 EV in 1/3 EV steps, via menu, or by dial after enabling the dial (or dial+release) method under Exp. comp. setup in the menu. It stays in effect until you cancel it — forgetting to reset it is the classic cause of a whole set coming out overexposed.

**Manual exposure**: set aperture and shutter yourself using the LED arrows/dot in the finder. In stable light (indoors, overcast streets) a fixed manual exposure is more predictable than A mode jumping frame to frame (community experience).

## Reading the histogram

Press INFO in playback for the RGB histogram. Piled against the right wall = blown highlights with no detail; against the left = crushed blacks. The M9's CCD has limited highlight headroom: slight underexposure to protect highlights beats overexposure, which cannot be recovered even from DNG (community experience).

The rear screen's brightness is unreliable — looking dark in sunlight does not mean underexposed. Trust the histogram. When you zoom in playback, the histogram recalculates for the displayed area, handy for checking the subject alone.

## Versus modern metering

Modern cameras use multi-zone/evaluative metering with scene and face detection and handle backlight automatically. The M9 has none of that: a backlit portrait with a bright centre will underexpose the face unless you lock metering on the face or add compensation.

The upside is total predictability: the same centre brightness always gives the same exposure. Once "aim the centre at X, add/subtract Y" becomes habit, exposure is steadier than with smart metering (community experience).

## Usable ISO range (community discussion, collected)

No general post-processing workflow here; what follows is the community's long-running consensus, gathered in one place. Individual bodies, temperature and software versions all affect how noise looks — these tiers are a rough consensus, not official figures.

- **ISO is only 160–2500** in 1/3-stop steps (plus pull 80, with less highlight headroom; only for wide apertures in bright light).
- **160–320**: cleanest, best colour and detail, the everyday choice. **640**: still clean, the ceiling most people leave on. **800**: noise becomes visible, colour noise in the shadows first; usable when exposure is accurate. **1250–1600**: noise and colour fade are both obvious; some stop at 800, others shoot to 1600 — it depends on output size and tolerance. **2500**: heavy colour noise and banding, emergency-only; converting to black-and-white looks far better and is the community's usual rescue (community experience).
- **Auto ISO setup**: ceiling 640 or 800 with a minimum shutter speed by focal length (e.g. 1/60 for 35mm) is most people's everyday configuration (community experience). In low light, open the aperture first and use the rangefinder's lack of mirror slap to hand-hold slower speeds, then raise ISO; don't stop down for depth of field at high ISO and end up with noise plus blur.
- **What really decides noise is how much light you let in**: less light from aperture and shutter means more noise; the ISO number cannot create light. Accurate exposure matters more than keeping ISO low.
- **Underexpose-and-push ≈ high ISO**: tests suggest that above ISO 640, underexposing at a lower ISO and pushing in post gives similar quality to shooting at high ISO directly, while protecting highlights; the cost is a near-black preview, no usable histogram, and rising banding/colour-shift risk at 3–4 stops of push (community experience). The safe approach: expose correctly first and raise ISO to 800–1250 as needed; deliberately underexpose by about a stop only to protect highlights or in emergencies, not as a routine.
- **Lifting shadows hard brings banding**: CCD dynamic range trails modern CMOS — blown highlights are essentially unrecoverable, and big shadow lifts bring noise and horizontal/vertical stripes. Forum tests: reviewing while the card is still writing, some SD cards and battery state can make banding worse; shooting single frames and waiting for the write to finish helps (community experience, not an official finding). Long exposures (manual: from around 1/30s, depending on other settings) trigger an equal-length dark frame for noise reduction and take twice as long; that is normal. Slower than 2s, the screen shows a noise-reduction progress message. If banding appears consistently at low ISO with correct exposure, it is not a high-ISO issue — see [common errors](common-errors.md).
- **Noise-reduction order**: high-ISO noise is mostly colour noise — deal with colour noise first, then luminance noise, and don't smear detail away in one pass (community experience).

## DNG versus ordinary RAW

DNG is Adobe's open RAW format, and the M9 writes DNG straight from the camera (5212×3472, ~18 MP) — unlike proprietary RAW formats it does not depend on the maker's software and needs no conversion first. Choose uncompressed (~36 MB) or lightly compressed (~18 MB, non-linear); opinions differ on the quality cost of compression — use uncompressed for important work. Shooting DNG+JPEG, treat the JPEG as preview and quick share; for serious work keep the DNG, since white balance and exposure are adjusted from the raw data, where JPEG loses far more.

One line on editors: Lightroom, Capture One and others open M9 DNG directly (Lightroom was bundled with the camera); pick whichever suits you and keep one consistent workflow per set (community experience). Note that Adobe .dcp camera profiles cannot be read by Capture One — check which software a downloaded M9 colour profile is for. How to actually edit is not taught here.

Traits of the M9 file itself (community experience):

- **No AA filter, saturated colour**: detail is crisp but high-contrast textures (fabric, architecture) can moiré; reds and blues are assertive and skin tones go red under warm light — part of why people buy the M9. Add little or no saturation in post, use vibrance instead of saturation, tame reds separately if they clip, and skip heavy filters or modern-camera presets if you want to keep the M9 look; small adjustments are enough.
- **Auto white balance drifts under tungsten/mixed light**, but white balance can be changed losslessly on DNG afterwards, so don't fuss over it while shooting.
- **Coded Leica lenses are already corrected in-camera** for vignetting and colour shift; third-party or adapted lenses need the closest lens profile chosen manually in software (see [lens adapters and third-party lenses](lens-adapters-third-party.md)).

## Notes

- In A mode the camera picks the shutter speed — watch for speeds too slow to hand-hold; an Auto ISO ceiling can backstop you (see "Usable ISO range" above).
- Backlight, stage light and snow: check the histogram on the first frame, not after the set.

## Common mistakes

- Expecting the M9 to detect backlight — it won't; a bright centre underexposes everything.
- Leaving exposure compensation set for the next set.
- Judging exposure by screen brightness instead of the histogram.
- Changing aperture after metering lock and expecting the shutter speed to follow — it doesn't.

## Sources

- [Leica M9/M9-P technical data (official PDF)](https://leica-camera.com/sites/default/files/pm-29341-Leica-M-9--M-9-P_Technical-Data_en.pdf)
- [M9 instruction manual (metering lock / compensation)](https://manualzilla.com/doc/7016181/leica-m9-instruction-manual)
- [GetDPI forum: M9 ISO 800 vs 640, underexpose-and-push discussion](https://www.getdpi.com/forum/index.php?threads/leica-m9-iso-800-vs-640.42690/)
- [Jim Kasson: M9 progressive underexposure tests](https://blog.kasson.com/the-last-word/leica-m9-progressive-underexposure-examples/)
- [L-Camera-Forum: M9 banding and noise tests](https://www.l-camera-forum.com/topic/188757-m9-banding-and-noise-issues-are-gone/page/5/)
- M Monochrom manual, technical data (centre-weighted metering; ISO 320–10000, pull 160): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0166
