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
Lens cap on, viewfinder covered. ISO 800, 1 second, 5 shots. Exposure compensation at zero; portrait or landscape both fine.

**Step 3: White frames (black pixels, white and colour dots)**
Point at an even white wall; out of focus is fine. ISO 160. First at normal exposure: three shots wide open, three at the smallest aperture — the wall lands at neutral grey, which is what makes white and colour dots visible. Then set exposure compensation to +1 EV and repeat both apertures, three each; black pixels show more strongly. Twelve frames in all, same position. All frames enter one pooled detection; exposure only moves the grey level and no frame is dropped. The M9 does not record aperture; the tool separates the groups by shutter speed.

**Step 4: Upload**
Drop all 17 DNGs into the tool page. It sorts dark and white frames, finds defects, separates dust, and shows a marked map plus a simulated result.

**Step 5: Write back**
Download the repair package, put its two files in the SD root, insert, power on, wait for the second chime plus 5 seconds, power off. Delete the two files on a computer and empty the trash; do not format in camera. Reinsert, power on, wait for the red LED to finish, power off and on again so the new defect table loads, then shoot normally.

**Table alignment**
The defect table length must be a multiple of 4; otherwise the following data sections shift, the camera cannot generate images and reports an SD card error. An odd number of new vertical lines triggers this; the tool splits a line segment when generating to restore alignment, coverage unchanged.

**Verify**
Shoot the same set again and choose "check only" in the tool. If anything remains, run "verify / strengthen" for another round.

## Related projects

- [In-camera defect repair: two methods](in-camera-defect-repair.md)
- [Card method: defect table on card](card-defect-table-enhanced-firmware.md)
