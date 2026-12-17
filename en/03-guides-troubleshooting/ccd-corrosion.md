<p align="center"><a href="../../03-指南与自查/CCD脱膜自查.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/corrosion-ccd.md">🇪🇸 Español</a></p>

# M9 family CCD corrosion check

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: delamination, sensor corrosion, white spots, CCD ID, used M9

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** All four corrode — the M Monochrom has the same cover-glass corrosion (Leica's 2014 statement named exactly these four models; see Sources). The only difference is the test setting: "lowest ISO (160)" below is the colour models' base ISO; the M Monochrom's base is ISO 320 (160 is a pull setting) — shoot the test at 320, the reading method is identical.

**In short: shoot a defocused blue sky or pale wall at a small aperture and view it at 100% — spots with a white halo that survive cleaning mean corrosion; plain dark dots are usually just dust.**

## Background: what this problem is

The sensors of the M9 / M9-P / M-E / M Monochrom (CCD version) sit behind a
IR-cut cover glass that can itself corrode/oxidise (its coating protects it insufficiently), showing up in photos as
**small spots with a white halo**, most obvious at small apertures
(f/5.6–f/22) and often invisible in everyday wide-aperture photos.
This is not dirt on the surface, so wiping will not remove it.

Confirmed timeline:

- Leica publicly acknowledged the problem at the end of 2014 and replaced
  affected sensors free of charge at the time.
- On 30 June 2015 Leica announced the new-generation sensor (different
  cover glass) was developed and entering field testing; on 1 September
  2015 it announced replacements with the new generation were beginning for
  the M9 / M9-P / M-E (M Monochrom shortly after). Note: a sensor replaced
  in June–August 2015 is not necessarily the improved version — go by the
  service paperwork date plus the CCD ID below.
- In August 2020 Leica announced that this CCD was discontinued and sensor
  replacement would no longer be offered, replaced by trade-in offers on new
  cameras for confirmed affected bodies. Leica's repair page still states:
  CCD production discontinued, defective sensors cannot be replaced, other
  repairs remain possible until further notice, contact Customer Care for
  trade-in terms (subject to Leica's current policy).

So when buying used today, the key question is not "is it under warranty"
but **was this sensor replaced with the improved version, and does it show
corrosion now** — answered by paperwork plus a test shot.

## How to check it yourself (5 minutes)

1. Set ISO to the minimum (160); shoot DNG+JPEG or JPEG only.
   JPEG is easy to inspect and to send to a seller or repairer.
2. Fit a 35mm or 50mm lens and stop down to the smallest aperture
   (f/16 or f/22). Avoid wide-angles: their edge colour shift
   (see [red edge](red-edge.md)) muddies the judgement.
3. Point at a clear sky or a pale wall: focus at the closest distance for
   the sky, at infinity for the wall — either way, make the image completely
   out of focus. The more even the surface, the better; avoid cloudy skies.
4. Move the camera gently during the exposure to blur away background
   detail, leaving only marks on the sensor. Do not overexpose to pure
   white — that washes out pale spots. Aim for light blue / light grey
   with visible tone.
5. View the photo on a computer at 100% and scan the corners and centre.
   Do not judge on the camera's small screen; the spots are too small.
6. If unsure, shoot again in the other orientation (portrait vs. landscape):
   spots that stay fixed in frame coordinates and remain with a different
   lens are on the sensor, not on the subject or the lens.

## Reading the result: corrosion vs. dust vs. fungus

| What you see | Most likely | Next step |
|---|---|---|
| Spots with a white-edged halo, like tiny water stains, still there after cleaning | **Corrosion / delamination** | See "If you find corrosion" below |
| Small dark dots with firmer edges, obvious at small apertures, gone wide open | Ordinary dust | Clean the sensor and re-shoot to compare; see [sensor cleaning](sensor-cleaning.md) |
| Thread-like, branching marks, like tiny twigs or cobwebs | Fungus (usually in the lens, rarely on the sensor) | Rule out the lens first; if confirmed on the sensor, do not keep wet-cleaning — send it for professional cleaning/inspection |
| A bright line or a whole row of bad pixels | Not corrosion; possibly a bad line / hot pixels | See the repair-tools pages; do not treat it as corrosion |

Three cautions:

- **Dust and corrosion often coexist.** Dark dust dots plus white-halo spots
  in the same frame is a common combination; "some spots cleaned off"
  does not clear the sensor.
- Judge in this order: shoot → clean → shoot again with the same settings.
  What disappears was dust; white-halo spots unchanged in place and shape
  are corrosion.
- Fungus and corrosion can be hard to tell apart in a photo. If you cannot
  tell, do not guess — send the original file to a repairer or Leica
  customer service. That beats wiping ten times.

## Supporting evidence (not a substitute for the test shot)

- CCD ID in the hidden menu: multiple sources agree that **15 or 16** is
  the improved sensor (how to get there: see
  [shutter count](shutter-count.md)). "15 and above" online is shorthand;
  no evidence of 17 or higher has been found, and lower numbers such as
  ID 11 are not evidence of the improved version. This is still community
  experience, not an official criterion.
  When buying used, still ask for replacement documentation (Leica service
  paperwork with a date) and do the sky test yourself.
- The firmware version cannot prove whether the sensor has been replaced,
  and neither can the body serial number's age.
- If a seller claims "sensor replaced" but has no paperwork, treat it as
  not replaced and negotiate from the test-shot result.

## If you find corrosion: realistic options

1. **Contact Leica customer service first** to confirm the current trade-in
   policy: whether your body is accepted, which models are offered, and on
   what terms. Policies and model lists change; do not decide from prices
   in old forum posts.
2. **Independent cover-glass replacement**: some repairers replace only the
   cover glass. Prices and methods vary widely by country and shop, so this
   page lists no quotes. Before sending it in, ask clearly: what glass is
   fitted (IR-cut or not, thickness vs. original), whether colour-shading
   recalibration and rangefinder recalibration are included, how long the
   warranty is, and whether the M Monochrom (CCD version) is accepted
   (varies by shop; public acceptance at a surcharge exists — confirm in writing first).
3. **Keep using it**: with few spots that only show at small apertures on
   even backgrounds, everyday wide-aperture shooting may be barely affected,
   and spots can be cloned out in post. But corrosion does not heal itself,
   and multiple records show the spots spreading/worsening over time,
   at a rate that varies by body with no single figure — shoot a test
   frame before important work.
4. **Sell it on**: disclose the corrosion and include the test image.
   Undisclosed corrosion is the most common dispute in used M9 sales.

## Notes

- Don't scrub the sensor yourself; scratches from improper cleaning were
  not covered by Leica's warranty/goodwill handling at the time, and
  scratches plus corrosion make later judgement harder.
- Keep the original test file. For Leica, a repairer, or a seller dispute,
  the full-size JPEG/DNG is the useful evidence; a screenshot is not.
- When inspecting a used body, do this check together with the
  [rangefinder check](rangefinder-check.md) and
  [shutter count](shutter-count.md) before discussing price.

## Common misconceptions

- "No spots in wide-aperture photos = no corrosion": wrong. Corrosion shows
  at small apertures; you must shoot the test as described.
- "CCD ID 15/16 means no test needed": that is community experience, not an
  official criterion, and the number cannot prove the sensor's current state.
- "Clean it more and it will come off": the corrosion is in the cover-glass
  glass itself. Harder wiping only adds scratches.
- "Leica still replaces it free": free and later paid replacement have both
  ended; since August 2020 the official route is trade-in only
  (subject to current policy).

## Sources

- Leica repair page (CCD discontinued, no replacement, trade-in via Customer Care): https://leica-camera.com/en-DK/repair-maintenance
- Red Dot Forum, corrosion test method and trade-in programme update: https://www.reddotforum.com/content/2024/12/leica-adds-sl3-option-to-ccd-sensor-corrosion-upgrade-program/
- Red Dot Forum, 2014 acknowledgement and improved-sensor updates: https://www.reddotforum.com/content/2017/05/leica-issues-update-on-ccd-corrosion/
- Red Dot Forum, 30 June 2015: new-generation sensor enters field testing: http://www.reddotforum.com/content/2015/06/leica-announces-permanent-fix-for-ccd-sensor-corrosion-on-m9m9-pmmm-e-models/
- Leica Rumors, 1 September 2015: new-generation replacements begin: https://leicarumors.com/2015/09/01/update-on-the-leica-ccd-sensor-issue-for-the-leica-m9m9-pm-em-monochrom-cameras-2.aspx/
- Kolari Vision, CCD ID 15/16 and cover-glass corrosion mechanism: https://kolarivision.com/product/leica_m9_repair/
- August 2020 CCD discontinuation report: https://www.diyphotography.net/leica-discontinues-m9s-ccd-sensors-you-can-no-longer-replace-defective-ones/
- 8 Camera (London): M9 sensor corrosion teardown and pre-purchase checks (2026-11-30): https://8camera.com/stories/leica-m9-sensor-corrosion
- Leica's official December 2014 statement (names M9 / M9-P / M Monochrom / M-E as all affected by sensor-glass corrosion): https://leicarumors.com/2014/12/10/leica-cameras-official-response-on-the-m9-sensor-white-spotscorrosion-issue.aspx/
- Imaging Resource, Leica acknowledges M-series sensor corrosion (affected models include the M Monochrom): https://www.imaging-resource.com/news/leica-acknowledges-m-series-sensor-corrosion-issues-will-replace-affected-s/
