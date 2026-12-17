<p align="center"><a href="../../04-研究与逆向/leica-bedrock.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-bedrock.md">🇪🇸 Español</a></p>

# leica-bedrock [M9 research] ⭐

> Model：M9 ｜ Type：Research & Reverse Engineering

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

In one line: ⭐ An M9 emulator — it runs the stock 1.216 main-processor firmware on a computer, like a virtual M9 that cannot be broken, for repair and preservation research.

| Item | Details |
|---|---|
| Author | @DujDDx |
| Original repository | https://github.com/DujDDx/leica-bedrock |
| Licence | PolyForm Noncommercial 1.0.0 (noncommercial use only; the `patches/` part is GPL-3.0+) |
| Cameras | Emulates the Leica M9 main processor (BF547) running stock firmware 1.216; M9-P, M-E, M Monochrom and other firmware versions are not supported (per the original repository) |

## In plain terms

Over time, an M9's CCD sensor develops defective pixels. In the past, Leica's service software remapped them (telling the camera to work around the bad pixels); as far as the author knows, that service software is no longer available. This project aims to rebuild that repair knowledge in the open.

The approach is to build a "virtual M9" first: run the stock 1.216 firmware (the camera main processor's program) on a computer, with a screen, MENU/SET/INFO/PLAY/ISO buttons, a virtual SD card and a USB port. Repair ideas can be tried on the virtual camera first, where a mistake cannot damage a real one.

Who it is for: people researching M9 repair and preservation. Everyday users do not need it for taking photos. Running it takes some computer confidence (it is tested on Linux, see below) — you do not need to write code, but you do need to follow instructions in a terminal and build tools. If you only want to follow progress, just read the README in the original repository (available in English and Chinese).

How to start: follow the Quick start in the original README: install the requirements, run the script that builds the GNU tools (about 1 GB), supply your own stock 1.216 firmware file in `firmware/` (the project contains no Leica firmware; the required file's SHA-256 matches this archive), then check with `python3 -m bedrock check` and start with `python3 -m bedrock serve`, open the local page in a browser and press MENU. The project was created on 2026-12-10 and is still very new.

## What it can do / cautions

- What it can do: boot the complete main-processor firmware; screen, main buttons and dial work; the virtual SD card (32 MB) can be read and written by the firmware; the firmware's debug output and debug commands are available; USB (PTP) talks to programs on the computer; power failure during writes is simulated in simplified form.
- What it cannot do: taking or showing pictures is not simulated (image processors, FPGA and sensor are not simulated), so there are no pictures to transfer; battery, lens, shutter and other body values are always zero, so what the screen says about them means nothing. It is tested on Ubuntu 22.04 (x86-64) with Python 3.10; other Linux systems should work, Windows and macOS have not been tried (per the original repository).
- ⚠️ The most important warning: never put an SD card with a `M9DbgCmd.ini` from your experiments into a real camera. The real firmware contains the same code and will run the debug commands in that file at power-on without asking; some commands erase or overwrite calibration data that exists only in that one camera, and once erased it cannot be recovered. The emulator itself never connects to a camera and cannot create firmware files — the risk is only in carrying experiment files over to a real camera.
- Licence note: noncommercial use only — it may not be used to sell software, or in a paid repair service or product (per the original repository).

## Related projects

- [leica-m9-firmware full reverse engineering](leica-m9-firmware.md): The firmware teardown: understand the program running in the emulator
- [M9 hot-pixel / bad-line repair tool](../02-tools-repair/M9-hot-pixel-repair.md): The same M9DbgCmd.ini service channel: it writes the bad-pixel table on a real camera
- [leica-m9-research-public internals](leica-m9-research-public.md): Camera-internals and service-interface research — complementary repair knowledge

---

Go to the original repository and star it to support the author: https://github.com/DujDDx/leica-bedrock
