<p align="center"><a href="../../02-工具与修复/FixBadPixels后期修复.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/fixbadpixels.md">🇪🇸 Español</a></p>

# FixBadPixels post-processing repair [M9 tool]

> Model：M9 ｜ Type：Tools & Repair

[Back to repair tools](README.md) ｜ [Back to home](../README.md)
Keywords: dead pixel repair, bad column, vertical line, post-processing, DNG, existing photos

In one line: it repairs photos you have **already taken** — it writes the
dead-pixel / bad-column coordinates into the DNG, and Lightroom / Camera Raw
interpolates over them when opening the file. It never touches the camera,
so the risk is low.

| Item | Details |
|---|---|
| Author | Eric Chan (Adobe Camera Raw engineer, forum name madmanchan) |
| Original release | Documentation: https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.pdf · Download: https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.zip (v1.0, 2012-02-16) |
| Licence | Free tool; no specific licence stated in the original release. This archive only lists an introduction and the original links, and does not redistribute the file |
| Type | Post-processing repair (works on already-shot DNG files, does not touch the camera) |
| Applies to | DNG files from CCD bodies such as the M9; Mac only (Intel 64-bit, tested in the Snow Leopard / Lion era; whether it runs on modern macOS is to be verified) |

## Plain-language introduction

A dead pixel on a CCD sensor is more than a bright dot in the photo:
because of how a CCD reads out, it often drags into a whole vertical
line (a bad column).

There are two ways to deal with dead pixels — know which one you need:

- **In-camera masking** (e.g. the [M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md) listed here):
  writes the defect coordinates into the camera so future photos avoid them.
  It covers **photos you take from now on**; it cannot save photos already
  taken, and it modifies data inside the camera, so the risk is high.
- **Post-processing repair** (this FixBadPixels): works on DNG files you have
  **already shot**, on your computer, without touching the camera.
  If old photos have a bad line, or you don't want to risk in-camera
  masking, start here.

How it works, in plain words: it does not rewrite the photo's pixel data.
It writes a "these coordinates are defective" correction instruction into
the DNG file (the FixBadPixelsList opcode in DNG 1.3). When Lightroom /
Camera Raw later opens that DNG, it follows the instruction and
interpolates over the dead pixel / bad column using neighbouring pixels.
The original image data is untouched — think of it as a patch note attached
to the file.

One aside: isolated single hot pixels are usually mapped out automatically
when Lightroom / Camera Raw opens a DNG (community consensus), so you may
not need any tool for those. A bad column dragged into a line is what
automatic mapping cannot handle — that is where this tool, or in-camera
masking, comes in.

Who it suits: anyone wanting to rescue already-shot photos with a fixed
vertical line or dead pixels, or whose body has defects but who would
rather not modify data inside the camera for now. No programming needed,
but you do need to find pixel coordinates (steps below) and have a Mac.

## How to use it

1. **Find the coordinates**: drag a DNG that shows the bad line / dead pixel
   onto MakeDiagnostic in the tool package; it writes a diagnostic TIFF.
   Open that TIFF in Photoshop or another editor that reads out pixel
   coordinates, zoom to 100%, find the defect, and note the pixel
   coordinates (X, Y) of its top-left and bottom-right corners.
2. **Write the instruction**: drag the DNG you want to repair onto
   FixBadPixels and enter the coordinates in the dialog that appears
   (top-left X,Y and bottom-right X,Y); it writes a separate DNG with a `_fixed` suffix and leaves the original unchanged.
3. **Batch**: defects sit at fixed positions on the same body, so you only
   find the coordinates once; drag many DNG files in together to process
   them in one go.
4. **Verify**: open a processed DNG in Lightroom / Camera Raw and check
   that the bad line is gone.

## Notes

- **Back up the original DNG files first**: the author states it writes a
  separate `_fixed` file, leaves the original unchanged, and does not
  change pixel data; still keep an untouched copy before batch work.
- DNG only; JPEG / TIFF are not supported. The M9 shoots DNG natively,
  which is exactly right; RAW files in other formats can first be
  converted with Adobe DNG Converter.
- Mac only, and it is a 2012 tool (Intel 64-bit, tested in the Snow
  Leopard / Lion era). Whether it runs on modern macOS (especially Apple
  silicon machines) is to be verified; if it won't run, try an older Mac
  or a virtual machine, or take the in-camera masking route instead.
- Get the coordinates right: make sure the ruler units are pixels before
  reading numbers off the diagnostic image — a few pixels off and the
  repair lands in the wrong place.
- It repairs files, not the camera: new photos will still show the bad
  line and each batch needs processing. For a permanent fix you need
  in-camera masking or a repair service.

## Related projects

- [M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md): Fix the photo vs fix the camera: this one covers shots already taken, that one covers future shots

## Copyright

This tool is the work of Eric Chan; copyright remains with the author, who
describes it as a free tool in the original release. This page is a
community introduction; please download from the author's original link.
If the author would like to claim, update or remove this listing, please
contact the maintainers.
