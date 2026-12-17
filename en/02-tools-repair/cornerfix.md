<p align="center"><a href="../../02-工具与修复/CornerFix广角偏色校正.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/cornerfix.md">🇪🇸 Español</a></p>

# CornerFix wide-angle colour-shift correction [M8/M9 tool]

> Model：跨机型 ｜ Type：Tools & Repair ｜ Tags：colour

[Back to repair tools](README.md) | [Back to home](../README.md)
Keywords: red edge, cyan corner, Italian flag, wide-angle colour shift, flat-field, CornerFix

In one line: the classic cure for edge colour shift with wide-angle
lenses on the M8/M9 (the cyan-one-side, red-the-other "Italian flag"
effect), corrected at RAW level with a flat-field profile.

| Item | Details |
|---|---|
| Author | Sandy McGuffog |
| Original release | https://sites.google.com/site/cornerfix/ |
| Licence | GPL (open source; some portions copyright Adobe, per author's page) |
| Type | Post-processing correction (works on already-shot RAW/DNG, never touches the camera) |
| Works with | M8 / M9 and other DNG-convertible bodies with wide lenses; Windows XP or later / Mac (Intel, OS X 10.6 or later from 1.4.2.1) |

## What it is

Old and third-party wide-angles on the M9 often tint the frame edges
cyan on one side and red on the other — the red-edge / Italian flag
effect; causes and remedies are covered in
[red edge and wide-angle colour shift](../03-guides-troubleshooting/red-edge.md).
Picking the right lens profile in-camera fixes part of it; the rest
is post-processing, and CornerFix is the long-standing tool for that.

In plain terms: shoot a reference frame of an evenly lit white wall
or grey card; the tool measures how much this lens on this body
shifts colour and brightness at the edges and builds a correction
profile. Apply that profile to photos from the same lens and
aperture and the edges are pulled back to neutral. One profile per
lens-and-aperture combination.

Who it is for: regular users shooting wide/ultra-wide (especially
third-party and vintage glass) who are bothered by edge colour
shift. It never touches the camera; low risk.

## Notes

- Set the correct lens profile in-camera first, then correct in
  post — not the other way round (see the red-edge check page).
- The reference frame must be evenly lit; uneven light makes the
  correction add problems instead of removing them.
- An old project: interface and OS compatibility are whatever the
  author's page currently states. This archive only links there.

## Related projects

- [M9 / M9-P / M-E red edge and wide-angle colour shift](../03-guides-troubleshooting/red-edge.md): understand the effect and the checking order first, then finish with this tool
- [Lens detection and 6-bit coding](../03-guides-troubleshooting/lens-detection-6bit.md): the right in-camera profile fixes half the shift before post

## Copyright

This tool belongs to its author, Sandy, licence GPL. This page is a
community introduction; please download from the author's page.
Authors wishing to claim, update or remove their work: contact the
maintainer.
