<p align="center"><a href="../../02-工具与修复/leica-m240-shutter-counter.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/leica-m240-shutter-counter.md">🇪🇸 Español</a></p>

# leica-m240-shutter-counter [M240 tool]

> Model：M240 ｜ Type：Tools & Repair

[Back to research list](../all-projects.md) ｜ [Back to M240 model page](../models/M240.md) ｜ [Back to home](../README.md)

In one line: Read the M240 shutter count over USB, read-only; first M240-specific open-source project archived here.

| Item | Details |
|---|---|
| Author | @diogodh |
| Original repo | https://github.com/diogodh/leica-m240-shutter-counter |
| License | MIT |
| Models | Leica M (Typ 240) per author (family variants to verify; not hardware-tested) |

## About

The M240 does not expose its count in normal menus — it sits behind the debug/service interface. This single Python script reads shutter count, serial, firmware and cocking count over USB via PTP read-only commands. Needs pyusb/libusb.

## What it does / Caution

- What it does: check an M240 shutter count when buying used.
- Caution: the author states it has not been tested on real hardware; readings and compatibility are unverified. Use --raw to inspect the raw dump first and do not rely on the number alone. Only read-only commands are sent.

## Related

- [M240](../models/M240.md)

---

Star the original repo to support the author: https://github.com/diogodh/leica-m240-shutter-counter
