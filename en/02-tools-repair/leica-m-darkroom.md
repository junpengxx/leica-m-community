<p align="center"><a href="../../02-工具与修复/leica-m-darkroom.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/leica-m-darkroom.md">🇪🇸 Español</a></p>

# leica-m-darkroom [M9 Colour Tool]

> Model：M9 ｜ Type：Tools & Repair ｜ Tags：colour

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)


> Development, LUTs, tonal adjustments and negative conversion in one app, with press-and-hold comparison and step-by-step undo/redo; free, ad-free, fully on-device (Android 10+, ARM64). Downloads in the original repo Releases.
**In one line:** An offline darkroom app for Android phones: it puts an M9 CCD colour model in your phone to develop RAW photos locally, and also develops film negatives and applies LUTs — all without internet and without uploading your photos.

| Item | Details |
|---|---|
| Author | @marvinsir (Marvin) |
| Original repository | [marvinsir/leica-m-darkroom](https://github.com/marvinsir/leica-m-darkroom) |
| Licence | Not stated in the original repository |
| Cameras / platform | Android 10 or later, ARM64 phone; install the APK from the original repository's Releases; interface in Simplified Chinese, Traditional Chinese, English and Japanese |

## Simple introduction

This is a photo-editing app for Android phones, built like a pocket darkroom: everything from developing to exporting happens locally on the phone, with no internet and no uploading photos to any server. Its colour starting point is the M9's CCD — the author likes that bright but measured M9 colour (painted signs, skin tones by a window, layered shadows in a narrow street) and turned it into developing modes you can use directly on the phone.

The terms in plain words: **RAW/DNG** is the camera's original file, holding the most information, and it needs "developing" to become a normal photo; this app does that developing on the phone. A **LUT** is a "colour filter lookup table" — apply one and the photo takes on a film-like tone; the app has built-in LUTs and can also load your own `.cube` files. **Film negative development** converts a photographed film negative (colours inverted) back into a normal photo.

Who it suits: people who shoot RAW on an M9 (or another camera) and want to develop with the M9 flavour on their phone; film shooters who copy their own negatives; and anyone who does not want photos sent to the cloud. Usage is just: install the app, pick a photo, adjust, export — no computer, no programming. iPhone users note: the original repository only has an Android version; an iOS version is not stated there.

## What it can do

- **M9 colour and black-and-white developing**: built-in M9 Fast / High / Full modes, plus a Daylight LUT and a MONOPAN black-and-white mode; the colour models run directly on the phone, fully offline.
- **Import RAW from many cameras**: open RAW through the system file picker, and JPEG/PNG too; decoding has been tested with DNG, ARW, NEF, CR2, CR3, RAF, RW2 and ORF samples (actual compatibility depends on camera model and compression).
- **Film scanning and negative development**: handles photographed colour and black-and-white negatives, with 8 colour film profiles, magnified film-base sampling, colour lock across a roll, and batch developing and export.
- **Load your own LUTs**: on the home screen choose "LUT → Load .cube" to apply an sRGB-compatible 3D LUT to previews and exports; the app also includes built-in film looks (v1.5.0 includes 40 original film LUTs, 13 texture controls and 12 darkroom recipes).
- **Basic editing**: RAW white balance (light presets, Kelvin input, grey eyedropper), crop and rotate, exposure/highlights/shadows/colour/sharpness and more, vignette, original-photo comparison, undo and history; export at original resolution or a custom size.

## How to use / notes

- Installing: download the latest APK from the original repository's Releases (README marked v1.5.3 as latest when checked 2026-12-11) and install it on an ARM64 phone running Android 10 or later. Download only from the original repository, not from unknown sources.
- When developing M9 DNGs, try the three M9 modes against the original first, then fine-tune white balance and exposure; when applying a LUT, pick one made for your photo's colour space (for photos, usually an sRGB one).
- RAW compatibility depends on camera model and compression; one format failing to open does not mean the app is broken — try a sample in another format first.
- Everything is offline and processed locally; photos are never uploaded. That is the biggest difference from cloud editing services.

## Related projects

- [AnyCam / OffLineM9 colour porting](../04-research/anycam-offlinem9.md): Port M9 colour to any RAW file
- [leica-m9-style-lut](../04-research/leica-m9-style-lut.md): An M9 colour LUT for desktop editing

---

Go to the original repository and star it to support the author: [marvinsir/leica-m-darkroom](https://github.com/marvinsir/leica-m-darkroom)
