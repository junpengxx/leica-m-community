<p align="center"><a href="../../02-工具与修复/m11-shutter-count.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/m11-shutter-count.md">🇪🇸 Español</a></p>

# M11ShutterCount [M11 tool]

> Model：M11 ｜ Type：Tools & Repair

[Back to research list](../all-projects.md) ｜ [Back to M11 model page](../models/M11.md) ｜ [Back to home](../README.md)

In one line: Read M11 shutter count and usage counters over USB-C, read-only; unofficial.

| Item | Details |
|---|---|
| Author | @halftruths |
| Original repo | https://github.com/halftruths/M11ShutterCount |
| License | MIT |
| Models | Leica M11 (author-tested scope in Caution) |

## About

Reads shutter actions, switch-on counts, operating time and other usage counters over USB PTP, read-only. Needs Python with pyusb/libusb; close photo apps that grab the camera first.

## What it does / Caution

- What it does: check the real shutter action count when buying used or gauging body wear.
- Caution: tested by the author only on an M11 with its test firmware on an arm Mac; other firmware/OS combinations are unverified. Unofficial tool, use at your own risk.

## Related

- [M11](../models/M11.md)

---

Star the original repo to support the author: https://github.com/halftruths/M11ShutterCount
