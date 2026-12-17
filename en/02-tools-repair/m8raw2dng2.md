<p align="center"><a href="../../02-工具与修复/m8raw2dng2.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/m8raw2dng2.md">🇪🇸 Español</a></p>

# m8raw2dng2 [M8 tool]

> Model：M8 ｜ Type：Tools & Repair

[Back to research list](../all-projects.md) | [Back to home](../README.md)

**In short: Converts the M8 service mode's 14-bit raw dumps into DNG files Lightroom can open, on your computer — full sensor data without flashing anything.**

| Item | Detail |
|---|---|
| Author | @botrx555 |
| Original repo | [botrx555/m8raw2dng2](https://github.com/botrx555/m8raw2dng2) |
| Licence | MIT |
| Camera | Leica M8 (diagnostic-mode RAW files; M8.2 support is not stated in the original repo) |

## Plain-English introduction

The M8 has a hidden service mode that dumps the sensor's full 14-bit data as a .RAW file. 14-bit means far more tonal steps recorded (16,384 levels, where the stock DNG has 256), so heavy shadow lifts band far less. But that .RAW is not a standard format — Lightroom and other mainstream raw editors reject it — so it must be converted to DNG on a computer first. That conversion is this tool's job.

It is a clean-room rewrite: reimplemented from scratch without looking at the original m8raw2dng code, matching its output byte for byte (except the estimated aperture value), while being open source and cross-platform. The original was a Windows program plus a separate Mac droplet; this version runs on Windows, macOS and Linux and has a graphical interface, so no command line is required.

Who it suits: people who do not want to flash firmware but still want the 14-bit data, and people who already flashed the 14-bit firmware but want this tool's extras such as dark-field correction. If you only shoot the stock 8-bit DNG you do not need it — that already opens everywhere; this tool is only for the service-mode .RAW.

## What it does

- Converts each .RAW + matching .JPG pair into a standard DNG, reading exposure, ISO, focal length, body serial and more from the JPG.
- Dark-field correction: calibrate your body once with lens-cap dark frames, then conversions automatically fix fixed-pattern sensor noise; defect columns (a vertical line in the image) can be detected and repaired.
- Fills in the aperture value for un-coded lenses, recovered from the camera's light meters or made exact after a one-time calibration.
- A matching .BIA dark frame from a long exposure is subtracted automatically when present.
- Can embed the full-resolution JPG in the DNG as its preview.

## How to use it, and cautions

First record the .RAW files on the camera: from powered on, press RIGHT 4 times, LEFT 3 times, RIGHT once, then SET; the Compression menu gains a "JPG fine+RAW" option — select it. The setting does not survive power-off (auto power-save counts), so disable auto power-down and re-check after every power cycle. Each shot writes a .RAW and a .JPG; keep them together. Service mode is undocumented and entered at your own risk; leave its diagnostic items alone.

On the computer, two ways to run it:

- Easy way: each release includes standalone Mac and Windows builds that need no Python. They are unsigned: on macOS right-click → Open the first time; on Windows choose "Run anyway" in SmartScreen. Once each.
- Script way: install Python 3.8 or newer plus the NumPy library (the GUI also needs Tk, usually bundled with Python).

Conversion creates new DNG files on the computer and does not modify your originals, so trying it is low-risk: convert one or two frames first, open them in Lightroom to confirm, then batch the rest.

## Related projects

- [m8raw2dng](m8raw2dng.md): The early implementation; this tool is the clean-room rewrite

## Support the author

If you find it useful, star the original repo: [botrx555/m8raw2dng2](https://github.com/botrx555/m8raw2dng2)
