<p align="center"><a href="../../02-工具与修复/卡上坏点表增强固件.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/tabla-defectos-tarjeta-firmware-mejorado.md">🇪🇸 Español</a></p>

# M9 defect table on the card + enhanced firmware (method 2)

> Model: M9 | Type: Tools & Repair

[Back to overview: two methods](in-camera-defect-repair.md) | [Back to repair tools list](README.md) | [Back to home](../README.md)
Keywords: defect masking, enhanced firmware, card defect table, in-camera detection, hot pixels

In one line: flash an enhanced firmware patched on top of the factory
firmware; the camera detects obvious hot pixels itself, stores the defect
table on the SD card, and repairs them by interpolation via the factory
repair routine when shooting. The factory defect table and all calibration
data stay byte-for-byte untouched.
Current implementation: [Leica M9 Pro Max enhanced firmware](../01-firmware/Leica-M9-Pro-Max.md) v1.4 (checked 2026-12-28). Menu path: "坏点屏蔽 → 检测坏点" (bad-pixel masking → detect bad pixels).

## How it works

1. **In-camera detection**: lens cap on, ISO 400, shutter 1/30 (not A mode),
   shoot 3 DNGs, then run detection from the menu ("坏点屏蔽 → 检测坏点", bad-pixel masking → detect bad pixels); the camera finds obvious
   hot single pixels and reports the count after a dozen seconds or so.
   If the shots do not qualify it asks for a retake and keeps the old table.
2. **Table on the card**: results are written to `PIXMAP.BIN` in the SD card
   root, capped at 4,096 points, single points only, no bad-line record
   format. A successful re-detection overwrites the old table (not a merge);
   deleting the file or formatting the card disables masking, and changing
   cards means copying the file over or re-detecting.
3. **Loading and repair**: when shooting, the factory defect-repair routine
   repairs the listed points by interpolation, for both DNG and JPEG, only
   for shots taken after detection. The factory table and all calibration
   data stay byte-for-byte untouched.

Advantages: calibration data untouched, no risk of corrupting the archive,
everything done in-camera without a computer, and deleting the file or
reflashing factory firmware restores everything. Limitations: it depends on
enhanced firmware, the table travels with the card, only obvious hot single
pixels are repaired — dark pixels, faint hot pixels and bad lines are not —
and the 4,096-point cap cannot hold a badly aged sensor.

## Steps in outline

1. Flash the enhanced firmware following its instructions (reflashing
   factory firmware removes everything).
2. Lens cap on, ISO 400, shutter dial at 1/30, shoot 3 DNGs.
3. Run defect detection in the menu ("坏点屏蔽 → 检测坏点") and wait a dozen seconds or so; when the
   screen reports the point count and shows masking on, it is active and the
   defect-table file is written to the SD card root.
4. When changing cards, copy the defect-table file over or re-detect on the
   new card; deleting the file or formatting the card disables masking.
5. As new obvious hot pixels appear, re-run detection in the menu from time
   to time; no computer and no firmware reflash needed. The new table
   overwrites the old one.

## Pros, cons and risks

**Pros**: calibration data untouched, no risk of corrupting the archive or
Hardware IDs showing 0; deleting the file or reflashing factory firmware
restores everything; all in-camera, detection can be refreshed any time.

**Limitations / risks**: depends on enhanced firmware — if it stops being
maintained or you reflash factory firmware, masking goes with it; the table
travels with the SD card; only obvious hot single pixels are repaired, not
dark pixels, faint hot pixels or bad lines; the 4,096-point cap cannot hold
a badly aged sensor; transient single-frame hot pixels (heat, cosmic rays)
are not in the fixed table and cannot be repaired. Assess the risk of
flashing third-party firmware from its own instructions, and confirm battery
level and rollback before flashing.

## Related pages

- [Overview: two methods](in-camera-defect-repair.md): comparison and choosing
- [Method 1: M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md): fixed table written into the camera
- [Leica M9 Pro Max enhanced firmware](../01-firmware/Leica-M9-Pro-Max.md): current implementation
