<p align="center"><a href="../../02-工具与修复/leica-m10-shutter-counter.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/leica-m10-shutter-counter.md">🇪🇸 Español</a></p>

# leica-m10-shutter-counter [M10 tool]

> Model：M10 ｜ Type：Tools & Repair

[Back to research list](../all-projects.md) ｜ [Back to M10 model page](../models/M10.md) ｜ [Back to home](../README.md)

In one line: Read the M10 shutter count over Wi-Fi: the M10 has no USB data port, so this is the open-source way.

| Item | Details |
|---|---|
| Author | @diogodh |
| Original repo | https://github.com/diogodh/leica-m10-shutter-counter |
| License | MIT |
| Models | Leica M10 with Wi-Fi (variant applicability to verify) |

## About

A single Python script reads shutter count, serial, firmware and battery over Wi-Fi (PTP/IP, the same protocol Leica apps use), read-only, no extra packages. Start WLAN via Leica FOTOS on the camera, join its network from your computer, and close Leica FOTOS on your phone first — the camera accepts one client at a time.

## What it does / Caution

- What it does: check an M10 shutter count when buying used, no service visit or teardown needed.
- Caution: the count excludes Live View shutter actions, so total actions are higher; treat it as a wear indicator.

## Related

- [M10](../models/M10.md)

---

Star the original repo to support the author: https://github.com/diogodh/leica-m10-shutter-counter
