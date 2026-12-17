<p align="center"><a href="../../01-固件/官方固件下载.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/firmware-oficial.md">🇪🇸 Español</a></p>

# 01 · Firmware Downloads

> Model: All models ｜ Type：Firmware ｜ Tags：official

[Back to home](../README.md) | Keywords: firmware download, 1.216, 1.210, 1.202, M Monochrom, 1.022, update, upd, upm

## Start here

- The latest M9 version is **1.216** (2017-11-29), for the M9 / M9-P / M-E.
- The M Monochrom (CCD original) uses separate firmware, latest **1.022**
  (2017-11-29), with .upm files that are not interchangeable with M9 .upd
  files; see "M Monochrom firmware" below.
- For the update procedure, see [Firmware update steps](../03-guides-troubleshooting/firmware-update.md)
  and just follow it.
- Checked on 2026-12-11: Leica's official downloads area **still offers
  1.202, 1.210 and 1.216** firmware files (.upd, about 8.8–8.97 MB):
  [Leica downloads area (M9 & M9-P)](https://leica-camera.com/en-US/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_topic=1074&page=4)
  While the official site still has them, download from Leica first.

> **Firmware files are archived in this repository** (Releases, original files
> obtained from leica-camera.com on 2026-12-11):
> [M9 1.216](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_216.upd) · [M9 1.210](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_210.upd) · [M9 1.202](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_202.upd) · [M9 1.196](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_196.upd) · [MM 1.022](https://github.com/junpengxx/leica-m-community/releases/download/firmware/Mm-1_022.upm) · [M8 2.024](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_024.upd) · [M8 2.014](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_014.upd).
> Firmware © Leica; archived here for the community, will be removed on request.
> Verify the SHA-256 in the table after downloading.

## M9 firmware versions

| Version | Date | What changed (one line) | File |
|---|---|---|---|
| 1.002 | 2009-09-09 | Initial version | None |
| 1.116 | 2010-03-15 | Faster zoom/formatting, SD card compatibility, wide-angle colour cast and vignetting corrections, several small bug fixes | None |
| 1.138 | 2010-08-06 | Improved SDHC compatibility, improved auto white balance, improved user-profile saving, auto power-off bug fix | None |
| 1.162 | 2011-06-15 | Wide-angle lens colour uniformity, system stability | None |
| 1.174 | 2011-11-08 | Fixes compatibility with some newer memory cards (some SanDisk UHS-I cards still not recommended at the time) | None |
| 1.176 | 2011-12-06 | All SanDisk cards then on sale compatibility-tested (no guarantee for later cards of the same name) | None |
| 1.196 | 2012-07-23 | Further SD card compatibility, APO-Summicron-M 50 f/2 ASPH lens detection, power management | [m9-1_196.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_196.upd) 9,231,320 bytes<br>SHA-256 `f659a72709b9cf259522e3b1f829a2410bf15417820dc15d6c9b1d6eed3719a5` |
| 1.202 | 2014-11-15 | Summarit-M 35/50/75/90 f/2.4 lens detection | [m9-1_202.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_202.upd) 9,228,516 bytes<br>SHA-256 `7f7bc56cc8444da507823b101afd682d40a8f612a049f99f5657900b7ebb2628` |
| 1.210 | 2016-11 | Summaron-M 28 f/5.6 lens detection | [m9-1_210.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_210.upd) 9,377,664 bytes<br>SHA-256 `4eb7b87f6820a2539facad40327744355687bd5a77936acfb3d7773336d98535` |
| **1.216** | **2017-11-29** | **Thambar-M 90 f/2.2 and Noctilux-M 75 f/1.25 ASPH lens detection (latest version)** | [m9-1_216.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m9-1_216.upd) 9,407,124 bytes<br>SHA-256 `c3d30d7124abe6a3674cf2095719c178454b8773b1454cb70cf54ae468024da4` |

## M Monochrom firmware (CCD original)

The latest version is **1.022** (2017-11-29, released the same day as the
M9's 1.216); it only adds detection for the Thambar-M 90 f/2.2 and
Noctilux-M 75 f/1.25 ASPH lenses. Checked on 2026-12-12: Leica's official
downloads area still offers the 1.008, 1.016 and 1.022 .upm files (listed
as 5.72 MB):
[Leica downloads area (M system)](https://leica-camera.com/en-GB/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_language=984&page=3)
Look for the "Firmware Leica M Monochrom (Firmware 1.022)" entry on that
page. While the official site still has them, download from Leica first;
the 1.022 file is also archived in this repository's Releases (see table); firmware © Leica, will be removed on request.

| Version | Date | What changed (one line) | File |
|---|---|---|---|
| 1.002 | 2013-06 | Discreet-mode stability, French/Italian menu fixes, USB connection stability | None |
| 1.008 | 2014-11-15 | Summarit-M 35/50/75/90 f/2.4 lens detection (same batch as M9 1.202) | Leica downloads area |
| 1.016 | 2016-11 | Summaron-M 28 f/5.6 lens detection (same batch as M9 1.210) | Leica downloads area |
| **1.022** | **2017-11-29** | **Thambar-M 90 f/2.2 and Noctilux-M 75 f/1.25 ASPH lens detection (latest version)** | [Mm-1_022.upm](https://github.com/junpengxx/leica-m-community/releases/download/firmware/Mm-1_022.upm) 6,001,180 bytes<br>SHA-256 `53330385edfbfb9beeffa06645bffa2789e27dda614869107698919464f80ad8` |

Three things to note:

1. MM firmware files end in **.upm**, M9 files in .upd — the two are not
   interchangeable, so check the model before downloading; likewise never
   flash M Monochrom (Typ 246) firmware (1.0.x.x / 1.1.0.0) onto the CCD body.
2. The update procedure is the same as the M9's, see
   [Firmware update steps](../03-guides-troubleshooting/firmware-update.md); for using the
   camera, see [M Monochrom guide](../03-guides-troubleshooting/m-monochrom-guide.md).
3. The MM version of the community FilmLab firmware is based on official
   1.022 — download the official 1.022 from Leica first and keep it for
   rollback, see [Leica-M-FilmLab](Leica-M-FilmLab.md).

## M8 firmware

The M8 has its own firmware line, latest **2.024**, not interchangeable with M9 .upd files (same .upd suffix — check the model). Files are archived in this repository's Releases; firmware © Leica, will be removed on request.

| Version | File |
|---|---|
| 2.014 | [m8-2_014.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_014.upd) 5,017,486 bytes<br>SHA-256 `99f5254847a92c68086f37b1a4140c359379801b479df12052136abb73f09ed0` |
| **2.024 (latest)** | [m8-2_024.upd](https://github.com/junpengxx/leica-m-community/releases/download/firmware/m8-2_024.upd) 5,011,306 bytes<br>SHA-256 `95dbb319ba6b2d675437853402a8bbabe8e96796b74a52ed325fa5c8b3f68acb` |

## Two common points of confusion

1. Several forum reports say the **1.204** mentioned online was installed
   by service after a CCD sensor replacement; no public download is known,
   and claims about it are not officially confirmed (to be verified).
2. A higher or lower firmware version **cannot** prove whether the sensor
   has been replaced. To judge corrosion, see
   [CCD corrosion check](../03-guides-troubleshooting/ccd-corrosion.md).

## Sources

- Leica's official downloads area and the official 1.202 / 1.210 / 1.216
  release notes (checked 2026-12-11).
- Dates and notes for 1.002–1.196 come from the Leica Wiki (L-Camera-Forum).
- 1.202 release date: reported by both Red Dot Forum and Leica Rumors on 2014-11-15.
- MM 1.022: Leica's official release notes (one PDF covering 1.216/1.022;
  Thambar-M 90 f/2.2, Noctilux-M 75 f/1.25 ASPH)
  https://leica-camera.com/sites/default/files/Improvments%20Firmware%20Updates%201_216_1022_en.pdf ;
  release date 2017-11-29 per Red Dot Forum's firmware master list and Leica
  Rumors' same-day report; the 1.008/1.016/1.022 entries in Leica's downloads
  area were checked on 2026-12-12.
- MM 1.002 date: Leica Rumors says 2013-06-04, ePHOTOzine and Photography
  Blog say 2013-06-06; the exact day is to be verified, so the table gives
  the month only. 1.008/1.016 shipped in the same batches as the matching
  M9 versions, per Leica's release notes and Leica Rumors reports.
