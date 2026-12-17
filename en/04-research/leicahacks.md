<p align="center"><a href="../../04-研究与逆向/leicahacks.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leicahacks.md">🇪🇸 Español</a></p>

# LeicaHacks [M8/M9 tools]

> Model：跨机型 ｜ Type：Research & Reverse Engineering

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

In one line: An early Leica M firmware reverse-engineering toolkit — `pwadsplit` unpacks M8/M9 firmware packages, and `xortool` handles the M9 firmware's XOR encryption.

| Item | Details |
|---|---|
| Author | @alexhude |
| Original repository | https://github.com/alexhude/LeicaHacks |
| Licence | Not stated in the original repository |
| Cameras | The M9-relevant parts are the M8/M9 firmware package tools; the repository also contains M240 tools (per the original repository) |

## In plain terms

This is an early project (the original repository was created in 2019) and one of the foundations for much later M9 firmware research. The author had already worked out how the M9 firmware package is put together back then.

The two tools directly relevant to the M9, in plain words: `pwadsplit` takes M8/M9 firmware update packages apart (PWAD is the firmware packaging format, like a big archive); `xortool` handles the M9 firmware's XOR encryption (XOR is a simple form of encryption that scrambles the contents so they are unreadable until unscrambled; this tool unscrambles and processes that).

The repository also contains IDA scripts, signatures and several tools for the M240 (IDA is analysis software commonly used by reverse engineers), which have nothing to do with the M9 — do not confuse them when browsing.

Who it is for: people doing firmware reverse engineering, or tracing where M9 research started. Everyday users have no use for it in taking photos, and using these tools takes a programming / reverse-engineering background. For the complete current picture, start with leica-m9-firmware in this list, which documents the packaging, encryption and checksum in full.

How to start: look in the `Tools/` directory of the original repository; its README is brief, and detailed usage for each tool is not stated in the original repository — you will need to read the code.

## What it can do / cautions

- What it can do: take M8/M9 firmware packages apart on a computer and handle the M9 firmware's XOR encryption, for studying the firmware's internal structure.
- ⚠️ Risk: these are research tools. If you unpack and modify a package and then flash the modified firmware into a camera, the M9 has no documented recovery mode (if a flash goes wrong there is no official way back) and the camera can be bricked (left unable to start). Do not flash modified firmware into a real camera.
- Cautions: the project is old, and the tools may need an older environment to build and run; the exact requirements are not stated in the original repository.

## Related projects

- [leica-m9-firmware full reverse engineering](leica-m9-firmware.md): The complete firmware teardown: what to look at after unpacking
- [Leica-M-FilmLab film-look firmware](../01-firmware/Leica-M-FilmLab.md): Unpacking is the first step towards film-look firmware

---

Go to the original repository and star it to support the author: https://github.com/alexhude/LeicaHacks
