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
- **Bad lines**: whole columns that run dark or bright; selector "visible lines only (recommended) / weak lines too"

## Usage in detail

**Back up your SD card first**: keep no other photos or files on the card; back everything up before you start.

**Step 1: Backup (once only)**
Download the guide package in the tool, put its two files in the SD card root, insert the card, power on, wait for the chime, power off. The card now holds the original calibration file; upload it back to the tool to make a restore package and keep it safe.

**Step 2: Dark frames (hot pixels and lines)**
Shoot dark frames first with the camera cold, review off, waiting for the red light to go out after each frame. Lens cap on, viewfinder covered, smallest aperture, 1 second: ISO 2500 x2 to screen for high-ISO lines, then ISO 800 x2 (4 frames; ISO 1600 is not needed). Dark frames are grouped by ISO, so a line visible only at high ISO is repaired too. More frames are more precise; portrait or landscape both fine.

**Step 3: White frames (black pixels, white and colour dots)**
Point at an even white wall; out of focus is fine, parallel to the wall, shifting slightly between frames. ISO 160: normal exposure and +1 EV, each at the widest and smallest aperture, 2 frames per combination (8 in total). At normal exposure the wall lands at neutral grey, which makes white and colour dots visible; at +1 EV black pixels show more strongly. All frames enter one pooled detection; exposure only moves the grey level and no frame is dropped. The M9 does not record aperture; the tool separates the groups by shutter speed. More frames are more precise.

**Step 4: Upload**
Drop all 12 DNGs into the tool page. It sorts dark and white frames, finds defects, separates dust, and shows a marked map plus a simulated result.

**Step 5: Write back**
Download the repair package, put its two files in the SD root, insert, power on, wait for the second chime plus 5 seconds, then format the card in the camera (Menu; copy any photos off first) and power off for a moment. Power on, wait for the red LED to go out, power off and on again so the new defect table loads, then shoot normally.

**Table alignment**
The defect table length must be a multiple of 4; otherwise the following data sections shift, the camera cannot generate images and reports an SD card error. An odd number of new vertical lines triggers this; the tool splits a line segment when generating to restore alignment, coverage unchanged.

**Verify**
Shoot the same set again and choose "check only" in the tool. If anything remains, run "verify / strengthen" for another round; residue keeps being topped up, with no cap on the total. Dead-pixel strength defaults to standard; the sensitive level is for users sure their CCD is cleaned comparatively clean.

## Related projects

- [In-camera defect repair: two methods](in-camera-defect-repair.md)
- [Card method: defect table on card](card-defect-table-enhanced-firmware.md)
