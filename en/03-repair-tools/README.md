<p align="center"><a href="../../03-修复工具/README.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-herramientas-reparacion/README.md">🇪🇸 Español</a></p>

# 03 · Repair Tools (hot pixels / dead pixels / bad lines)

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
[CCD corrosion check](../05-troubleshooting/ccd-corrosion.md) to tell
corrosion spots from dead pixels; bright red/white spots at fixed positions,
more obvious at high ISO and sometimes trailing into a vertical line, look
more like dead pixels / bad lines.

## Listed

| Tool | Author | Type | Systems | Download | Status |
|---|---|---|---|---|---|
| [In-camera defect repair: two methods (overview)](in-camera-defect-repair.md) | Community write-up | Two in-camera masking routes compared: fixed table written in vs card table + enhanced firmware | — | See the two method pages | Listed |
| ⭐ [On-board method: M9 bright / dead pixel & bad-line repair](M9-defect-repair-tool.md) | @junpengxx | In-camera masking (writes the defect table: bright/dead/colour pixels, vertical/horizontal lines, high risk) | Runs locally in a browser on Win/macOS/Linux | [GitHub Releases](https://github.com/junpengxx/leica-m9-hotpixel-repair/releases) | Listed |
| [On-board method: M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md) | @Dabuliuxiansen (Xiaohongshu) | In-camera masking (writes the defect table, high risk) | Runs locally in a browser on Win/macOS/Linux | 🔴 **Link paused (author maintenance)** · 🔴 **Download paused (author maintenance)** | Listed |
| [Card method: defect table on the card + enhanced firmware](card-defect-table-enhanced-firmware.md) | Community write-up | In-camera masking (card table, calibration untouched) | Enhanced-firmware menu | See detail page | Listed |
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
