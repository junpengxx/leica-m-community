<p align="center"><a href="../../02-工具与修复/README.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/README.md">🇪🇸 Español</a></p>

# Tools & Repair

[Home](../README.md) ｜ [All projects](../all-projects.md) ｜ Two-axis taxonomy: model (M8/M9 family/M240/M10/M11/cross-model/other models [film M/SL/Q]) × type (firmware/tools & repair/guides & troubleshooting/research/resources)

| Name | Model | Type |
|---|---|---|
| [⭐ On-board method: M9 hot pixel, black pixel, colour dot and line repair tool](M9-defect-repair-tool.md) | M9 | Tools & Repair |
| [M9 Hot-Pixel / Bad-Line Repair Tool](M9-hot-pixel-repair.md) | M9 | Tools & Repair |
| [M9 defect table on the card + enhanced firmware (method 2)](card-defect-table-enhanced-firmware.md) | Cross-model (M9) | Tools & Repair |
| [CornerFix wide-angle colour-shift correction M8/M9 tool](cornerfix.md) | Cross-model (M8/M9) | Tools & Repair |
| [FixBadPixels post-processing repair M9 tool](fixbadpixels.md) | M9 | Tools & Repair |
| [M9 in-camera defect repair: two methods](in-camera-defect-repair.md) | Cross-model (M9) | Tools & Repair |
| [leica-m-darkroom M9 Colour Tool](leica-m-darkroom.md) | M9 | Tools & Repair |
| [leica-m10-shutter-counter M10 tool](leica-m10-shutter-counter.md) | M10 | Tools & Repair |
| [leica-m240-shutter-counter M240 tool](leica-m240-shutter-counter.md) | M240 | Tools & Repair |
| [libgphoto2 tethering library M9 tool](libgphoto2.md) | M9 | Tools & Repair |
| [M11ShutterCount M11 tool](m11-shutter-count.md) | M11 | Tools & Repair |
| [m8raw2dng M8 tool](m8raw2dng.md) | M8 | Tools & Repair |
| [m8raw2dng2 M8 tool](m8raw2dng2.md) | M8 | Tools & Repair |
| [M9 USB-Tethertool M9 tool](m9-usb-tethertool.md) | M9 | Tools & Repair |
| [msetter M11 tool](msetter.md) | M11 | Tools & Repair |
| [(Tool name)](template-repair-tool.md) | Cross-model (template) | Tools & Repair |
| [uncoded lens-metadata fixer M9 tool](uncoded.md) | M9 | Tools & Repair |
| [godox-m6-ttl film M tool](godox-m6-ttl.md) | Film M | Tools & Repair |
| [leica-sl-shutter-counter SL tool](leica-sl-shutter-counter.md) | SL | Tools & Repair |
| [Q3Looks Q tool](q3looks.md) | Q | Tools & Repair |
| [Q3Remote Q tool](q3remote.md) | Q | Tools & Repair |
| [leica-q3-profile-editor Q tool](leica-q3-profile-editor.md) | Q | Tools & Repair |

---


[Back to home](../README.md) | Keywords: hot pixel repair, dead pixel, bad line, red dot, vertical line, masking

Bright spots, red dots or vertical lines at fixed positions in your photos
are usually CCD dead pixels / bad lines. This section lists small tools by
community authors that help with these problems.

## First, tell the two kinds of tool apart

| Type | What it does | Risk |
|---|---|---|
| Post-processing repair tools | Fix dead pixels / bad lines in already-shot DNG/JPEG files on a computer | Low: doesn't touch the camera; back up originals first |
| In-camera masking tools | Write the dead-pixel coordinates into the camera/firmware so future photos avoid them automatically | High: modifies internal camera data; read the instructions and rollback method carefully first |

Not sure which problem you have? First see the
[CCD corrosion check](../03-guides-troubleshooting/ccd-corrosion.md) to tell
corrosion spots from dead pixels; bright red/white spots at fixed positions,
more obvious at high ISO and sometimes trailing into a vertical line, look
more like dead pixels / bad lines.

## Listed highlights

Highlights only — the full tools list is the table at the top of this page.

| Tool | Author | Type | Systems | Download | Status |
|---|---|---|---|---|---|
| [In-camera defect repair: two methods (overview)](in-camera-defect-repair.md) | Community write-up | Two in-camera masking routes compared: fixed table written in vs card table + enhanced firmware | — | See the two method pages | Listed |
| ⭐ [On-board method: M9 hot pixel, black pixel, colour dot and line repair tool](M9-defect-repair-tool.md) | @junpengxx | In-camera masking (on-board method) | — | Taken down — see detail page | Taken down |
| [Method 1: M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md) | @达不溜先森（小红书） | In-camera masking (writes the defect table, high risk) | Runs locally in a browser on Win/macOS/Linux | 🔴 **链接暂停（作者维护中）** · 🔴 **下载暂停（作者维护中）** | Paused (links/downloads paused, author maintenance) |
| [Method 2: defect table on the card + enhanced firmware](card-defect-table-enhanced-firmware.md) | Community write-up | In-camera masking (card table, calibration untouched) | Enhanced-firmware menu | See detail page | Listed |
| [FixBadPixels post-processing repair](fixbadpixels.md) | Eric Chan | Post-processing repair (fixes already-shot DNG files, low risk) | Mac only (Intel 64-bit, tested in the old-system era; modern macOS to be verified) | Author's original links: [PDF](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.pdf) · [Download ZIP](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.zip) | Listed |
| [libgphoto2 tethering library](libgphoto2.md) | gphoto project | Tethering library (USB/PTP transfer and remote capture, M9 supported) | Unix-like (mainly Linux) | [GitHub repository](https://github.com/gphoto/libgphoto2/) | Listed |
| [M9 USB-Tethertool](m9-usb-tethertool.md) | Tobias Spranger | Tethered shooting (Windows + Lightroom component) | Windows 11 | [Author's page](https://tobiasspranger.substack.com/p/56-leica-m9-tethering-how-to-tether) | Listed |
| [CornerFix wide-angle colour-shift correction](cornerfix.md) | Sandy McGuffog | Post-processing correction (red/cyan edge shift, flat-field) | Windows / Mac (Intel) | [Author's page](https://sites.google.com/site/cornerfix/) | Listed |
| [uncoded lens-metadata fixer](uncoded.md) | @arthursoares | Post-processing fix (rewrites borrowed-code lens names in DNG) | macOS 14+ (M8/M9 testing not stated) | [GitHub repository](https://github.com/arthursoares/uncoded) | Listed |

## Listing principles (copyright)

- One page per tool: author, original release link, copyright statement,
  version, file size, checksum, usage steps (with images), before/after
  comparison, known issues.
- **Stating copyright is not the same as granting redistribution rights.**
  Before a file is re-hosted in this repository, the author's explicit
  agreement must be obtained; if the author can't be reached or hasn't
  agreed, only an introduction and the author's original links (including
  the original Baidu Netdisk link) are given, and no files are copied.
- Authors who want to claim, update or remove their own tool: open an issue
  to contact the maintainer; these are handled first.

## Want to contribute your tool?

See [Contributing](../CONTRIBUTING.md), or send the maintainer your details
following the [repair tool page template](template-repair-tool.md).
