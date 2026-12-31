<p align="center"><a href="../../04-研究与逆向/m11-emulator.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/m11-emulator.md">🇪🇸 Español</a></p>

# m11-emulator [M11 research]

> Model: M11 ｜ Type: Research & reverse engineering

[Back to research list](../all-projects.md) ｜ [Back to home](../README.md)

In one line: A research emulator for Leica M11 firmware — boot the camera's own firmware on your computer, or play with a simulated M11 with focus aids and film looks without any firmware.

| Item | Details |
|---|---|
| Author | @YutingXu |
| Repository | https://github.com/YutingXu/m11-emulator |
| Licence | GPL-2.0 only; firmware file reader based on @matnetik's m11-firmware-notes |
| Models | Simulates the Leica M11; a firmware file you supply is supported only at version 2.6.4 (`LEICA_M11_2.6.4.FW`); no Leica firmware is included |
| Version | First public release 2026-12-22 (checked 2026-12-31) |

## Introduction

Without firmware, the browser shows a simulated M11 with a focus ring, focus peaking and magnifier, film looks, and PNG and DNG capture. Supply your own M11 2.6.4 update file and the emulator boots the camera's own operating system, drawing the firmware's screens over the simulated view; you can follow the firmware log, send debug commands, and run your own Python code when the firmware reaches an address. Needs Python 3.9+ on macOS or Linux, ideally with a C compiler for a larger, faster picture.

## What it does / Notes

- What it does: boots the firmware's startup, tasks and on-screen display; unpacks firmware components, lists hardware addresses and sensor modes, exports film-look recipes; 13 experiment examples include a simulated SD-card update and custom on-screen menus.
- What it does not do: never connects to a camera and cannot modify firmware files; main menus currently show empty templates, the firmware's Linux part is not started, calibration data is not in update files so defaults are used, and timing differs from a real camera. Results here do not show how a real M11 behaves.
- Licence: GPL-2.0; never attach firmware, or anything extracted from it, to an issue (per the original repository).

## Related projects

- [m11-firmware-notes](m11-firmware-notes.md): M11 firmware container and colour-table reverse engineering, the basis of this project's firmware reader
- [leica-bedrock](leica-bedrock.md): the M9 simulator, a sister project with the same idea

---

Star the original repository to support the author: https://github.com/YutingXu/m11-emulator
