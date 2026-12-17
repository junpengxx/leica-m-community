<p align="center"><a href="../../01-固件/leicam8-mod.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/leicam8-mod.md">🇪🇸 Español</a></p>

# LeicaM8-mod [M8 firmware]

> Model：M8 ｜ Type：Firmware ｜ Tags：community

[Back to research list](../all-projects.md) | [Back to home](../README.md)

**In short: Adds Kodachrome 64 and Portra 160 film looks to the Leica M8's in-camera JPGs, so shots come out with a film feel and no editing.**

| Item | Detail |
|---|---|
| Author | @lukebaze |
| Original repo | [lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod) |
| Licence | MIT (per the badge in the original repo) |
| Camera | Leica M8, firmware 2.014 (tested by the author on one M8; M8.2 support is not stated in the original repo) |

## Plain-English introduction

The M8's straight-out-of-camera JPGs use Leica's own colours. This project changes the colour tables the camera uses to make JPGs, turning two of the colour-space settings into film looks: Adobe RGB gives Kodachrome 64 (Kodak's classic slide film, rich colour), ECI RGB gives Portra 160 (Kodak's portrait negative film, gentle skin tones), sRGB stays Leica stock, and sRGB with saturation set to Low is black & white. The two looks are modelled from Kodak's official datasheets, not eyeballed filter presets.

It can also be combined with the 14-bit DNG patch when flashing. A 14-bit DNG is a raw file that records far more tonal steps (16,384 levels, where the M8's stock DNG has only 256), so lifting shadows and pulling highlights in editing breaks up much less. Combined, one flash gives you both film looks, Leica stock colour, black & white, and the 14-bit raw file.

Who it suits: people who like shooting the M8 as-is but want a film feel without colour-grading every frame in Lightroom. It does not suit anyone who wants nothing to do with flashing — this is unofficial firmware going into your camera.

## What it does

- Three in-camera JPG looks: Leica stock (sRGB), Kodachrome 64 (Adobe RGB), Portra 160 (ECI RGB), plus black & white (sRGB + Low saturation).
- Combines with gasdevmco's 14-bit DNG patch: every shot produces a JPG and a 14-bit raw file (.RAW, opens directly in Lightroom; rename to .DNG for other software).
- User profiles 1–3 can each store a look plus exposure compensation for one-press switching (profile 0 is the factory default and cannot be saved).
- Extra looks can be loaded from .LUT files on the SD card; they last until power-off and do not affect Kodachrome / Portra / black & white.

Note: the film look lives in the JPG only; the raw file stays raw data. Adobe RGB and ECI RGB JPGs need colour-managed viewing (Lightroom, the system Photos app and browsers are fine); convert to sRGB before posting to apps that ignore colour profiles, or colours will look washed out.

## How to use it, and cautions

You need: an M8 on firmware 2.014, the official 2.014 firmware file (the repo does not include Leica firmware — bring your own), and a computer that can run Python 3 (used to patch the official file and build the update). The build commands and recommended profile settings are in the original README; copy them as-is, no programming needed.

Flashing risk and rollback (important):

- This is experimental firmware; the author states clearly that you flash at your own risk, and so far it has been tested on one M8.
- Before flashing, prepare a separate card holding only the stock `m8-2_014.upd`. Flashing that file back is the rollback.
- Flash on a full battery; it takes about 3 minutes and the progress bar pauses near 60% — do not touch the switch, battery or card meanwhile.
- Flashing resets every setting, so user profiles must be saved again afterwards.
- If something goes wrong: pull the battery first (not the power switch, not the card), power on, set Compression to JPG fine, then flash the stock file from the rescue card.

## Related projects

- [m8-firmware-refresh combined patch](m8-firmware-refresh.md): The combined patch already bundles the film look with other features
- [leica-m8-firmware 14-bit DNG patch](leica-m8-firmware.md): The 14-bit DNG patch, which can be merged with the film look
- [Leica-M-FilmLab film-look firmware](Leica-M-FilmLab.md): The equivalent film-look firmware for the M9

## Support the author

If you find it useful, star the original repo: [lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod)
