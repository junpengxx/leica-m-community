<p align="center"><a href="../../02-工具与修复/卡上坏点表增强固件.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/02-herramientas-reparacion/tabla-defectos-tarjeta-firmware-mejorado.md">🇪🇸 Español</a></p>

# M9 defect table on the card + enhanced firmware (method 2)

> Model： M9 ｜ Type：Tools & Repair

[Back to overview: two methods](in-camera-defect-repair.md) | [Back to repair tools list](README.md) | [Back to home](../README.md)
Keywords: defect masking, enhanced firmware, card defect table, in-camera detection, transient hot pixels

In one line: flash an enhanced firmware patched on top of the factory
firmware; the camera detects defects itself, stores the defect table on
the SD card, loads it at every power-on, and runs the factory repair
routine a second pass when shooting. The factory defect table and all
calibration data stay byte-for-byte untouched.

## How it works

Another viable route is to modify the firmware: flash an enhanced firmware
patched on top of the factory firmware, adding a defect-masking menu item.
How it works:

1. **In-camera detection**: shoot 3 defocused DNGs of a white wall or
   overcast sky, choose detection in the menu; the camera reads the latest
   3 DNGs, compares every pixel with its 8 same-colour neighbours, and
   calls it a defect if it is brighter/darker beyond a threshold in at
   least 2 of the 3 frames. Results in about 10 seconds.
2. **Table on the card**: results are written to a defect-table file in the
   SD card root (sensor coordinates, same DNG +26/+22 conversion), capped
   at 4,096 points, single points only, no bad-line record format.
   Re-detecting merges with the old table; deleting the file disables
   masking, and changing cards means copying the file over or re-detecting.
3. **Loading and repair**: at every power-on or card insertion, the
   firmware loads the card table into memory (it can sit in a data slot the
   factory firmware does not use); when shooting, the factory defect-repair
   routine runs a second pass after the factory table to repair the user
   points, for both DNG and JPEG. The factory table and all calibration
   data stay byte-for-byte untouched.
4. **Per-shot hot-pixel repair**: the factory firmware contains a hot-pixel
   search (Blinker) designed to run only for long-exposure dark frames;
   enhanced firmware can change its switch condition so it runs on every
   shot, replacing any single pixel roughly twice as bright as its 8
   same-colour neighbours with their average. This fixes transient hot
   pixels on the spot (heat-related glitches, cosmic-ray single-frame
   points), but it cannot tell a defect from a real single-pixel highlight:
   stars and distant glints may be erased as false positives (riskier on
   the M9, which has no low-pass filter), so toggle it per scene.

Advantages: calibration data untouched, no risk of corrupting the archive,
everything done in-camera without a computer, and deleting the file or
reflashing factory firmware restores everything. Limitations: it depends
on enhanced firmware, the table travels with the card, only single points
(no bad lines), the 4,096-point cap cannot hold a badly aged sensor, and
detection from only 3 flat-field frames can miss hot pixels that only show
in dark frames, with no multi-pass coverage for strong points.

## Steps in outline

1. Flash the enhanced firmware following its instructions (reflashing
   factory firmware removes everything).
2. Shoot 3 defocused DNGs of a white wall or overcast sky, normally
   exposed, not blown out.
3. Choose defect detection in the menu and wait about 10 seconds; when the
   screen reports the point count and shows masking on, it is active and
   the defect-table file is written to the SD card root.
4. When changing cards, copy the defect-table file over or re-detect on
   the new card; deleting the file disables masking.
5. As new defects appear, re-run detection in the menu from time to time;
   no computer and no firmware reflash needed.

## Pros, cons and risks

**Pros**: calibration data untouched, no risk of corrupting the archive
or Hardware IDs showing 0; deleting the file or reflashing factory
firmware restores everything; all in-camera, detection can be refreshed
any time; per-shot hot-pixel repair fixes transient hot pixels, which
the fixed-table route cannot.

**Limitations / risks**: depends on enhanced firmware — if it stops being
maintained or you reflash factory firmware, masking goes with it; the
table travels with the SD card; single points only, no bad lines; the
4,096-point cap cannot hold a badly aged sensor; detection from only 3
flat-field frames can miss hot pixels that only show in dark frames, the
in-camera single threshold is less refined than computer-side multi-frame
grouped detection, and there is no multi-pass coverage for strong points;
per-shot repair may erase real single-pixel highlights such as stars and
distant glints, so toggle it per scene. Assess the risk of flashing
third-party firmware from its own instructions, and confirm battery level
and rollback before flashing.

## Related pages

- [Overview: two methods](in-camera-defect-repair.md): comparison and choosing
- [Method 1: M9 hot-pixel / bad-line repair tool](M9-hot-pixel-repair.md): fixed table written into the camera
