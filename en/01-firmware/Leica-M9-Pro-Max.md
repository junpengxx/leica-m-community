<p align="center"><a href="../../01-固件/Leica-M9-Pro-Max.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/01-firmware/Leica-M9-Pro-Max.md">🇪🇸 Español</a></p>

# Leica M9 Pro Max enhanced firmware

> Model: M9 | Type: Firmware | Tags: community

| Author | @LiJianle |
|---|---|
| Repository | https://github.com/LiJianle/leica-m9 |
| Download | [Releases](https://github.com/LiJianle/leica-m9/releases) |
| License | Code and docs MIT; Releases contain modified Leica firmware, copyright Leica |
| Current version | v1.4 (file M9-2_014.UPD; menu still shows 1.216 after flashing) |
| Models | Author-verified on M9 only; users have flashed M9-P and M-E successfully; M9 Monochrom untested, not recommended; M (Typ 240) and later cannot be flashed |
| Checked on | 2026-12-28 |

Unofficial enhancement of official 1.216, modifying the BF547 main code. The repository includes a home-made simulator, firmware unpack/pack tools and reverse-engineering notes; every release is tested in the simulator for boot, flashing and reverting first.

## Features

- **Redesigned UI**: menus, INFO page, dialogs and playback; the three lower INFO cells are selectable from 14 items and editable in place
- **DELETE quick panel**: hold DELETE to pop up a panel, up to 5 of 12 parameters, left/right to switch, up/down or dial to adjust; DELETE still deletes in playback
- **C / self-timer preset slots**: assign a user profile to each (or save the current setup to CMODE.BIN on the card); turning the dial switches, back to S restores
- **Exposure correction**: in-camera brightness trim, up to +1.2 EV for dark frames and −1 EV for bright ones; JPG is rewritten, DNG only gets a suggested exposure value
- **Dynamic-range optimization**: Standard / Enhanced, scene-adaptive shadow lift, highlight reconstruction keeps about 0.5 EV more; JPG only
- **AWB enhancement and WB shift**: auto white balance refined once more with neutral grey; cool/warm and green/magenta ±9 steps each
- **High-ISO noise reduction**: from ISO 400, removes colour noise while keeping luminance grain; JPG only
- **High-quality JPG**: Fine JPG quality 97 → 99, files about 1.5× larger
- **Film simulation**: 5207, 800T (highlight halation), grain effect, date imprint; JPG only, DNG unchanged
- **In-camera hot-pixel masking (card-based)**: lens cap on, 1/30 s, main switch S, run detection in the menu and the camera shoots 3 frames automatically; obvious hot single pixels are written to `PIXMAP.BIN` on the SD card root, up to 4,096 points. Photos are repaired by interpolation via the stock repair routine, DNG and JPG alike, only for shots taken after detection. The factory bad-pixel table and calibration data are untouched; in-camera formatting keeps it; deleting the file disables it, and the file must move with the card or detection rerun. Re-detection overwrites the old table; if the shots do not qualify, the old table is kept. Single points only, no bad lines
- **Fast playback preview**
- **Five newer lenses added**: Noctilux 50 f/1.2 reissue 11686, Summilux 35 f/1.4 steel-rim 11301, APO-Summicron 35 f/2 11699, Noctilux 35 f/1.2 11635, Summicron 66 f/2 11099

Image switches live under "Image settings" and "Film simulation" in the menu, persist across power-off, and match stock when off; all except hot-pixel masking follow the user profiles.

## Download and flashing

Download: [Releases](https://github.com/LiJianle/leica-m9/releases)

Make sure the menu shows firmware 1.216 first; if not, flash stock 1.216 before. Put the update file on the SD card root (name unchanged, only one .UPD on the card), full battery, power on and confirm, about 3 minutes without powering off or removing the card; delete the update file afterwards. Flash stock 1.216 the same way to revert.

## Risk

It modifies the main code; if the camera fails to boot, the SD update entry is gone and only repair service or a debug interface can recover it. Author-verified on M9 only; M9-P/M-E successes are user reports; M9 Monochrom is untested and not recommended.

## Related projects

- [Leica-M-FilmLab film firmware](Leica-M-FilmLab.md)
- [M9 in-camera defect repair: two methods](../02-tools-repair/in-camera-defect-repair.md)
