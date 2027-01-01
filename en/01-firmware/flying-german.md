<p align="center"><a href="../../01-固件/flying-german.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/flying-german.md">🇪🇸 Español</a></p>

# Flying German application-loader firmware [M9 firmware]

> Model: M9 ｜ Type: Firmware ｜ Tags: Application loader, Community, Emulator-verified only

[Back to firmware list](README.md) ｜ [Back to M9 model page](../models/M9.md) ｜ [Back to home](../README.md)

In one line: Community firmware built on Leica M9 Pro Max that adds an application launcher and a third-party app SDK to the M9, with `.M9A` apps hot-updated from the SD card; **verified in an emulator only, not yet tested on a real camera**. This page only introduces it and links back to the original repository, with no mirroring or re-hosting of firmware files.

> ⚠️ **Risk warning: v1.0.0 passes cold boot and the regression suite in the emulator only; it has not been verified on any physical M9 yet.** The author states this clearly in the original repository. Modified firmware carries brick and warranty risks, and firmware with no on-camera test carries more; wait for a real-camera test report before considering flashing, and do not make your main camera the first test.

| Item | Details |
|---|---|
| Author | @RyanYuFish |
| Repository | https://github.com/RyanYuFish/flying-german |
| Licence | GPL-3.0 (see LICENSE in the original repository; source published) |
| Models | Leica M9 (the author's target model); M9-P / M-E (Typ 220) / M Monochrom not mentioned or verified by the author, to be verified |
| Version | v1.0.0 (checked 2027-01-01; first formal release 2026-12-31) |
| Verification | **Emulator-verified only, not tested on a real camera** (as stated by the author) |
| Download | [Releases in the original repository](https://github.com/RyanYuFish/flying-german/releases) |

## Introduction

Flying German builds on Leica's official 1.216 program and the Leica M9 Pro Max v1.4 foundation, adding a dual-pane application launcher opened from the camera's native `MENU -> Flying German`, laid out for the 320×240 screen and following the camera's menu language. Drop `.M9A` app files into `\FLYGERMN\APPS\` on the SD card to hot-update them; card versions override the copies built into the firmware. The built-in Pro Max Set system app provides dynamic-range optimisation, highlight reconstruction, high-ISO noise reduction, JPEG quality, enhanced white balance, film looks, grain, date stamp and in-camera hot-pixel masking. The release contains the base firmware, an SD-card pack, a third-party SDK (headers, linker scripts and a packer for building your own `.M9A` apps) and three example apps (PROMAX, HELLO and DOOM; the DOOM game data file is not included).

## What it does / Notes

- What it does: gives the M9 an extensible app platform, so third parties can write in-camera apps with the SDK and run them from the card without reflashing a whole firmware each time.
- Notes: **the lack of any real-camera test is the biggest uncertainty right now** — passing in an emulator does not prove a real camera will boot, shoot or roll back. Charge the battery fully, back up photos and keep official 1.216 ready to roll back; see the [M9 / M Monochrom firmware update steps](../03-guides-troubleshooting/firmware-update.md). Download and installation instructions follow the author's repository; this archive does not provide firmware files.
- Licence: open source under GPL-3.0, source in the original repository; this page only introduces it and links back, with no firmware mirroring.

## Related projects

- [Leica M9 Pro Max enhanced firmware](Leica-M9-Pro-Max.md) (the foundation of Flying German)
- [leica-m9-film film-look firmware](leica-m9-film.md)
- [Darkroom 9 film simulation firmware](darkroom-9.md)

---

Star the original repository to support the author: https://github.com/RyanYuFish/flying-german
