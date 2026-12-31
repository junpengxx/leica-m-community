<p align="center"><a href="../../04-研究与逆向/leica-m240-shutter-count-investigation.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m240-shutter-count-investigation.md">🇪🇸 Español</a></p>

# M240 shutter count investigation [M240 research]

> Model: M240 ｜ Type: Research & reverse engineering

[Back to research list](../all-projects.md) ｜ [Back to home](../README.md)

In one line: A hands-on investigation into whether the M240 has a readable lifetime shutter count, with hidden debug-menu button combinations for the M240/M10/M11 (tested by the author on real cameras).

| Item | Details |
|---|---|
| Author | @sawysockii |
| Repository | https://github.com/sawysockii/leica-m240-shutter-count |
| Licence | No licence stated in the original repository (introduced and linked only, nothing copied) |
| Models | Mainly the Leica M (Typ 240); button combinations also cover M10/M10R and M11 (author reports all tested working on real cameras) |
| Version | Published 2026-12-25 (checked 2026-12-31) |

## Introduction

The author bought a used M240 and wanted to know how many pictures it had taken, so the firmware was taken apart block by block looking for a counter: a full dump of the main processor flash (67 MB) holds no lifetime shutter count; a number in the DNG maker notes increments as you shoot but jumps and wraps around, so it is not a lifetime count; the real release/cocking journal lives in the camera controller's own memory, out of ordinary reach. The repository includes data, figures, Jupyter notebooks and an interactive firmware function atlas.

Most useful for ordinary owners are the hidden debug-menu combinations (tested by the author): on the M240, open Reset and stop at "Reset camera settings?" without confirming, hold DEL and tap ↑→↓←↑, release, hold DEL again and tap ↑←↓→↑; on the M10/M11 do the same two sequences from Main Menu → Camera Information → Regulatory Information, holding PLAY (each time as a long press). M10/M11 also have a DEBUG Service Menu combination, see the table in the original repository.

## What it does / Notes

- What it does: explains why the M240 shutter count cannot be read and what each number actually is; gives the M240/M10/M11 debug-menu entry points.
- Notes: in the debug menu, look but do not change anything; wrong settings can upset the camera, see [service menu: look, don't change](../03-guides-troubleshooting/service-menu.md). The true shutter count of a used M240 can still only be read by Leica service.

## Related projects

- [leica-m240-shutter-counter](../02-tools-repair/leica-m240-shutter-counter.md): USB shutter-count tool (author states not tested on a real camera)
- [LeicaHacks](leicahacks.md): M240 firmware container and debug-interface reverse engineering, this investigation's starting point

---

Star the original repository to support the author: https://github.com/sawysockii/leica-m240-shutter-count
