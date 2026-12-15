# ⭐ On-board method: M9 hot pixel, black pixel and line repair tool

| Author | @junpengxx |
|---|---|
| Repository | https://github.com/junpengxx/leica-m9-hotpixel-repair |
| Download | [Releases](https://github.com/junpengxx/leica-m9-hotpixel-repair/releases) |
| Licence | See repository |
| Models | M9 (M9-P / M-E share the platform, not yet verified) |

Inspired by @Dabuliuxiansen (Xiaohongshu).

## What it is

A single-file tool that runs in your browser, no installation. Take a few test shots, upload them, and it finds the sensor defects, builds a repair package, and writes it back to the camera so future photos come out clean.

## How it works (briefly)

The M9 already carries a factory defect table inside: for every shot the camera patches those pixels from their neighbours. New defects from ageing are not in the table, so they show up in photos. This tool finds the new defects, adds them to the table, and writes it back to the in-camera calibration area. It survives card swaps and factory resets.

Detection uses two sets of shots: dark frames with the cap on find hot pixels and bad lines; white frames of a plain wall find black pixels, white dots and red/green/blue colour dots in one pass. Dust is separated automatically — dust shows at small apertures and vanishes wide open. Strong colour dots that appear only wide open are judged separately; wall reflections move and fail the same-position repeat test.

## What it repairs

- **Hot pixels**: bright pixels in dark areas
- **Black pixels**: fixed dark pixels on walls and sky, including defect clusters
- **Colour dots**: fixed red/green/blue bright pixels on walls and grey backgrounds (Lightroom hides them; camera JPEGs show them)
- **Bad lines**: whole columns (vertical) or rows (horizontal) that run dark or bright, written over the measured faulty range only; selector "visible lines only (recommended) / weak lines too". Adjacent double lines use a far reference, and lines at the frame edge are detected too. **Note: long horizontal-line segments are not yet verified on a camera with a real horizontal line; keep the restore package.**

## Usage in detail

**Back up your SD card first**: keep no other photos or files on the card; back everything up before you start.

**Step 1: Backup (once only)**
Download the guide package in the tool, put its two files in the SD card root, insert the card, power on, wait for the chime, power off. The card now holds the original calibration file; upload it back to the tool to make a restore package and keep it safe.

**Step 2: Dark frames (hot pixels and lines)**
Dark frames first, lens cap tight. Uncompressed DNG, smallest aperture, 1 second; ISO 2500 x2, then ISO 800 x2, 4 in all. Compensation at zero, playback off, wait for the red LED to go out before each next shot.

**Step 3: White frames (black pixels, white and colour dots)**
White frames after: face a white wall, focus at infinity, within 1 m of the wall; shift slightly or turn the tripod a little between frames. Uncompressed DNG, ISO 160: normal exposure, two wide open and two at smallest aperture; +1 EV, two each again. Eight in all. More shots are more accurate; two per group minimum. All frames enter one pooled detection; exposure only moves the grey level and no frame is dropped. The M9 does not record aperture; the tool separates the groups by shutter speed.

**Step 4: Upload**
Drop all 12 DNGs into the tool page (uncompressed DNG only; compressed files are flagged in red with an error). It sorts dark and white frames, finds defects, separates dust, and shows a marked map plus a simulated result. The photo gate only marks suspect frames (locally saturated, non-flat, light-leaked, size-mismatched) for you to delete, never auto-rejects; exposure departing from the recipe warns only and may cause false positives. An abnormal baseline is refused at import, and several .bin files at once are refused (import one at a time, latest wins); coordinates are fixed for the Leica M9 (model selector). "Detect only" cannot build a package; the flashing checklist resets for every new package.

**Step 5: Write back**
Format the card and fully charge the camera. Unzip the repair package, put only eeprom.bin + M9DbgCmd.ini in the SD root, power on, wait for the chime plus 5 seconds. Format the card in camera, then power off. Power on, wait for the red LED to go out, power off and on again — this loads the new table — then shoot normally.

**Table alignment**
The defect table length must be a multiple of 4; otherwise the following data sections shift, the camera cannot generate images and reports an SD card error. An odd number of new vertical lines triggers this; the tool splits a line segment when generating to restore alignment, coverage unchanged.

**Verify**
Shoot the same set again and choose "check only" in the tool. If anything remains, run "verify / strengthen" for another round. Each round keeps its own page, earlier rounds stay in colour for review; on the verify page, hold the small button to see the previous round's defect map (same continuous session only), release to return. Same-round re-detection overwrites the old result. The weak-line toggle does not re-run detection.

## Related projects

- [In-camera defect repair: two methods](in-camera-defect-repair.md)
- [On-board method: M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md)
- [Card method: defect table on card](card-defect-table-enhanced-firmware.md)
