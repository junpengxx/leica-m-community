<p align="center"><a href="../../03-修复工具/机内坏点修复两种方法.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-herramientas-reparacion/reparacion-defectos-en-camara.md">🇪🇸 Español</a></p>

# In-camera defect repair: two methods

[Back to repair tools list](README.md) | [Back to home](../README.md)
Keywords: defect repair, hot pixel, dark pixel, bad line, defect table, in-camera masking

The M9's CCD ships with a defect table stored in the sensor board's
calibration archive; when shooting, the firmware replaces each listed
pixel with a value computed from same-colour neighbours. As the sensor
ages, new defects (hot pixels, dark pixels, bad lines) keep appearing and
the factory table never updates itself, so new defects must be added.
The community currently has two routes. Both repair the same class of
fixed defects with the same factory same-colour interpolation; they differ
in where detection happens, where the table lives, what can be repaired,
and where the risk lies.

## The two routes

- **[Method 1: write a fixed table into the camera](M9-hot-pixel-repair.md)** —
  detect on a computer and write new defects back into the sensor board
  calibration archive's defect table; afterwards it works under the factory
  firmware with any SD card. The original tool (@Dabuliuxiansen (Xiaohongshu)) repairs hot pixels and bad lines only; a personal fork by @junpengxx, inspired by that research, adds flat-field dark-pixel detection, covering hot pixels, dark pixels and lines (repository private for now, still being refined, not public). About 16,300 records, multi-pass coverage for strong points.
  The cost: erasing/rewriting the whole calibration archive, the highest
  risk, and the original baseline must be backed up first.
- **[Method 2: defect table on the card + enhanced firmware](card-defect-table-enhanced-firmware.md)** —
  flash enhanced firmware; the camera detects defects itself, the table
  lives on the SD card and loads at power-on, and the calibration archive
  stays byte-for-byte untouched. All in-camera, deleting the file disables
  it, and per-shot repair can fix transient hot pixels. The cost: it depends
  on enhanced firmware, the table travels with the card, single points only,
  capped at 4,096 points.

### Comparison

| Aspect | Method 1: fixed table written in | Method 2: card table + enhanced firmware |
|---|---|---|
| Detection | Computer: dark + flat-field frames, multi-frame consistency, grouped | In-camera: 3 flat-field DNGs, single threshold, 2 of 3 |
| Repairs | Original: hot pixels, vertical lines (full segments); personal fork (@junpengxx) adds dark pixels | Hot and dark pixels (single points only) |
| Capacity | About 16,300 records | Capped at 4,096 points |
| Strong points | Multi-pass coverage, two rounds to below noise | Single interpolation, about 19.5% residual |
| Transient hot pixels | Not repaired (fixed coordinate table) | Per-shot repair can fix them, risking stars |
| Depends on | Factory firmware is enough; computer for detection/generation | Enhanced firmware required; table travels with the card |
| Risk | High: whole-archive erase/write; missing erase or power loss corrupts (baseline recovers) | Low: calibration untouched, deleting the file disables it |
| Reversibility | Flash the original baseline back to factory state | Delete the card table or reflash factory firmware |
| Updating | Re-shoot, re-detect, re-flash; usually two rounds | Re-detect in the menu, about 10 seconds |
| Suits | Many defects, bad lines, want it done thoroughly and will back up | Few defects, wary of calibration data, want convenience |

### Choosing / combining

- Many defects, bad lines, or no wish to depend on third-party firmware:
  choose method 1, provided you first back up the original baseline in
  several places and follow the erase-then-write procedure strictly.
- Few defects, wary of the calibration archive, often shooting long
  exposures and worried about transient hot pixels: choose method 2, at
  the cost of enhanced firmware and a table that travels with the card.
- The two can coexist: method 1's in-camera table works under any
  firmware, and method 2's card table and per-shot repair supplement it.
  The same defect registered in both tables is merely interpolated once
  extra, harmless; but switch method 2's masking off before detecting for
  method 1, or the defects in your photos are already repaired and cannot
  be detected.
- Whichever route you choose, export and permanently back up the original
  baseline; it is the only complete copy of this camera's calibration data.

## Recommended route

**Step 1: write it into the camera with the on-board method.** One write, lasting effect, survives card swaps and factory resets; repairs hot pixels, black pixels and lines.

👉 [⭐ M9 hot pixel, black pixel and line repair tool](M9-defect-repair-tool.md)

**Step 2: cover later defects with the card method.** It applies the card's defect table on every shot without touching the camera. Stubborn dust that a blower cannot shift gets masked too; once cleaned or moved, just re-run detection to refresh the table.

In short: **on-board method as the base, card method for daily top-ups**.
