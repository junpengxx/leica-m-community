<p align="center"><a href="../../03-修复工具/M9亮点坏线简单修复工具.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/03-herramientas-reparacion/M9-reparacion-pixeles.md">🇪🇸 Español</a></p>

# M9 Hot-Pixel / Bad-Line Repair Tool

> **Author notice (2026-12-12): this tool is under maintenance; links and downloads are paused, listing kept as record only.**

[Back to repair tools list](README.md) | [Back to home](../README.md)
Keywords: hot pixel repair, bad line, defect table, dark frame, eeprom, in-camera masking

In one line: shoot dark-frame DNGs, the tool locates hot pixels and vertical
lines in the browser on your own computer, and generates a package that
writes the results back into your own camera's defect table. **This is an
in-camera masking tool, not photo retouching.**

| Item | Details |
|---|---|
| Author | @Dabuliuxiansen (Xiaohongshu) |
| Original release | Xiaohongshu post "徕卡M9系列亮点坏线简易清除工具" (Leica M9 hot-pixel / bad-line simple removal tool) 🔴 **（链接暂停，作者维护中）** ; author's Baidu Netdisk 🔴 **（链接暂停，作者维护中）** |
| Copyright and permission | Copyright belongs to the original author; **redistribution here approved by the author** (2026-12-11). Download: 🔴 **下载暂停（作者维护中）** (31,481 bytes, SHA-256 `7c7b51c5c6c1be4203f227b0b51e2bc85fb51591d490e5a3092c2ed9cb182d8e`); original channels above |
| Type | In-camera masking (writes the camera's EEPROM defect table) |
| How it runs | Single-file HTML; double-click to open in a browser on Windows / macOS / Linux; runs entirely locally |
| Files | LeicaM9HotPixelRepair.html (92,060 bytes); archive LeicaM9HotPixelRepair.zip (31,481 bytes, containing the same HTML) |
| SHA-256 (measured by the maintainer on 2026-12-11) | HTML: 79d5fc3c47912993b8c3bd08e11177e2a586b29eb3cb34e16ab938ee393a75d8 ; ZIP: 7c7b51c5c6c1be4203f227b0b51e2bc85fb51591d490e5a3092c2ed9cb182d8e |
| Risk level | **High**: overwrites the whole EEPROM. You must first back up your own camera's baseline eeprom.bin and work with a full battery; rollback method below |

> Maintainer's check (2026-12-11): this HTML has no external resource
> references and no network-request code, consistent with the author's
> statement that it uploads no data and runs locally. Processing four DNGs
> of about 36 MB each needs roughly 1 GB of memory at peak — do it on a
> computer.

## The principle in one line

The M9 firmware has a debug channel: put `M9DbgCmd.ini` in the SD card root
and the camera executes its commands line by line at power-on. The tool uses
this to export/write back the defect table (eeprom.bin, 262,144 bytes); hot
pixels are appended to segment A, vertical lines are written into segment D
(each with 4 overwrites), and the factory records are kept.

## Usage steps (summary of the instructions inside the author's tool)

Preparation: lens cap on tight, uncompressed DNG, aperture F11, ISO 800,
camera held steady; shoot dark frames of **2 × 1 second + 2 × 8 seconds**,
in order (1-second ones first, then 8-second ones, while the sensor is
still cool). If the body is already warm, shoot two extra 8-second frames.

1. **Export your own camera's baseline**: download `M9DbgCmd.ini` from the
   tool, put it in the SD card root, insert the card and power on; when the
   buzzer plays "Popcorn" the command has run — wait for the tune to finish
   (about 8 seconds), then 2 more seconds, power off and remove the card.
   The extra `eeprom.bin` now on the card is the baseline; **copy it to your
   computer immediately — it is your only rollback basis.** Every camera's
   defect table is unique; never use someone else's bin as a base.
2. **Import the baseline and dark-frame DNGs**: in the tool page, import
   eeprom.bin and the four dark frames in turn (M9 uncompressed DNG,
   5216×3472, about 36 MB each).
3. **Detect**: click "开始检测" (Start detection); the offset and
   vertical-line sensitivity normally don't need changing.
4. **Generate the write package**: you can render a simulated preview first
   to see what remains after writing; after generating, download the two
   files to the card root and power on with a full battery to perform the
   write. The write overwrites the whole table; losing power halfway leaves
   a half-written state.
5. **Second write**: use as the baseline the eeprom.bin from the package you
   last wrote into the camera — do not use one freshly read back from the
   camera (the read-back table is already empty with CRC zeroed, and would
   lose what you already fixed).

## Rollback

Rename the baseline archived in step 1 to `eeprom.bin`, put it in the card
root, keep the ini as `ep l 0 0`, and power on to restore.

## Known cautions

- Dark-current noise in a warm camera drowns out weak hot pixels; shoot
  dark frames with a cold camera.
- A single interpolation pass removes only about 80%; the tool adds extra
  records for points still detected (up to 4 times).
- The author warns this is a test version: hot-pixel capture on the
  monochrome MM may mark points incorrectly for lack of samples; MM users
  should be careful.
- The steps on this page are a summary; read the full instructions inside
  the tool page before operating.


## Key points from the tool itself (compiled 2026-12-12)

- **Shooting decides detection**: lens cap tight, camera steady; two 1s frames
  then two 8s frames, finished before the sensor warms up. If the body is warm,
  shoot two extra 8s frames (four total); warm dark-current noise hides weak
  hot pixels, that bracket needs at least 3 frames or the tool skips it.
- **Detection logic**: grouped by shutter speed, then split cold/warm by noise.
  Cold frames must hit in every frame, plus any single frame over 40 ADU counts
  (some defects are intermittent). Warm frames need at least 3 hits.
  The 1s group catches structural defects, the 8s group dark-current hot pixels.
- **Parameters**: offsets ox/oy in sensor coordinates; vertical-line sensitivity
  z (column deviation / robust scale, lower is more sensitive). Usually leave them.
- **Import checks**: eeprom.bin structure is validated; a tail CRC mismatch only
  warns (camera-rewritten images have CRC zeroed). An image with zero records
  cannot be a baseline.
- **Generation**: hot pixels appended to section A, lines to section D (4 writes
  each), factory records kept. Points still detected get another record (max 4);
  one interpolation removes only about 80%. Use the simulated preview first.
- **Writing**: two files in the card root, full battery, power on. Whole-image
  overwrite; power loss mid-write leaves a half-written state. The Popcorn tune
  means the command ran; wait for it to finish (about 8s) plus 2s, then power off.
- **Rollback**: archived baseline renamed eeprom.bin in card root, ini `ep l 0 0`.
- **Local only**: single HTML file, no network, no install, no uploads; about
  1 GB RAM peak for four 36 MB DNGs. Do not open/save it in a rich-text editor.

## Two ways to repair in-camera defects, compared

The M9's CCD ships with a defect table stored in the sensor board's
calibration archive; when shooting, the firmware replaces each listed
pixel with a value computed from same-colour neighbours. As the sensor
ages, new defects (hot pixels, dark pixels, bad lines) keep appearing and
the factory table never updates itself, so new defects must be added.
The community currently has two routes. Both repair the same class of
fixed defects with the same factory same-colour interpolation; they differ
in where detection happens, where the table lives, what can be repaired,
and where the risk lies.

### Method 1: write a fixed table into the camera (this tool's route)

Detection on a computer: dark frames for hot pixels / vertical lines,
flat-field frames for dark pixels, judged by multi-frame consistency.
New records are written back into the BLEMISH table of the sensor board
calibration archive (segment A for single points, D for vertical lines;
limit 65,536 bytes, about 16,300 records), factory records kept, the whole
archive rebuilt with a fresh CRC. Coordinates are absolute sensor
coordinates; DNG coordinates convert with an offset of x +26, y +22.
One interpolation pass removes only about 80% (about 19.5% residual);
writing the same coordinate several times makes the camera interpolate
repeatedly, the residual falling by powers and never overshooting into an
opposite-colour point. The community edition writes at most 2 new records
per point per round and finishes in two rounds. Once written in, it works
under the factory firmware with any SD card.

**Key risk**: the sensor board is SPI Flash and the write command `ep l`
only page-programs, it does not erase; you must erase the whole chip with
`ep e` before writing. Writing without erasing turns the in-camera data
into the bitwise AND of old and new data: the archive is corrupted,
Hardware IDs show 0, and firmware updates fail (proven by firmware
disassembly, with byte-for-byte comparison). The original tool's ini lacked
the erase command; the community edition fixes this, and rollback likewise
requires erasing first. Power loss mid-write can be recovered from the
baseline backup — provided the original baseline still exists, so back it
up in several places and keep it permanently.

Measured on one M9 calibrated in 2010: 3,481 hot pixels, 485 dark pixels,
1 vertical line; segment A grew from 773 factory records to 8,705.

### Method 2: defect table on the card + enhanced firmware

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

### Comparison

| Aspect | Method 1: fixed table written in | Method 2: card table + enhanced firmware |
|---|---|---|
| Detection | Computer: dark + flat-field frames, multi-frame consistency, grouped | In-camera: 3 flat-field DNGs, single threshold, 2 of 3 |
| Repairs | Hot pixels, dark pixels, vertical lines (full segments) | Hot and dark pixels (single points only) |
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

## Related projects

- [FixBadPixels post-processing repair](fixbadpixels.md): Fix the camera vs fix the photo: this one covers future shots, that one covers shots already taken
- [leica-bedrock M9 emulator](../06-research/leica-bedrock.md): The same M9DbgCmd.ini service channel — study it in the emulator first

## Copyright statement

This tool is the work of its author, Dabuliuxiansen, and copyright belongs
to the author; in the original release the author states it is a free tool,
drawing on public GitHub information and built with the help of AI tools,
and no explicit open-source licence was found. This page is a community
introduction; original release links are in the table above. Authors who
want to claim, update or remove their work, please contact the maintainer.
