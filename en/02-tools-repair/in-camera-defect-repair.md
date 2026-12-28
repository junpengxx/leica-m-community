<p align="center"><a href="../../02-工具与修复/机内坏点修复两种方法.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/reparacion-defectos-en-camara.md">🇪🇸 Español</a></p>

# M9 in-camera defect repair: two methods

> Model: M9 | Type: Tools & Repair

[Back to repair tools list](README.md) | [Back to home](../README.md)
Keywords: defect repair, hot pixel, dark pixel, bad line, defect table, in-camera masking

The M9's CCD ships with a defect table stored in the sensor board's
calibration archive; when shooting, the firmware replaces each listed
pixel with a value computed from same-colour neighbours. As the sensor
ages, new defects (hot pixels, dark pixels, bad lines) keep appearing and
the factory table never updates itself, so new defects must be added.
The community currently has two routes. Both repair the same class of
fixed defects with the same factory same-colour interpolation; they differ
in where the table lives, their current status, and where the risk lies.

## The two routes

- **[Method 1: write a fixed table into the camera](M9-hot-pixel-repair.md)** —
  new defects are written back into the sensor board calibration archive's
  defect table; afterwards it works under the factory firmware with any
  SD card. The original tool (@达不溜先森（小红书）) repairs hot pixels and
  bad lines only; it is currently paused for maintenance at the author's
  notice, with links and downloads paused and no resumption date yet
  (2026-12-12), and this archive keeps the record. The @junpengxx tool,
  inspired by that research, has been taken down and is no longer
  downloadable; contact the author for a free repair.
  The cost: erasing/rewriting the whole calibration archive, the highest
  risk, and the original baseline must be backed up first.
- **[Method 2: defect table on the card + enhanced firmware](card-defect-table-enhanced-firmware.md)** —
  flash enhanced firmware (currently M9 Pro Max v1.4); the camera detects
  defects itself, the table (PIXMAP.BIN) lives on the SD card and loads at
  power-on, and the calibration archive stays byte-for-byte untouched.
  All in-camera, deleting the file disables it. The cost: it depends on
  enhanced firmware, the table travels with the card, obvious hot single
  points only, capped at 4,096 points; M9 Monochrom is untested and
  flashing it is not recommended.

### Comparison

| Aspect | Method 1: fixed table written in | Method 2: card table + enhanced firmware |
|---|---|---|
| Current status | Original tool paused for maintenance, links and downloads paused (resumption awaiting the author's notice); @junpengxx tool taken down, contact the author for a free repair | M9 Pro Max v1.4 enhanced firmware available to download and flash |
| Detection | On a computer (see the original tool's page; downloads currently paused) | In-camera: cap on, ISO 400, 1/30, 3 DNGs |
| Repairs | Original tool: hot pixels and bad lines | Obvious hot pixels only (single points; no dark/faint pixels or lines) |
| Capacity | — | Capped at 4,096 points |
| Strong points | — | Single interpolation, about 19.5% residual |
| Transient hot pixels | Not repaired (fixed coordinate table) | Not repaired (fixed coordinate table) |
| Depends on | Once written, factory firmware is enough | Enhanced firmware required; table travels with the card |
| Calibration-archive risk | High: whole-archive erase/write; missing erase or power loss corrupts (baseline recovers) | None: calibration untouched, deleting PIXMAP.BIN on the card disables it |
| Firmware-flashing risk | None: no firmware is flashed | Present: the enhanced firmware modifies the main-processor code; if the camera fails to boot, the SD update entry is gone and only repair service or a debug interface can recover it; M9 Monochrom untested, not recommended |
| Reversibility | Flash the original baseline back to factory state | Delete the card table or reflash factory firmware |
| Updating | Re-detect and re-write (original tool currently paused; for the taken-down tool, contact the author) | Re-detect in the menu, about 10 seconds; the new table overwrites the old one |

### Choosing / combining

- Bad lines, or no wish to depend on third-party firmware: method 1 lasts
  once written, but the original tool is currently paused and the
  @junpengxx tool has been taken down — contact the author for a free
  repair. Whoever does the work, first back up the original baseline in
  several places.
- Few defects, wary of the calibration archive, want convenience:
  choose method 2, at the cost of enhanced firmware and a table that
  travels with the card; M9 Monochrom is untested — do not flash it.
- The two can coexist: method 1's in-camera table works under any
  firmware, and method 2's card table supplements it.
  The same defect registered in both tables is merely interpolated once
  extra, harmless; but switch method 2's masking off before detecting for
  method 1, or the defects in your photos are already repaired and cannot
  be detected.
- Whichever route you choose, export and permanently back up the original
  baseline; it is the only complete copy of this camera's calibration data.

## Recommended route

**Step 1: when a table needs writing into the camera, contact the author.**
The method 1 tools are currently paused / taken down and no longer
downloadable; M9 owners who need the repair can contact the author, who
will do it for free. Once written, the effect is lasting and survives
card swaps and factory resets.

👉 [⭐ M9 hot pixel, black pixel and line repair tool (taken down; contact the author)](M9-defect-repair-tool.md)

**Step 2: cover later obvious hot pixels with the card method.** The card
method (M9 Pro Max v1.4) repairs from PIXMAP.BIN on the card without
writing into the camera; when new hot pixels appear, re-run the capped
detection (ISO 400, 1/30, 3 frames) to refresh the table — the new table
overwrites the old one. M9 Monochrom is untested and flashing it is not
recommended.

In short: **on-board method as the base, card method for daily top-ups**.
