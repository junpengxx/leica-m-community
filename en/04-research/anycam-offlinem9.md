<p align="center"><a href="../../04-研究与逆向/anycam-offlinem9.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/anycam-offlinem9.md">🇪🇸 Español</a></p>

# AnyCam + OffLineM9 [M9 Colour]

> Model：M9 ｜ Type：Research & Reverse Engineering ｜ Tags：colour

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

**In one line:** Two projects by the same author: OffLineM9 recreates the Xiaomi 17 Ultra's "Leica Moment · M9" pipeline offline on a computer; AnyCam goes further and "transplants" the colour of the M9 CCD and other cameras onto any RAW photo.

| Item | Details |
|---|---|
| Author | @benbaobaoshigemi |
| Original repositories | [OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) \| [AnyCam](https://github.com/benbaobaoshigemi/AnyCam) |
| Licence | AnyCam: GPL-3.0-or-later; OffLineM9: not stated in the original repository |
| Cameras / platform | A computer (Python, run from the command line); input is a RAW/DNG photo (the camera's original file), output is a finished image such as JPG. Not a phone app, and nothing is installed into a camera |

## Simple introduction

In plain words: neither project is for the M9 body itself. They are for photos taken with *other* cameras — they develop RAW files from another camera (or phone) so the colours come out close to an M9's.

**OffLineM9** studies the "Leica Moment · M9" mode in the Xiaomi 17 Ultra phone. The author took that mode's image pipeline apart step by step (reverse engineering) and rebuilt it on a computer: give it a DNG and it develops the photo locally following the same steps — no Xiaomi phone and no internet needed. The repository also includes an M9 style analysis and a "node checklist" that goes through what each step of the original does, how far the offline version gets, and where trade-offs were made. It suits anyone who wants to understand what Xiaomi's M9 mode actually does to colour, and anyone who wants to apply that look to photos in bulk on a computer.

**AnyCam** takes a more general idea called the "virtual sensor": first convert your camera's RAW into "what the raw data would have looked like if an M9 CCD had taken this photo", then let the M9 colour pipeline develop it. Besides M9 colour and black-and-white, it also connects Fujifilm X100VI film simulations (all 20), Leica M240/M10-R, Hasselblad X2D II 100C HNCS, OPPO Find X9 Ultra Master mode, ARRI LogC3, Leica L-Log, FotuFilm spectral film and more. It suits people who own another camera and want to try the colour character of an M9 or other cameras.

If you already shoot DNG on an M9, you don't need either project — your photos already have M9 colour. They are really for people who don't have an M9, or who want M9 colour on photos from other cameras. Neither project has a graphical interface; both run from the command line on a computer. You don't need a programming background to follow the README step by step, but set aside some time for setting up the environment.

## What it can do

- **OffLineM9**: DNG in, JPG out; two tunings — telephoto (default) and main camera — matching two of the Xiaomi 17 Ultra's lenses; includes the M9 style analysis and the original-pipeline node checklist.
- **AnyCam**: transplants M9 CCD colour and black-and-white, Fujifilm film simulations, Hasselblad HNCS and other pipelines onto any RAW file; the M9 backend includes auto white balance (presets and 63 colour-temperature steps) and optional dynamic-range expansion.

## How to use / notes

- You need a computer with Python, run from the command line (for example OffLineM9's `python -m m9.render input.dng -o out.jpg`; for AnyCam, `python run_anycam.py <subcommand> --help` lists all options). The AnyCam author suggests the easiest route is to let an AI assistant read `FORAGENT.md` in the repository first and help you configure the environment and locate the profile files.
- Both projects need **DCP files** (Adobe's colour profile for each camera — think of it as the camera's "colour ID card"). For accurate colour, OffLineM9 requires the official Adobe Standard `.dcp` for both the target (the Xiaomi 17 Ultra lens in question) and the camera your photo came from; without the source camera's DCP, colours such as grass can turn noticeably yellow on some lenses. AnyCam bundles no vendor files or Adobe profile data; the `.dcp` it needs is read from your own computer at run time.
- OffLineM9 has known trade-offs: Xiaomi-lens-specific steps such as multi-frame noise reduction, purple-fringe removal and distortion correction are not done, and the main camera's AI category-matrix blending is not recreated; see the node checklist in the original repository for details.
- Both projects only process photo files. They do not modify any camera or flash any firmware, and have no effect on an M9 body.

## Related projects

- [leica-m9-style-lut](leica-m9-style-lut.md): Another route to M9 colour: a LUT extracted from the firmware
- [m9-simulation colour-simulation LUT](m9-simulation.md): A colour-simulation LUT with a web demo to preview the look
- [Leica M Darkroom app](../02-tools-repair/leica-m-darkroom.md): Develop RAW with M9 colours on an Android phone

---

Go to the original repositories and star them to support the author: [OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) | [AnyCam](https://github.com/benbaobaoshigemi/AnyCam)
