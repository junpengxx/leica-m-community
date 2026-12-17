<p align="center"><a href="../../04-研究与逆向/m9-simulation.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/04-investigacion/m9-simulation.md">🇪🇸 Español</a></p>

# m9-simulation [M9 Colour]

> Model：M9 ｜ Type：Research & Reverse Engineering ｜ Tags：colour

[Back to research projects list](../all-projects.md) | [Back to home](../README.md)

**In one line:** An M9 colour-science simulation: an STD-look 33-point `.cube` LUT (Rec.709) plus a web demo, so you can see the effect in the browser first and then apply the file to photos or video.

| Item | Details |
|---|---|
| Author | @Starship111-dyx |
| Original repository | [Starship111-dyx/m9-simulation](https://github.com/Starship111-dyx/m9-simulation) |
| Licence | Not stated in the original repository |
| Cameras / platform | Not stated in the original repository; the repository contains `Leica_M9_STD_33_Rec709.cube` and a web demo `index.html`, and has no README |

## Simple introduction

What this project does, in one sentence: it turns M9 colour into a ready-made filter file — apply it and a photo takes on the M9 flavour.

The terms in plain words: a **LUT** is a "colour filter lookup table" that photo/video software uses to convert colours into a target look; `.cube` is the most universal LUT file format. **33-point** describes how fine the table is (33 sample points per colour channel), a common size. **Rec.709** is the most common colour-space standard for video and screens; it is in the file name, meaning this LUT is designed for Rec.709 images. **STD** is the M9's standard look.

Who it suits: anyone who wants a quick taste of M9 colour without wrestling with complex tools — open the web demo in the repository to see the effect, and if it looks right, download the `.cube` file and load it into the photo or video editor you already use (most editors that support 3D LUTs can load `.cube`). No dedicated software to install, no programming.

One thing to be clear about: the original repository has no README, only the LUT file, the web demo and font files. So exactly what stage of image this LUT should be applied to, and the workflow the author recommends, are **not stated in the original repository**. The guidance below is general advice for `.cube` files, not the author's own words.

## What it can do

- `Leica_M9_STD_33_Rec709.cube`: the M9 STD look as a 33-point LUT, aimed at Rec.709 images.
- `index.html`: a web demo for previewing this colour simulation in the browser.

## How to use / notes

- General usage (not from the author): load the `.cube` in a photo/video editor that supports 3D LUTs, apply it to a photo or video, then adjust strength (if your software allows) plus exposure and white balance to taste.
- Since it is labelled Rec.709, it fits video or Rec.709-exported images best. You can try it on ordinary sRGB photos too, but the result may differ from what the author intended — the input requirements are not stated in the original repository, so try it on a copy of one photo and compare with the original before deciding.
- Licence and supported platforms are not stated in the original repository; before commercial use or redistribution, check with the author there first.

## Related projects

- [leica-m9-style-lut](leica-m9-style-lut.md): A LUT extracted from the stock firmware — a different source to compare
- [AnyCam / OffLineM9 colour porting](anycam-offlinem9.md): Port M9 colour to any RAW on a computer

---

Go to the original repository and star it to support the author: [Starship111-dyx/m9-simulation](https://github.com/Starship111-dyx/m9-simulation)
