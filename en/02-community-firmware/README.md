<p align="center"><a href="../../02-社区固件/README.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-firmware-comunitario/README.md">🇪🇸 Español</a></p>

# 02 · Community Firmware (film-look and other modified firmware)

[Back to home](../README.md) | Keywords: modified firmware, film simulation, film looks, straight-out-of-camera colour, flashing, rollback

This section lists modified firmware by community authors, for example
film-look firmware in different colours. It is kept separate from Leica's
official firmware in [01-firmware](../01-firmware/README.md) to avoid confusion.

> Risk level: **flashing**. Flashing modified firmware carries a risk of
> bricking the camera. Before flashing, prepare a card with the official
> firmware for rollback, work with a full battery, and follow the
> [firmware update steps](../04-guides/firmware-update.md).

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

## Listed

| Firmware | Author | Looks / features | Original repository | Status |
|---|---|---|---|---|
| [Leica-M-FilmLab film-look firmware](Leica-M-FilmLab.md) | shanleiguang | M9: 4 B&W + 4 colour film looks (combinable); MM: 4 B&W film looks | https://github.com/shanleiguang/Leica-M-FilmLab | Introduction listed; download from the original repository |
| ⭐ [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md) | @LiJianle | UI redesign, WB offset, in-camera bad-pixel masking, per-shot hot-pixel repair, new lens table | https://github.com/LiJianle/leica-m9 | Collected, [download from Releases](https://github.com/LiJianle/leica-m9/releases) |
| [leica-m9-film film-filter firmware](leica-m9-film.md) | @ZexinLiu725 | External film filters on the Pro Max foundation (GR positive/negative, Kodak 5207/TX400/UM400) in an SD-card FILM folder | https://github.com/ZexinLiu725/leica-m9-film | Introduction and link only, no firmware mirrored; no license stated and no source seen, awaiting author confirmation |

## Want to contribute your firmware?

See [Contributing](../CONTRIBUTING.md), or send the maintainer your details
following the [community firmware page template](template-community-firmware.md).
