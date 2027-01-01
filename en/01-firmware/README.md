<p align="center"><a href="../../01-固件/README.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/README.md">🇪🇸 Español</a></p>

# Firmware

[Home](../README.md) ｜ [All projects](../all-projects.md) ｜ Two-axis taxonomy: model (M8/M9 family/M240/M10/M11/cross-model) × type (firmware/tools & repair/guides & troubleshooting/research/resources)

| Name | Model | Type |
|---|---|---|
| [Leica-M-FilmLab Film-Look Firmware [M9/MM firmware]](Leica-M-FilmLab.md) | Cross-model (M9/MM) | Firmware |
| [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md) | M9 | Firmware |
| [leica-m8-atelier M8 firmware](leica-m8-atelier.md) | M8 | Firmware |
| [leica-m8-firmware M8 firmware](leica-m8-firmware.md) | M8 | Firmware |
| [leica-m9-film film-filter firmware M9 firmware](leica-m9-film.md) | M9 | Firmware |
| [Darkroom 9 film simulation firmware M9 firmware](darkroom-9.md) | M9 | Firmware |
| [Flying German application-loader firmware M9 firmware](flying-german.md) | M9 | Firmware |
| [LeicaM8-mod M8 firmware](leicam8-mod.md) | M8 | Firmware |
| [m8-firmware-refresh M8 firmware](m8-firmware-refresh.md) | M8 | Firmware |
| [Firmware Downloads](official-firmware.md) | Cross-model (M8/M9/MM) | Firmware |
| [(Firmware name)](template-community-firmware.md) | Cross-model (template) | Firmware |

---


[Back to home](../README.md) | Keywords: modified firmware, film simulation, film looks, straight-out-of-camera colour, flashing, rollback

This section lists modified firmware by community authors, for example
film-look firmware in different colours. It is kept separate from Leica's
official firmware in [01-firmware](official-firmware.md) to avoid confusion.

> Risk level: **flashing**. Flashing modified firmware carries a risk of
> bricking the camera. Before flashing, prepare a card with the official
> firmware for rollback, work with a full battery, and follow the
> [firmware update steps](../03-guides-troubleshooting/firmware-update.md).

## Listing principles

- If the author has open-sourced it on GitHub: this section only provides
  an introduction + a link to download from the author's own repository.
  Nothing is re-hosted, renamed, or passed off as ours. The licence is
  whatever the author's repository states.
- One page per firmware, stating clearly: author, original repository link,
  which official version it is based on, which film looks it offers, sample
  images, supported models, how to flash and roll back, and known issues.
- Without the author's permission, nobody else's firmware files are
  re-hosted in this repository.

## Listed highlights

Highlights only — the full firmware list (including the M8 firmware entries) is the table at the top of this page.

| Firmware | Author | Looks / features | Original repository | Status |
|---|---|---|---|---|
| [Leica-M-FilmLab film-look firmware](Leica-M-FilmLab.md) | shanleiguang | M9: 4 B&W + 4 colour film looks (combinable); MM: 4 B&W film looks | https://github.com/shanleiguang/Leica-M-FilmLab | Introduction listed; download from the original repository |
| ⭐ [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md) | @LiJianle | UI redesign, DELETE quick panel, film simulation, in-camera hot-pixel masking, new lens table | https://github.com/LiJianle/leica-m9 | Collected, [download from Releases](https://github.com/LiJianle/leica-m9/releases) |
| [leica-m9-film film-filter firmware](leica-m9-film.md) | @ZexinLiu725 | External film filters on the Pro Max foundation (GR positive/negative, Kodak 5207/TX400/UM400) in an SD-card FILM folder | https://github.com/ZexinLiu725/leica-m9-film | Introduction and link only, no firmware mirrored; MIT open source, source and promo images in the original repository |
| [Darkroom 9 film simulation firmware](darkroom-9.md) | @YifanZhang828 | 60 film simulations, virtual film rolls, HDR JPEG, manual lens EXIF | https://github.com/YifanZhang828/Darkroom-9 | Introduction and link only, no firmware mirrored; free non-commercial, source not published |
| [Flying German application-loader firmware](flying-german.md) | @RyanYuFish | App launcher on Pro Max, SD-card hot-updated .M9A apps, third-party SDK | https://github.com/RyanYuFish/flying-german | Introduction and link only, no firmware mirrored; GPL-3.0 open source; ⚠️ emulator-verified only, not tested on a real camera |

## Want to contribute your firmware?

See [Contributing](../CONTRIBUTING.md), or send the maintainer your details
following the [community firmware page template](template-community-firmware.md).

Official firmware: [Official firmware downloads](official-firmware.md) (tagged official); the rest here is community firmware (tagged community).
