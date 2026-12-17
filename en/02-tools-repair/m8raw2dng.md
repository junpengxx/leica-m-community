<p align="center"><a href="../../02-工具与修复/m8raw2dng.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/m8raw2dng.md">🇪🇸 Español</a></p>

# m8raw2dng [M8 tool]

> Model：M8 ｜ Type：Tools & Repair

[Back to research list](../all-projects.md) | [Back to home](../README.md)

**In short: The original M8 RAW-to-DNG converter (Mac drag-and-drop version), turning service-mode 14-bit data into editable DNG files.**

| Item | Detail |
|---|---|
| Author | @BlackCursive (repo maintainer; the original program is by Arvid Kuehl, see below) |
| Original repo | [BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng) |
| Licence | Not stated in the original repo |
| Camera | Leica M8 (diagnostic-mode RAW files; M8.2 support is not stated in the original repo) |

## Plain-English introduction

The background is the same as for m8raw2dng2: the M8's hidden service mode dumps the sensor's full 14-bit data (far more tonal steps recorded — 16,384 levels, where the stock DNG has 256), but mainstream editors cannot open the .RAW file, so it has to be converted to DNG first.

This tool started that whole route: Arvid Kuehl wrote the original m8raw2dng converter, the community used it for years, and only later came the clean-room m8raw2dng2 (reimplemented without looking at the original code). This repo is the Mac version maintained by @BlackCursive: an AppleScript droplet you drop files onto. He edited the script so it converts in the current folder, making the whole folder portable instead of requiring you to edit the script to point at one fixed location. A sample RAW file is included for testing.

The repo notes the conversion helps particularly in low light: normally one would not shoot the M8 past ISO 640, but converted files at ISO 2500 are very usable (the author's claim; results vary).

Who it suits: Mac users who want the simplest drag-and-drop operation, or anyone interested in the tool's history. New users are better served by m8raw2dng2: open source, cross-platform, with a GUI and more features, producing identical output.

## What it does

- Converts the M8 service-mode .RAW (14-bit data in a 16-bit container) to DNG.
- Drag-and-drop on macOS, converting in the current folder so the folder can be moved as a whole.

Further feature details (options, corrections) are not stated in the original repo, which contains just a README and the Mac zip.

## How to use it, and cautions

First record the .RAW files on the camera (the service-mode button sequence): RIGHT 4 times, LEFT 3 times, RIGHT once, SET, then choose "JPG fine+RAW" in the Compression menu. Whenever the camera turns off or hibernates the setting reverts to JPG fine and the sequence must be repeated.

On the computer it is a Mac droplet; no Python needed. If macOS says it cannot be opened because the developer cannot be verified, hold Option, click the file, choose Open, then Open again. Supported macOS versions are not stated in the original repo, so test with the included sample file first, on old and new systems alike, before processing your own photos.

Conversion creates new files on the computer; nothing is flashed and the camera is untouched. The main risk is service mode itself: undocumented, entered at your own risk, and its diagnostic items should be left alone.

## Related projects

- [m8raw2dng2](m8raw2dng2.md): The clean-room rewrite — prefer this one

## Support the author

If you find it useful, star the original repo: [BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng)
