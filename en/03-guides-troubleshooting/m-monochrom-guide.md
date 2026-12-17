<p align="center"><a href="../../03-指南与自查/M-Monochrom使用要点.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/guia-m-monochrom.md">🇪🇸 Español</a></p>

# M Monochrom (CCD original) — what is different

> Model：M9 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: M Monochrom, MM, black and white, Bayer array, B&W filters, yellow filter, orange filter, red filter, green filter, blown highlights, ISO 10000

**In short: The MM is not "the M9's black-and-white mode" — its sensor has no colour filters at all. You gain sharpness and usable high ISO; in exchange, colour information is gone for good and blown highlights are truly gone.**

## Which camera this is

Announced on 10 May 2012, the M Monochrom is the black-and-white version of the M9 platform: same body, same 18 MP full-frame CCD (5212×3468), same finder and controls, order no. 10760 (black). Leica's official name is simply "M Monochrom", with no Typ number like later models; used listings and the community often write M9 Monochrom or MM, and some label it Typ 220 (the idea that it shares the M-E's type number is not confirmed in official documents — to be verified). Don't confuse it with the 2015 M Monochrom (Typ 246): that is a 24 MP CMOS camera with live view, a different machine.

Corrosion risk is the same as the M9 — do the sky test before buying used, see [CCD corrosion check](ccd-corrosion.md). Firmware is its own line (.upm files, latest 1.022); M9 .upd files do not work, see [Firmware downloads](../01-firmware/official-firmware.md).

## No Bayer array: what that means

On the M9 every pixel sits behind a red, green or blue filter (the Bayer array), so each pixel records one colour and software interpolates the rest (demosaicing). The MM removes that colour filter layer entirely (the IR-cut filter remains; no low-pass filter, same as the M9), so every pixel records a true luminance value. Three direct consequences:

- **No colour information**: the file is greyscale from birth. There is no white balance to adjust later and no colour channels to mix. To change how blue sky, red lips and green leaves relate in brightness, you must use a coloured filter in front of the lens before shooting (see below) — afterwards it cannot be changed.
- **More light reaches the sensor**: with no filters absorbing light, sensitivity is about a stop higher — base ISO 320 (M9: 160), maximum 10000 (M9: 2500).
- **No interpolation**: every pixel is measured, so detail is not softened by demosaicing and noise is not spread to neighbouring pixels by an algorithm.

## Resolution and sharpness: same megapixels, more detail

The MM and M9 are both 18 MP with the same file dimensions, but real resolving power is clearly higher. Leica's launch claim was "100% sharper than black-and-white from a comparable colour camera" — that is marketing. Independent measurement (Erwin Puts, same lens and conditions against the M9-P) found limiting resolution rising from about 53 to about 68 line pairs/mm, roughly a quarter higher. In practice edges are clean, fine texture (hair, fabric, distant architecture) stays crisp without jaggies, and 100% view holds up (community experience). As on the M9 there is no low-pass filter, so regular patterns can still moiré — just never in colour.

## ISO range and high-ISO behaviour

- **ISO 320–10000** in 1/3-stop steps, plus a Pull 160 setting. Pull 160 is really ISO 320 given one extra stop of exposure and then darkened, costing about a stop of highlight headroom; for wide apertures in bright light use an ND filter instead (community experience; same logic as the M9's Pull 80).
- **320–1250**: very clean, use freely. **2500**: still very clean, with only a hint of fine monochrome noise in the shadows; several reviewers found it looks like roughly ISO 320 on the M9. **5000**: noise is visible but resembles fine film grain; most people are happy to use it. **6400–10000**: shadow noise and shrinking dynamic range are obvious, and 10000 is an emergency setting; the saving grace is that the noise is luminance-only at every setting, with no colour noise, so it looks far cleaner than M9 high ISO converted to black and white (community experience).
- An Auto ISO ceiling of 2500 (conservative) to 5000 (night work first) is a common setup (community experience). At high ISO don't lift shadows hard afterwards — noise and banding live there; expose the subject properly instead.

## Black-and-white filters: tonal relations are decided at the lens

One rule: a filter lightens colours similar to itself and darkens opposite colours. With no colour channels in the file, this is the only way to control how bright a given colour renders in black and white, and it must be fitted before the shot.

| Filter | Typical effect | Exposure cost (approx.) |
|---|---|---|
| Yellow | Darkens blue sky slightly, clouds stand out, cuts haze; gentle on skin. The everyday leave-on choice | ~1 stop |
| Orange | Stronger sky darkening and cloud contrast; architecture and rock gain relief | ~1.3 stops |
| Red | Sky goes near-black, clouds dramatic, foliage darkens; skin can go too pale | ~3 stops |
| Green | Foliage lightens; blue sky and reds (lips, blemishes) darken. For vegetation and some portraits | ~2 stops |

The MM meters TTL (through the lens), so the camera largely compensates for a filter automatically — no manual compensation needed. Only for deep red do some sources say metering drifts and about +1 stop extra is needed; sources disagree, so with a red filter take a test frame and check the histogram first (community experience). The light loss is real: a yellow filter eats about a stop, handing back the MM's sensitivity advantage, so in low light take the filter off and spend ISO instead.

## Exposure and highlights: clipped is clipped

This is the biggest handling difference from a colour camera. On a colour sensor, blown highlights usually mean one channel has clipped while the other two still hold data that post-processing can partly recover. The MM has a single luminance channel: once a pixel saturates it is pure white, and no DNG slider brings it back. Combined with the CCD's limited highlight headroom, skies, white walls and skin highlights blow easily.

Working points (community experience):

- **Underexpose rather than over**: in high-contrast light, dial in −1/3 to −2/3 EV to protect highlights. Midtones and shadows hold a great deal of information, and lifting them later costs far less than losing highlights. Metering is still the M9's strongly centre-weighted pattern — "bright subject add, dark subject subtract" still applies, see [Exposure and metering](exposure-metering.md).
- **Use the RAW histogram and clipping warnings**: the MM's histogram is based on raw data (unaffected by white balance or preview rendering — a point Leica made at launch), so a pile-up against the right wall is real clipping; the body also has highlight/shadow clipping warnings finer than the M9's. Check the first frame, not after the set.
- Screen brightness is unreliable; judge exposure by the histogram (same as the M9).

## DNG post-processing, black-and-white specifics

Only what differs from a colour RAW file; no general editing workflow here.

- **No white balance, no channel mixing**: white-balance sliders do nothing meaningful to an MM file (there is no colour in it), and the colour-channel weights of a black-and-white conversion panel do not exist. What you can adjust is exposure, curves, contrast and local brightness — so filter choice and exposure decide most of the picture, and post is "printing", not re-mixing colours.
- **In-camera contrast, sharpness and toning (sepia / cold / selenium, two strengths each) affect JPEG only**; DNG always stores the original data (stated in the manual). Shooting DNG+JPEG, set the JPEG to a toning you like as a preview and keep the DNG for serious work.
- **DNG files are about 36 MB** (uncompressed). Early official data sheets also printed an "18 MB compressed" line, which conflicts with the manual's technical data (uncompressed 36 MB only) and with hands-on reports; whether a compression option exists is to be verified — check your own camera's menu and budget card space at 36 MB per frame.
- **Sharpen sparingly**: with no demosaicing softness, default sharpening is usually enough; push it and white edges appear first. Noise reduction is luminance-only, and many owners keep the high-ISO grain as it is (community experience).
- Lightroom and Nik Silver Efex Pro 2 were bundled with the camera at launch; today's mainstream RAW converters open MM DNGs directly.

## Versus converting an M9 file to black and white

| | M Monochrom | M9 colour, converted later |
|---|---|---|
| Colour information | None, irreversible | Kept; re-mix freely, or output colour |
| Tonal control | Physical filter before the shot | Channel mixing afterwards, unlimited trials |
| Detail / sharpness | Every pixel measured; clearly sharper at equal megapixels | Demosaiced interpolation; slightly softer detail |
| ISO | 320–10000, clean at 2500, no colour noise | 160–2500, colour noise obvious above 800 |
| Blown highlights | Single channel; clipped is lost | Unclipped channels often allow partial recovery |
| Post freedom | Low: exposure and curves | High: colour mix and white balance all adjustable |

In one line: if you know you shoot only black and white and want the detail and high ISO, choose the MM; if you want to keep the colour option and decide the black-and-white mix later, converting M9 files is more flexible.

## Notes

- Base ISO 320 with a fast lens in bright sun runs out of shutter speed quickly (maximum 1/4000); an ND filter beats Pull 160.
- Red and orange filters redistribute the tones, so re-check the histogram after fitting one instead of trusting your no-filter compensation habits.
- Firmware is .upm only (latest 1.022), not interchangeable with M9 .upd files; the community FilmLab firmware has an MM version with four black-and-white film looks, see [Leica-M-FilmLab](../01-firmware/Leica-M-FilmLab.md).

## Common mistakes

- **"I can recover colour / re-mix tones later"**: you cannot. The sensor never recorded colour; no software invents it.
- **"Same 18 MP as the M9, so same sharpness"**: same pixel count, but measured pixels versus interpolated ones — measured resolving power is about a quarter higher.
- **"Blown highlights come back with a slider"**: a saturated single channel holds no data to recover; protect highlights while shooting.
- **"Pull 160 is a cleaner low ISO"**: it overexposes by a stop and darkens, so highlight headroom is smaller, not larger.
- **"Filters need manual exposure compensation"**: TTL metering compensates automatically; only deep red is worth a test frame.
- **"Typ 246 firmware/accessories fit"**: the 246 is a different CMOS camera; its firmware is entirely separate.

## Sources

- Leica launch release and technical data (10 May 2012; ISO 320–10000/Pull 160, 5212×3468, RAW histogram, toning): https://www.dpnow.com/articles/8682/
- Leica Wiki (L-Camera-Forum): M Monochrom technical data, order no. 10760 https://wiki.l-camera-forum.com/leica-wiki.en/index.php?title=M_Monochrom&oldid=38646
- DPReview: no Bayer array, unrecoverable highlights, how Pull 160 works, ~34.7 MB DNG https://www.dpreview.com/reviews/6230855503/leica-m-monochrom/
- Red Dot Forum review: ISO 2500/6400 look, Pull 160 costing a stop of dynamic range https://www.reddotforum.com/content/2012/05/leica-m-monochrom-review-529/
- Amateur Photographer review: same KAF-18500 CCD without colour filters, base ISO 160→320 https://amateurphotographer.com/review/leica-m-monochrom/
- Erwin Puts measurements: limiting resolution ~53 lp/mm (M9-P) vs ~68 lp/mm (MM) https://photo.imx.nl/camera/Leica-camera/
- La Vida Leica: B&W filter effects and exposure factors, TTL metering notes https://lavidaleica.com/content/using-filters-bw-photography
- Børge Indergaard, hands-on: actual exposure shifts with yellow/orange/red filters on the MM https://indergaard.net/2012/12/18/leica-m-monochrom-and-color-filters/?replytocom=1195
- Ashwin Rao field report: highlights blow easily, −1/3 to −2/3 EV to protect them https://www.stevehuffphoto.com/2012/09/24/new-york-city-seen-through-the-leica-m-monochrom-a-review-by-ashwin-rao/
- M Monochrom manual (contrast/sharpness/toning affect JPEG only): https://www.libble.eu/leica-m-monochrom/online-manual-692089/?page=0120
