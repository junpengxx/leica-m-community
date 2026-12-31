<p align="center"><a href="../../02-工具与修复/leica-sl-shutter-counter.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/leica-sl-shutter-counter.md">🇪🇸 Español</a></p>

# leica-sl-shutter-counter [SL tool]

> Model：SL ｜ Type：Tools & Repair

[Back to tools list](README.md) ｜ [Back to other models](../models/other-models.md) ｜ [Back to home](../README.md)

In one line: Reads the shutter count from undocumented MakerNote tags in SL3 RAW files — a number the camera itself does not show.

| Item | Details |
|---|---|
| Author | @ClickCalickClick |
| Repository | https://github.com/ClickCalickClick/leica-sl-shutter-counter |
| Licence | MIT |
| Models | Leica SL3 (counts); SL2 / SL2-S / CL (no count stored, other information only) |
| Checked | 2026-12-31 |

## Introduction

Feed it an SL3 RAW file and it pulls the mechanical shutter count, total exposures, an electronic-shutter estimate, power-cycle count, plus body manufacture date, firmware and lens information from undocumented MakerNote tags. There is a command-line version (Python, no dependencies) and a locally built drag-and-drop app. The SL2 / SL2-S / CL store no count; the tool reads the other information and says so plainly instead of inventing a number.

## Notes

- The count is a snapshot taken at power-on, not a number written live as you shoot.
- Increments are verified, the zero point is not: differences between two readings are trustworthy, the absolute total should be treated with care.

## Related projects

- [M11ShutterCount](m11-shutter-count.md): Read-only M11 shutter count tool
- [leica-m10-shutter-counter](leica-m10-shutter-counter.md): M10 shutter counter tool

---

Star the original repository to support the author: https://github.com/ClickCalickClick/leica-sl-shutter-counter
