<p align="center"><a href="../../01-固件/Leica-M-FilmLab-胶片固件.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/Leica-M-FilmLab.md">🇪🇸 Español</a></p>

# Leica-M-FilmLab Film-Look Firmware [M9/MM firmware]

> Model： M9 / M Monochrom ｜ Type：Firmware ｜ Tags：colour、community

[Back to community firmware list](README.md) | [Back to home](../README.md)
Keywords: film simulation, film looks, straight out of camera, black and white, colour, TMax, Tri-X, Portra, Ektar, Gold200

In one line: multiple film looks built into the M9 / M Monochrom menus —
pick a setting and shoot, with the official Standard look kept.

| Item | Details |
|---|---|
| Author | shanleiguang |
| Original repository (download there) | https://github.com/shanleiguang/Leica-M-FilmLab |
| Licence | When checked on 2026-12-12, the original repository had no LICENSE file; this archive only introduces and links it, and does not re-host the firmware files. Terms of use are as stated by the author |
| Base firmware | M9 based on official 1.216; MM (M Monochrom CCD original, labelled Typ 220 in the author's README) based on official 1.022. The MM version is black-and-white only; there is no colour version |
| Risk level | Flashing. Always keep the official firmware for rollback |

## Versions (checked against the author's repository on 2026-12-12)

| Model | Version | Contents | Install file |
|---|---|---|---|
| M9 | v0.1_bw01 | 4 B&W film looks, colour stays official | m9-1_216_v01_bw01.upd |
| M9 | v0.1_color01 | 4 colour film looks | m9-1_216_v01_color01.upd |
| M9 | v0.1_combined | 4 B&W + 4 colour film looks + Vintage | m9-1_216_v01_combined.upd |
| MM | v0.1_mm01 | 4 B&W film looks | Mm-1_022_v01_mm01.upm |

For checksums, use the SHA-256 values published in the author's repository,
and verify after downloading.

## Film settings (M9 combined version)

Select in the camera's Contrast settings; for colour, set Saturation to the
same name; for black and white, set Saturation to B&W / Vintage.

| Contrast | Colour | Black and white |
|---|---|---|
| Gold/TM | Gold200 | T-Max 100 |
| Portra/3200 | Portra400 | Delta 3200 |
| Standard | Official | Official |
| Ektar/5222 | Ektar100 | Double-X 5222 |
| VS/TriX | E100VS | Tri-X 400 |

MM version, selected in the Contrast settings (menu table from the author's
README):

| Contrast | Film look |
|---|---|
| Low | FP4 Plus |
| Med-low | Acros 100 II |
| Standard | Official |
| Med-high | Double-X 5222 |
| High | Tri-X 400 |

Sample images are in the author's repository.

## Install and rollback (summary of the author's instructions)

1. First keep the official firmware file (M9: m9-1_216.upd; MM: Mm-1_022.upm)
   for rollback.
2. Download the version you want from the author's repository and rename it
   to the official filename (M9: `m9-1_216.upd`; MM: `Mm-1_022.upm`).
3. Put it in the root of the SD card (the outermost level, not in a folder).
4. In the camera: SET → Firmware → Update.
5. Rollback: put the official firmware file back in the card root and go
   through SET → Firmware → Update the same way.

Use a full battery and confirm your model and base firmware version before
flashing; flashing is at your own risk (the author's disclaimer says the same).

## Related projects

- [Official firmware downloads](official-firmware.md): Keep the official firmware ready before flashing — you need it to roll back (official MM 1.022 is in Leica's downloads area; this archive does not re-host .upm files)
- [M Monochrom guide](../03-guides-troubleshooting/m-monochrom-guide.md): How the MM differs from the M9
- [leica-m9-firmware full reverse engineering](../04-research/leica-m9-firmware.md): The theory behind changing the colour: matrices and curves inside the firmware
- [LeicaHacks firmware unpacking](../04-research/leicahacks.md): The early tool for unpacking the stock firmware

## Copyright

This firmware is the work of its author, shanleiguang; this page is only an
introduction and a link. Leica, M9, M Monochrom and the film names are
trademarks of their respective owners.
