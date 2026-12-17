<p align="center"><a href="../../04-研究与逆向/leica-m10-toolkit.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m10-toolkit.md">🇪🇸 Español</a></p>

# leica-m10-toolkit [M10 research]

> Model：M10 ｜ Type：Research & Reverse Engineering

[Back to research list](../all-projects.md) | [Back to M10 models page](../models/M10.md) | [Back to home](../README.md)

In one line: a read-only Leica M10 firmware analysis toolkit — offline package inspection, XPan crop math and ASC/WB recipes. No firmware writer, no flashing.

| Item | Detail |
|---|---|
| Author | @Issue421 |
| Repository | https://github.com/Issue421/leica-m10-toolkit |
| License | MIT |
| Applies to | Leica M10 (standard model; M10-P / M10-R / M10 Monochrom not stated as verified by the author — to be verified) |

## Introduction

An open-source toolkit built around the author's own standard M10. Four features already run on that one camera: XPan frame, ASC filters, film filters and M10 touchscreen. The author is explicit that these are not yet a public recipe: each is tied to that camera's calibration, factory resources and firmware version. The repository exists to invite others to push them from "works on my camera" to "works on any M10", with each gap independently claimable.

Everything in the repo analyses, verifies and recomputes files you already own, offline: firmware package codec with read-only inspect/diff, independent whole-package verification, XPan crop math, and ASC/white-balance recipe evaluation. Documentation is in Chinese and English, with a five-minute quickstart and a status-and-boundaries page; no camera is needed.

## What it can and cannot do

- Can do: check the structure and identity of an official firmware package you downloaded yourself; exercise the toolchain on synthetic samples; pick up concrete no-camera tasks from the docs.
- Cannot do: there is no firmware writer, no flashing path and no way to generate an installable package — it never touches your camera. Firmware files come from Leica's own site; the repo does not redistribute Leica firmware.
- Note: the four features currently hold only on the author's personal camera, with per-camera calibration and resources. Do not treat them as a recipe that transfers directly to any M10; the author documents modification/flashing risks in the original repo.

## Related projects

- [leica-m9-firmware](leica-m9-firmware.md): full M9 firmware teardown, a useful methodological counterpart
- [M10 models page](../models/M10.md): everything archived for the M10 family

---

Star the original repository to support the author: https://github.com/Issue421/leica-m10-toolkit
