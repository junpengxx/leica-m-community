# ⭐ On-board method: M9 hot pixel, black pixel and line repair tool

| Author | @junpengxx |
|---|---|
| Repository | https://github.com/junpengxx/leica-m9-hotpixel-repair |
| Download | [Releases](https://github.com/junpengxx/leica-m9-hotpixel-repair/releases) |
| Licence | See repository |
| Models | M9 / M9-P / M-E |

Inspired by @Dabuliuxiansen (Xiaohongshu).

## What it is

A single-file tool that runs in your browser, no installation. Take a few test shots, upload them, and it finds the sensor defects, builds a repair package, and writes it back to the camera so future photos come out clean.

## How it works (briefly)

The M9 already carries a factory defect table inside: for every shot the camera patches those pixels from their neighbours. New defects from ageing are not in the table, so they show up in photos. This tool finds the new defects, adds them to the table, and writes it back to the in-camera calibration area. It survives card swaps and factory resets.

Detection uses two sets of shots: dark frames with the cap on find hot pixels and bad lines; white frames of a plain wall find black pixels. Dust is separated automatically — dust shows at small apertures and vanishes wide open, true defects do not change with aperture — so dust never enters the table.

## What it repairs

- **Hot pixels**: bright pixels in dark areas
- **Black pixels**: fixed dark pixels on walls and sky, including defect clusters
- **Bad lines**: whole columns that run dark or bright

## Usage

The tool page guides you step by step: export and back up the original calibration file, shoot and upload dark and white frames, then write the repair package back from the SD card. Shoot again afterwards to verify, and strengthen a second time if needed.

## Related projects

- [In-camera defect repair: two methods](in-camera-defect-repair.md)
- [Card method: defect table on card](card-defect-table-enhanced-firmware.md)
