<p align="center"><a href="../../03-指南与自查/镜头识别与6bit编码.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-guias-diagnostico/deteccion-objetivo-6bit.md">🇪🇸 Español</a></p>

# M9 family lens detection and 6-bit coding

> Model：跨机型 ｜ Type：Guides & Troubleshooting

[Back to home](../README.md) | Keywords: 6-bit coding, lens detection, manual lens selection, vignetting, UV/IR

> **Applies to: M9 / M9-P / M-E / M Monochrom (CCD version).** All four have 6-bit detection with Auto / Manual / Off, set the same way. Difference: the M Monochrom has no colour filter array, so the lens data only corrects vignetting (plus EXIF recording and flash linkage) — there is no edge colour shift to fix. Every passage below about colour shift, red edge, or UV/IR filters causing a cast applies only to the colour models (M9 / M9-P / M-E); do not fit a UV/IR filter on the M Monochrom to chase a colour cast.

**In short: coded lens → Auto; uncoded older lens → select it manually.
Get a wide-angle wrong and vignetting and colour shift are both wrong.**

## Background: what it does

Current M lenses carry six black/white marks (6-bit coding) on the
bayonet. A sensor in the camera mount reads the pattern and, together
with the framelines the lens brings up, identifies the lens. The body
uses this for three things:

1. **Vignetting and edge colour correction**, most visible with
   wide-angles at large apertures. Note the body does not know the
   aperture you actually set (M lens apertures are manual), so the
   correction is an approximation based on the lens model, not a
   measurement.
2. **EXIF data**: the focal length is recorded and shown in the INFO
   display.
3. **Dedicated flash control**, e.g. the SF 58 zoom head follows the
   focal length automatically.

Older lenses (from before about June 2006) and most third-party lenses
have no coding, so you tell the body manually. No coding does not
affect focusing or shooting — you just lose automatic correction and
EXIF records.

## What the coding looks like

Take the lens off and look at the mount face: a row of six small pits,
filled with black or white paint, is the code. There is little point
reading the code yourself; just knowing "row of black/white marks =
coded" is enough. Some owners hand-paint codes onto old lenses to fool
the body, but paint wears and a wrong pattern misidentifies the lens;
manual selection gives the same result and is safer for beginners
(community experience).

## Setting it

1. Press **MENU** — **Lens Detection** is the first item.
2. Coded lens: **Auto**.
3. Uncoded: **Manual**, then pick the lens from the list. The list
   shows item numbers; many lenses have the number engraved opposite
   the depth-of-field scale, so match by number when unsure.
4. **Off** disables correction entirely.
5. Remember to change it when you swap lenses; a manual selection does
   not follow the lens. Forgetting this is the most common mistake.

Two notes from the manual:

- The manual list only contains lenses that were sold uncoded.
  Lenses launched after about June 2006 exist only in coded form and
  are not in the list — those have coding anyway, so use Auto.
- Do not leave an uncoded lens on Auto: a chrome mount can reflect
  spurious signals and the body may misidentify the lens. Use Manual
  with the right model, or Off.

Two tri-focal exceptions (manual): the Tri-Elmar-M 16-18-21mm does
not transmit its focal length, so select it manually if you want it in
EXIF; the Tri-Elmar-M 28-35-50mm has mechanical coupling so the body
knows the focal length, and the menu shows only item number 11 625 —
the other versions (11 890, 11 894) are covered by the same setting.

## Getting it wrong

- Wider model than reality: over-correction, brightened and tinted
  corners.
- Narrower model or Off: wide-angle vignetting stays and red/cyan
  edge shift appears (see [Red Edge and Wide-Angle Colour Shift](red-edge.md)).
- The EXIF focal length is wrong too, which muddles later sorting.

## Which focal lengths need it most

- **28mm and wider (especially 21, 18, 16mm)**: vignetting and edge
  shift are strongest; the setting must be right or it shows at once.
- **35mm**: visible vignetting wide open; correct selection helps.
- **50mm and longer**: minor effect, mostly EXIF and flash; still,
  correct selection trims a little vignetting wide open (community
  tests).

## Third-party lenses

Third-party lenses are not in the manual list; the usual approach is
to pick the Leica model closest in focal length and design and test
(community experience). Common pairings collected by the community
(from La Vida Leica's code table — reference only, verify with your
own test shots):

- Voigtländer 15mm f/4.5 → 16-18-21mm at the 16mm setting;
- Zeiss Distagon 18mm f/4 ZM → Super-Elmar-M 18mm f/3.8;
- Zeiss Biogon 21mm f/2.8 ZM, Voigtländer 21mm f/4 →
  Elmarit-M 21mm f/2.8 ASPH (another code table suggests the
  non-ASPH Elmarit-M 21mm f/2.8 for the Zeiss 21mm — the tables
  disagree, to be verified; test both against a white wall);
- Zeiss Biogon 25mm f/2.8 ZM → Elmarit-M 24mm f/2.8 ASPH
  (only for the version converted to 35mm framelines; the 28mm-
  frameline version pairs with a different model).

To verify: photograph a white wall or even sky and check corner
brightness and colour. Over- or under-corrected, try the neighbouring
model. For third-party 35mm and longer, the same-focal-length Leica
model is close enough.

## UV/IR filters: not on the M9, required on the M8

The M8's weak IR cut turned black fabrics purple, so a UV/IR filter on
the lens was mandatory and its corrections assume the filter is fitted.
The M9's thicker cover glass cuts IR much more strongly and Leica
states external UV/IR filters are no longer needed. Leica's FAQ on
sharing lenses between both bodies: at 35mm and longer the filter
can stay on; wider than 35mm it is not recommended, as the filter
causes colour shift in the corners. A plain UV protection filter is a different thing;
whether to use one on the M9 is personal preference.

## Notes

- Make "swap lens = check Lens Detection" a habit.
- When buying a used modern lens, check the coding paint is intact;
  flaking paint can cause misidentification.
- Newer firmware recognises newer lenses (see the version table in
  [M9 / M Monochrom firmware update steps](firmware-update.md)). If a new coded lens is
  not recognised on Auto, suspect old firmware first.

## Common misconceptions

- "Uncoded lenses don't work" — they work fine; select manually or use
  Off. Focusing and exposure are unaffected.
- "Coding tells the body the aperture" — it does not; vignetting
  correction is approximate.
- "Off gives a more original image" — with wide-angles, Off leaves
  vignetting and edge shift that post-processing may not fully fix.
  Selecting the right model is usually better.
- "An M8 UV/IR filter is safer on the M9 too" — the M9 doesn't
  need one; leaving it on is fine at 35mm and longer, but wider
  than 35mm it introduces corner colour shift.

## Lenses that must not be mounted (per the manual)

Most M-mount lenses fit, but the manual lists exceptions: the Hologon 15mm f/8, the Summicron 50mm f/2 with close-focusing range, and the 1954–1968 collapsible Elmar 90mm f/4 must not be used; never collapse a collapsible lens on the camera (the current Macro-Elmar-M 90mm f/4 excepted) — it can damage the body.


## Common 6-bit lens codes

Black=1, white=0, read clockwise with the code area at 12 o'clock. Full table at La Vida Leica (Sources).

| Lens | Code | Pattern | Borrowing third-party |
|---|---|---|---|
| Elmarit-M 21 f/2.8 ASPH | 011000 | ⬜⬛⬛⬜⬜⬜ | Voigtländer 21 f/4、Zeiss Biogon 21 f/2.8 |
| Elmarit-M 24 f/2.8 ASPH | 011001 | ⬜⬛⬛⬜⬜⬛ | Zeiss Biogon 25 f/2.8 |
| Elmarit-M 28 f/2.8 ASPH | 011100 | ⬜⬛⬛⬛⬜⬜ | Zeiss Biogon 28 f/2.8 |
| Summicron-M 28 f/2 ASPH | 011010 | ⬜⬛⬛⬜⬛⬜ | Voigtländer 28 f/1.9 / f/3.5 |
| Summicron-M 35 f/2 IV | 000110 | ⬜⬜⬜⬛⬛⬜ | Zeiss Biogon 35 f/2 |
| Summicron-M 35 f/2 ASPH | 011110 | ⬜⬛⬛⬛⬛⬜ | Voigtländer 35 f/1.7 Ultron |
| Summilux-M 35 f/1.4 ASPH | 011101 | ⬜⬛⬛⬛⬜⬛ | Voigtländer 40 f/1.4 Nokton |
| Summarit-M 35 f/2.5 | 101011 | ⬛⬜⬛⬜⬛⬛ | Voigtländer 35 f/2.5 |
| Summicron-M 50 f/2 IV/V | 100001 | ⬛⬜⬜⬜⬜⬛ | Zeiss Planar 50 f/2 |
| Summilux-M 50 f/1.4 ASPH | 100000 | ⬛⬜⬜⬜⬜⬜ | Voigtländer 50 f/1.5 Nokton、Zeiss C Sonnar 50 f/1.5 |
| Summarit-M 50 f/2.5 | 101100 | ⬛⬜⬛⬛⬜⬜ | Voigtländer 50 f/2.5 |
| Noctilux-M 50 f/0.95 ASPH | 110001 | ⬛⬛⬜⬜⬜⬛ | — |
| APO-Summicron-M 75 f/2 ASPH | 100100 | ⬛⬜⬜⬛⬜⬜ | — |
| Summilux-M 75 f/1.4 | 100011 | ⬛⬜⬜⬜⬛⬛ | — |
| APO-Summicron-M 90 f/2 ASPH | 100101 | ⬛⬜⬜⬛⬜⬛ | — |
| Elmarit-M 90 f/2.8 | 100110 | ⬛⬜⬜⬛⬛⬜ | — |

Borrowing affects in-camera correction and EXIF only; verify on a white wall. Full table here: [Full 6-bit code table](full-6bit-code-table.md)

## Sources

- M9/M9-P manual, lens detection section (Auto/Manual/Off, manual list
  scope, tri-focal notes):
  https://www.libble.eu/leica-m9p/online-manual-692091/?page=0128
- La Vida Leica: Leica Lens Codes (code table, third-party pairings):
  https://lavidaleica.com/content/leica-lens-codes
- Ken Rockwell: Leica M9 Lens Compatibility (manual list, what coding
  does):
  https://www.kenrockwell.com/leica/m9/lens-compatibility.htm
- Chuck Hawks M9/M9-P review (vignetting tests with manual selection):
  https://chuckhawks.com/leicaM9_camera.htm
- yukosteel: 3D-printable 6-bit coding template (STL) and coding overview:
  https://www.printables.com/model/857677-leica-m-mount-6bit-lens-coding-template/files
- Listed in this archive: [uncoded lens-metadata fixer](../02-tools-repair/uncoded.md) (rewrites borrowed-code lens names in DNG files)
- M Monochrom manual (menu includes Lens detection, 6-bit coding recognition): https://manualmachine.com/leica/10771/1339199-user-manual/

