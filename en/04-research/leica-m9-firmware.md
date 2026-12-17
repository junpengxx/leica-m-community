<p align="center"><a href="../../04-研究与逆向/leica-m9-firmware.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m9-firmware.md">🇪🇸 Español</a></p>

# leica-m9-firmware [M9 research] ⭐

> Model：M9 ｜ Type：Research & Reverse Engineering

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

In one line: ⭐ The most complete M9 firmware teardown so far — opening the factory firmware file to see what is inside, how colour is computed, and how lenses are recognised.

| Item | Details |
|---|---|
| Author | @jacobjuul |
| Original repository | https://github.com/jacobjuul/leica-m9-firmware |
| Licence | MIT (code and documentation; firmware files are Leica's and are not redistributed there) |
| Cameras | Leica M9 / M9-P (studies the factory firmware files, e.g. 1.216) |

## In plain terms

Think of the M9 firmware as the camera's brain: normally you can only install it as one whole package and cannot see inside. This project unpacks that package on a computer and catalogues every piece.

A few terms in plain words: PWAD is the firmware packaging format (like a big archive containing smaller ones); XOR is a simple form of encryption (scrambling the contents so they are unreadable until unscrambled — here with a 1021-byte table); CRC-32 is a file-integrity check (like a seal: if the file was changed or corrupted, it shows).

It worked out: the package has 43 sections, 20 colour matrices and tone curves (which decide the colour and brightness of the M9's straight-out-of-camera JPEGs), a detection table for 58 lenses (the camera recognises lenses by their 6-bit code), and service consoles on both processors (73 commands on the main processor, 25 on the body controller). It also includes a reference rendering implementation: developing an M9 DNG on a computer with the extracted colour data gives results very close to the camera's own JPEGs (about 1.1% error), which proves the colour data was read correctly.

Who it is for: people who want to understand how M9 colour works, or who do colour-recreation or repair research. Everyday M9 users do not need it for taking photos and do not need to install anything; if you are curious, just read the documents in the original repository — no programming background needed. Running its tools does require using the Python command line on a computer.

How to start: read the README in the original repository, then `docs/TEARDOWN.md` (the complete reference); the tools are in `tools/`, with usage in the README.

## What it can do / cautions

- What it can do: show the firmware package structure (`info`), check a file for corruption (`verify`), unpack all 43 sections (`unpack`), replace one section and repackage (`replace`), plus small tools to view the lens table and the colour matrices and curves.
- ⚠️ Risk: the M9 has no documented recovery mode (if a flash goes wrong there is no official way back), and the update package carries only a CRC check and no signature, so the camera may accept a modified file — flashing modified firmware can brick the camera (leave it unable to start). The author says plainly: nothing here should be flashed to a camera, and the project itself has not flashed any camera.
- The service consoles contain dangerous commands: some erase the calibration data in EEPROM (shutter timing, metering reference, viewfinder alignment — unique to each camera and not recoverable from the firmware), and some write flash memory. Do not try these commands on a real camera.

## Related projects

- [leica-bedrock M9 emulator](leica-bedrock.md): After tearing the firmware down, verify the understanding in the emulator
- [Leica-M-FilmLab film-look firmware](../01-firmware/Leica-M-FilmLab.md): The theory behind film-look firmware: where the colour matrices and curves live and how to change them
- [LeicaHacks firmware unpacking](leicahacks.md): The earlier firmware-unpacking toolkit — a way into the teardown

---

Go to the original repository and star it to support the author: https://github.com/jacobjuul/leica-m9-firmware
