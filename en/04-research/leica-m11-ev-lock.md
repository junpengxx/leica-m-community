<p align="center"><a href="../../04-研究与逆向/leica-m11-ev-lock.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m11-ev-lock.md">🇪🇸 Español</a></p>

# leica-m11-ev-lock [M11 research]

> Model：M11 ｜ Type：Research & Reverse Engineering

[Back to research list](../all-projects.md) ｜ [Back to M11 model page](../models/M11.md) ｜ [Back to home](../README.md)

In one line: analysis and firmware-patch research record for an M11-D exposure-lock (AE lock) timing issue. 🔴 High risk: modified firmware can brick the camera and affect warranty; it is unofficial and not recommended for ordinary users. This page is a research record linking back to the original repository only; no firmware files are mirrored or rehosted here.

| Item | Detail |
|---|---|
| Author | @diversario |
| Original repository | https://github.com/diversario/leica-m11-ev-lock |
| License | MIT (patch and script); Leica's stock firmware is not in the repository and must be supplied by the user |
| Applies to | Leica M11-D (author's tested scope); the same behaviour on a plain M11 with screen off is the author's analysis, not verified per model |

## Introduction

The author analyses a timing issue where the exposure locked by a half-press can be replaced by one more metering reading (most visible with the screen off / no live view), and provides a patch plus an apply script for their firmware version, documenting how the cause was located. The author reports it running on their own M11-D with the issue gone; reverting to stock was not test-installed, and the sample is a single camera. The author also notes the behaviour might be intentional on Leica's part, so the conclusion stays uncertain.

## What it does / cautions

- What it does: a research record for understanding AE-lock timing and firmware internals on the M11 family.
- 🔴 High-risk warning: applying the patch means flashing modified firmware, which can leave the camera unable to start (bricked) and affect warranty; it is not approved by Leica and is not recommended for ordinary users. Reading the research conclusions is the safe option; downloads and steps are solely as in the author's repository, and this archive provides no firmware or patch download.

## Related projects

- [m11-firmware-notes](m11-firmware-notes.md)
- [M11](../models/M11.md)

---

Star the original repository to support the author: https://github.com/diversario/leica-m11-ev-lock
