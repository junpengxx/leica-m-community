<p align="center"><a href="../../04-研究与逆向/leica-m9-style-lut.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/leica-m9-style-lut.md">🇪🇸 Español</a></p>

# leica-m9-style-lut [M9 Colour]

> Model：M9 ｜ Type：Research & Reverse Engineering ｜ Tags：colour

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

**In one line:** The M9's in-camera styles, extracted from M9 firmware (1.210 / 1.216) and packaged as ready-to-use colour files — black-and-white, vintage and colour — so applying one gives a photo the M9's straight-out-of-camera flavour.

| Item | Details |
|---|---|
| Author | @LaowuENT |
| Original repository | [LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut) |
| Licence | Not stated in the original repository |
| Cameras / platform | Not standalone software — a set of colour files used with Capture One, Lightroom, Photoshop, DaVinci Resolve and similar editors; version v1.0.0 (2026-11-05) |

## Simple introduction

The M9 has a few ready-made looks built in (black-and-white, the warm brown "vintage" tone, and colour), but normally the camera only applies them when you shoot JPG. This project extracts those looks from the M9 firmware and turns them into files you can apply in photo software on a computer.

A few terms in plain words: a **LUT** is a "colour filter lookup table" — the software looks up each colour in the table and converts it to the target look; `.cube` is the most universal LUT file format and many programs accept it. **ICC** and **XMP** are colour profile files for specific software — here the ICC files are for Capture One and the XMP files are for Lightroom. They are the same set of looks in different packaging; just pick the one for the software you use.

Who it suits: M9 shooters who shoot DNG (the camera's original file) but like the in-camera JPG looks — apply one while developing and you no longer have to choose between "DNG editing headroom" and "the camera's own flavour". Photos from other cameras can wear the M9 look too. No new software to install and no programming: put the files into the editor you already use and select one.

## What it can do

- `ICC_v1.1.3/`: 11 `.icc` files (5 black-and-white strengths, 5 vintage strengths, 1 colour), for Capture One.
- `CUBE_sRGB通用/`: 11 `.cube` files (the same 5 + 5 strengths plus 1 colour), for Photoshop, DaVinci Resolve and similar software.
- `XMP_LR/`: 3 `.xmp` files for Lightroom, standard strength only.
- The vintage look outputs a warm brown monochrome tone; the whole set is based on a 5600K white balance.

## How to use / notes

- **Apply it to a finished image, not to raw data.** These `.cube` files are sRGB-space LUTs (sRGB is the most common screen colour space), not camera calibration files: the input should be a finished image or video that has already gone through RAW decoding, white balance and exposure adjustment. Do not feed linear RAW data straight in. In plain words: develop the photo normally first, get white balance and exposure right, then apply the look.
- Capture One (per the original repository): put the ICC files in `C:\Users\Administrator\AppData\Local\CaptureOne\Color Profiles\`, open the DNG, and under Base Characteristics → ICC Profile choose "Show All", then pick the ICC whose name starts with `LW_Leica M9_...`; set the curve to Linear Response, not Auto.
- The ICC and XMP files were converted from the `.cube` files; the author says if you run into problems, use the `.cube` files directly.
- File names contain spaces, so quote them when referencing them from a command line or script.

## Related projects

- [m9-simulation colour-simulation LUT](m9-simulation.md): Another M9 colour-simulation LUT — compare the looks
- [AnyCam / OffLineM9 colour porting](anycam-offlinem9.md): Port M9 colour to any RAW on a computer file
- [Leica M Darkroom app](../02-tools-repair/leica-m-darkroom.md): Develop with M9 colours right on the phone

---

Go to the original repository and star it to support the author: [LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut)
