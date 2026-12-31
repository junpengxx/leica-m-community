<p align="center"><a href="../../02-工具与修复/godox-m6-ttl.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/godox-m6-ttl.md">🇪🇸 Español</a></p>

# godox-m6-ttl [Film M tool]

> Model：Film M ｜ Type：Tools & Repair

[Back to tools list](README.md) ｜ [Back to other models](../models/other-models.md) ｜ [Back to home](../README.md)

In one line: Firmware for the Godox iT30Pro L (Leica version) flash that gives true film TTL flash metering on the film M6 TTL (and the Minolta CLE).

| Item | Details |
|---|---|
| Author | @sconner1337 |
| Repository | https://github.com/sconner1337/godox-m6-ttl |
| Licence | PolyForm Noncommercial |
| Models | Film Leica M6 TTL; Minolta CLE (A mode); Godox iT30Pro L (Leica version) flash |
| Checked | 2026-12-31 |

## Introduction

The flash is metered off the film surface during exposure and cut off when enough light has landed — true TTL flash metering for a film camera; the last flash to do this was the SF 58 in 2009. The firmware is loaded into the flash over USB with Godox's official update program and can be reverted to stock. On the M6 TTL it reads the body's ISO, offers flash compensation from -3 to +3, shows flash distance for f/2 to f/16 on screen, and lights the viewfinder ready lamp. First released 2026-12-26; the author has verified it shooting film on a real M6 TTL.

## Notes

- On the Minolta CLE it is true TTL in A mode: the sensor has been measured cutting the flash off, but no film has been shot yet — do not treat it as verified.
- What gets flashed is the flash, not the camera; read the original repository first and confirm the way back to stock firmware.

## Related projects

- [rangefinder](../04-research/rangefinder.md): Research sources for the M8 and other M film cameras
- [Other models](../models/other-models.md): Film M / SL / Q project entries

---

Star the original repository to support the author: https://github.com/sconner1337/godox-m6-ttl
