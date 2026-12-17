<p align="center"><a href="../../04-研究与逆向/leica-m9-research-public.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m9-research-public.md">🇪🇸 Español</a></p>

# leica-m9-research-public [M9 research]

> Model：M9 ｜ Type：Research & Reverse Engineering

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

In one line: Research notes on the internals of the M9/M9-P 1.216 — publishing only research findings and offline tools, with no firmware or disassembly.

| Item | Details |
|---|---|
| Author | @saramhs5-art |
| Original repository | https://github.com/saramhs5-art/leica-m9-research-public |
| Licence | Not stated in the original repository |
| Cameras | Leica M9 / M9-P (firmware 1.216) |

## In plain terms

These are notes the author published after researching how the M9 works inside. The topics covered include: USB/PTP (how the camera talks to a computer over a USB cable; PTP is the standard protocol for transferring photos and controlling a camera), service initialisation (how service-related functions are prepared at power-on), storage and FIS/NOR (where data is stored inside the body and how it is accessed; NOR is a type of flash-memory chip and FIS is a related interface), and resident interfaces (interfaces that stay in the camera for other programs to call).

The author draws a clear boundary: this edition publishes only their own research findings and original offline tools (tools that run on your own computer, without a network connection). It contains no Leica firmware, no disassembly (material that translates a program back into human-readable code), and no raw data dumps.

Who it is for: developers researching M9 repair, USB control or camera internals. Everyday users do not need it for taking photos, and reading it takes a programming and hardware background; if you just want a sense of how much the community understands about the M9's internals, the findings table in the original README is enough.

How to start: read "Findings at a glance" in the original README and the notes under `docs/`; the tools are in `scripts/` and run on Python 3.10+ using only the standard library. The research snapshot is dated 2026-11-18 (per the original repository).

## What it can do / cautions

- What it can do: the offline tools can check the identity and structural summary of a local image file and traverse a manually annotated graph; the tools never copy your file into the project.
- What it cannot do: no tool writes a firmware image, connects to a camera, or downloads anything, and none emulates a camera (per the original repository). So this is not a flashing tool or repair software, and there is no situation where an everyday user needs to run it.
- Cautions: the notes explicitly mark several points as still uncertain (for example, the actual state and timing of some findings on real hardware are unconfirmed). Be careful before applying these findings to a real camera — do not treat research notes as a verified service manual.

## Related projects

- [leica-bedrock M9 emulator](leica-bedrock.md): Safely verify service-interface findings in the emulator
- [leica-m9-firmware full reverse engineering](leica-m9-firmware.md): The firmware teardown — the other side of the internals research

---

Go to the original repository and star it to support the author: https://github.com/saramhs5-art/leica-m9-research-public
