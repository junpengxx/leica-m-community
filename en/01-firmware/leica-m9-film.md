<p align="center"><a href="../../01-固件/leica-m9-film.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/leica-m9-film.md">🇪🇸 Español</a></p>

# leica-m9-film film-filter firmware [M9 firmware]

> Model：M9 ｜ Type：Firmware ｜ Tags：colour、community

[Back to community firmware](README.md) ｜ [Back to M9 model page](../models/M9.md) ｜ [Back to home](../README.md)

In one line: community firmware adding film filters to the M9; filter files live in a FILM folder on the SD card and are picked in the menu, so swapping filters needs no reflash. This page only introduces and links back to the original repository; no firmware files are mirrored or rehosted here.

| Item | Detail |
|---|---|
| Author | @ZexinLiu725 |
| Original repository | https://github.com/ZexinLiu725/leica-m9-film |
| License | MIT (LICENSE added by the author on 2026-12-18); source in src/film-sd/ and tools/, promo images in promo/, build notes in BUILDING.md; upstream Pro Max licence kept in third-party/ |
| Applies to | Leica M9 (author's stated scope; M9-P / M-E / M Monochrom unverified, to be confirmed) |
| Foundation | Built on LiJianle's [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md); the author credits its menu, white balance, JPEG and Profile linkage |

## Introduction

The author layers external film filters on the Pro Max foundation: GR positive film (several strengths), GR negative film, Kodak 5207, Kodak TX400 and Kodak UM400 looks as .M9F files in a FILM folder on the SD card, scanned at startup and selected in the menu. The author says the positive-film colours were fitted against a real Ricoh GR shooting the same scenes and are still being refined; see the original repository for samples.

## What it does / cautions

- What it does: film-look colours straight out of the M9 JPEG pipeline, with external filters that avoid reflashing.
- Cautions: flashing modified firmware carries bricking and warranty risk; charge fully and keep an official-firmware card ready for rollback. Downloads and flashing instructions are solely as in the author's repository; this archive provides no firmware download.
- License status: open source under MIT; this page introduces and links back only, no firmware mirrored.
- The author notes the current RC3 has no reported real-camera verification yet; simulator results are not proof. Charge fully and keep official firmware ready for rollback.

## Related projects

- [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md)
- [Leica-M-FilmLab film-look firmware](Leica-M-FilmLab.md)

---

Star the original repository to support the author: https://github.com/ZexinLiu725/leica-m9-film
