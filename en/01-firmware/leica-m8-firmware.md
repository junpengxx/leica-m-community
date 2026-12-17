<p align="center"><a href="../../01-固件/leica-m8-firmware.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/leica-m8-firmware.md">🇪🇸 Español</a></p>

# leica-m8-firmware [M8 firmware]

> Model：M8 ｜ Type：Firmware ｜ Tags：community

[Back to research list](../all-projects.md) | [Back to home](../README.md)

**In short: Makes the M8 shoot 14-bit raw files directly (far more tonal steps recorded) — no service mode, no conversion step on the computer.**

| Item | Detail |
|---|---|
| Author | @gasdevmco |
| Original repo | [gasdevmco/leica-m8-firmware](https://github.com/gasdevmco/leica-m8-firmware) |
| Licence | MIT |
| Camera | Leica M8, firmware 2.014 (only this version; M8.2 support is not stated in the original repo) |

## Plain-English introduction

Background first: the M8's sensor actually records 14-bit data (16,384 tonal levels), but the stock DNG stores only 8 bits (256 levels), throwing away shadow detail. The full 14-bit data hides in an undocumented service mode — the diagnostic-mode RAW, i.e. the unprocessed data the camera spits out in its repair mode. Using it used to mean pressing a button sequence after every power-on, then converting the files to DNG on a computer, and the setting vanished at power-off.

This project patches the official 2.014 firmware to fix three things. First, "JPG fine+RAW" becomes a normal menu choice that stays selected across power cycles. Second, the camera writes a 14-bit DNG itself (named .RAW; Lightroom opens it as-is, rename to .DNG for other software), carrying the camera's own white balance and shooting data, so no conversion is needed. Third, optional extras: exposure compensation and ISO on the rear dial instead of in menus, and an INFO screen showing shutter count, battery, temperature and lens code.

No Leica firmware is included: you supply your own official 2.014 file and the script verifies it before patching. This project is the foundation the other M8 firmware projects build on.

Who it suits: M8 shooters who edit their files and want everything the sensor captured. At normal exposure with gentle edits, 14-bit and stock 8-bit look very similar; the difference shows when lifting shadows hard or pushing colours. The cost is file size — about 21 MB, twice the stock DNG — and slower card writing.

## What it does

- Persistent JPG fine+RAW: every shot produces a normal JPG plus a 14-bit raw file.
- The raw file carries exposure, ISO, date, the camera's white balance (Lightroom's "As Shot" matches the JPG) and the Leica MakerNote (body serial, lens code, etc.).
- Optional `--dial-ev`: rear dial adjusts exposure compensation (±3 EV), UP/DOWN switches to the ISO page.
- Optional `--info` (experimental): INFO shows shutter count, battery, temperature and lens code; English only.
- The other Compression modes (JPG fine, DNG, etc.) stay stock; switching to one turns the new code off completely.

Note: earlier versions had a picker for loading JPG looks from the SD card; the author judged the implementation not good enough yet, so the current version does not offer it while it is reworked.

## How to use it, and cautions

You need: an M8 on firmware 2.014, the official 2.014 file `m8-2_014.upd` (Leica's own download links are gone; the repo gives the checksum and sourcing notes, and the script refuses anything that does not match), and Python 3 on your computer (the one built into macOS works; nothing else to install). One command builds the update file — see the original README and copy it as-is.

Flashing risk and rollback (important):

- Experimental patches, not affiliated with or endorsed by Leica; flashing is at your own risk. Tested on the author's M8, and the DNG writer also on a second M8.
- Before flashing, prepare a separate card holding only the stock `m8-2_014.upd`. Rolling back means flashing that file — the updater accepts the same or an older version. Also reflash stock before sending the camera to Leica for service.
- Flash on a full battery; the progress bar pauses around 60% — do not touch the battery or card while it runs.
- If the camera freezes or misbehaves while shooting: pull the battery first (not the power switch, not the card), power on, set Compression to JPG fine, then reflash stock.
- Worst case: a build that failed to start would also block SD-card recovery and need Leica service. That is why every build is emulator-tested before release, but the risk cannot be reduced to zero.

## Related projects

- [m8-firmware-refresh combined patch](m8-firmware-refresh.md): The combined patch includes this patch’s features and keeps evolving
- [LeicaM8-mod film look](leicam8-mod.md): The M8 film look, mergeable with 14-bit DNG

## Support the author

If you find it useful, star the original repo: [gasdevmco/leica-m8-firmware](https://github.com/gasdevmco/leica-m8-firmware)
