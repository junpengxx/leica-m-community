<p align="center"><a href="../../06-研究工具/README.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../../es/06-investigacion/README.md">🇪🇸 Español</a></p>

# 06 · Research Projects

[Back to home](../README.md) | Keywords: research, reverse engineering, firmware structure, colour science, LUT, DCP, open-source projects

Good community research on the M9 is collected here: firmware reverse
engineering, colour recreation, style LUTs. Everything links to the author's
original project — go there and star it to support the author.

## Firmware and camera-internals research

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="leica-m9-firmware"></a>[leica-m9-firmware](leica-m9-firmware.md) | @jacobjuul | Firmware teardown | ⭐ The most complete M9 firmware teardown so far: PWAD container, 1021-byte XOR table, CRC-32, 20 colour matrices and tone curves, 58-lens detection table, dual-processor service console; includes unpack/verify/replace tools and a reference rendering implementation (MIT) |
| <a id="leica-bedrock"></a>[leica-bedrock](leica-bedrock.md) | @DujDDx | M9 simulator | ⭐ M9 emulator: runs the stock 1.216 main-processor firmware (BF547) on a computer, with screen/buttons/virtual SD card/USB, for repair and preservation research — aiming to rebuild service knowledge such as CCD bad-pixel remapping; contains no Leica firmware, bring your own 1.216 file (SHA-256 matches this archive); PolyForm Noncommercial 1.0.0 licence (patches GPL-3.0+); created 2026-12-10, bilingual README. ⚠️ Warning: never put the experimental `M9DbgCmd.ini` into a real camera |
| <a id="leicahacks"></a>[LeicaHacks](leicahacks.md) | @alexhude | Firmware unpacker | Early M firmware reverse-engineering toolkit: `pwadsplit` unpacks M8/M9 firmware packages, `xortool` handles the M9 firmware XOR encryption |
| <a id="leica-m9-research-public"></a>[leica-m9-research-public](leica-m9-research-public.md) | @saramhs5-art | Body internals research | M9/M9-P 1.216 camera-internals research notes: USB/PTP, service initialisation, storage and FIS/NOR, resident interfaces; publishes only research findings and offline tools, no firmware or disassembly |

## Colour research and recreation

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="offline-m9"></a>[OffLineM9](anycam-offlinem9.md) | @benbaobaoshigemi | RAW rendering replica | Offline RAW rendering recreation reverse-engineered from the Xiaomi 17 Ultra's "Leica Moment · M9", with M9 style analysis and node checklists |
| <a id="anycam"></a>[AnyCam](anycam-offlinem9.md) | @benbaobaoshigemi | Colour transfer tool | Virtual-sensor colour porting: transplant M9 CCD colour and B&W, Fujifilm film simulations and other pipelines onto any RAW file (GPL-3.0-or-later) |
| <a id="leica-m9-style-lut"></a>[leica-m9-style-lut](leica-m9-style-lut.md) | @LaowuENT | Colour LUT | Style LUTs extracted from M9 firmware (1.210/1.216): Capture One ICC, generic .cube, Lightroom XMP; B&W / vintage / colour |
| <a id="leica-m-darkroom"></a>[leica-m-darkroom](leica-m-darkroom.md) | @marvinsir | Phone darkroom app | Offline Android darkroom app: M9 CCD colour model developing RAW locally on the phone, with film-negative development and LUTs |
| <a id="m9-simulation"></a>[m9-simulation](m9-simulation.md) | @Starship111-dyx | Colour simulation LUT | M9 colour-science simulation: STD 33-point .cube LUT (Rec.709) and a web demo |

## M10 research

| Project | Author | What | Does what |
| --- | --- | --- | --- |
| <a id="leica-m10-toolkit"></a>[leica-m10-toolkit](leica-m10-toolkit.md) | @Issue421 | M10 firmware analysis toolkit | Read-only analysis: package codec and offline inspection, XPan frame, ASC/film filters, touchscreen research; no firmware writer, no flashing (MIT) |
| <a id="leica-m10-shutter-counter"></a>[leica-m10-shutter-counter](leica-m10-shutter-counter.md) | @diogodh | M10 shutter counter | Wi-Fi read-only shutter count/serial/firmware/battery; excludes Live View shutter actions (MIT) |

## M240 research

| Project | Author | What | Does |
| --- | --- | --- | --- |
| <a id="leica-m240-shutter-counter"></a>[leica-m240-shutter-counter](leica-m240-shutter-counter.md) | @diogodh | M240 shutter counter | USB read-only shutter count; author states not hardware-tested (MIT) |

## M11 research

| Project | Author | What | Does |
| --- | --- | --- | --- |
| <a id="m11-firmware-notes"></a>[m11-firmware-notes](m11-firmware-notes.md) | @matnetik | M11 firmware reverse engineering | .FW container, integrity checks, JPEG color pipeline tables and rebuild tooling; no firmware binaries, modified flashing risks bricking/warranty (MIT) |
| <a id="msetter"></a>[msetter](msetter.md) | @timoarnall | M11 profile setup tool | Big-screen user profiles exported as settings.lcse; back up before importing (MIT) |
| <a id="m11-shutter-count"></a>[M11ShutterCount](m11-shutter-count.md) | @halftruths | M11 shutter counter | USB-C read-only shutter and usage counters; limited author-tested scope (MIT) |
| <a id="leica-m11-ev-lock"></a>[leica-m11-ev-lock](leica-m11-ev-lock.md) | @diversario | M11 AE-lock patch research | M11-D exposure-lock timing analysis and patch record; 🔴 modified-firmware high risk, not recommended for ordinary users (MIT) |

## Sibling model M8 (methods worth borrowing)

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="leica-m8-atelier"></a>[leica-m8-atelier](leica-m8-atelier.md) | @Metalheadache | M8 firmware integration | INFO film presets, three auto-WB modes, camera stats, Quick RAW, dial EV/ISO; link only, full UPD not mirrored (MIT) |
| <a id="leicam8-mod"></a>[LeicaM8-mod](leicam8-mod.md) | @lukebaze | M8 film-look firmware | Kodachrome 64 / Portra 160 film looks for the M8 JPG pipeline (modelled from Kodak datasheets), combinable with the 14-bit DNG patch when flashing |
| <a id="leica-m8-firmware"></a>[leica-m8-firmware](leica-m8-firmware.md) | @gasdevmco | M8 firmware patch | M8 community firmware patches: 14-bit DNG, INFO camera stats, dial EV/ISO, etc.; its model of not bundling Leica firmware and having users patch their own factory file is worth borrowing for the M9 |
| <a id="m8-firmware-refresh"></a>[m8-firmware-refresh](m8-firmware-refresh.md) | @WarsawYing | M8 combined patch | Integrated M8 2.014 patches: arrow-key ISO / white-balance shift, A/B JPG look switching, 14-bit DNG, combining gasdevmco and lukebaze work (bilingual docs) |
| <a id="m8raw2dng2"></a>[m8raw2dng2](m8raw2dng2.md) | @botrx555 | RAW-to-DNG tool | Clean-room Python converter for Leica M8 diagnostic-mode RAW dumps to DNG |
| <a id="m8raw2dng"></a>[m8raw2dng](m8raw2dng.md) | @BlackCursive | RAW-to-DNG tool | Leica M8 RAW-to-DNG converter (earlier implementation) |

## Related but not M9 (avoiding confusion)

- <a id="open-camera-firmware"></a>[open-camera-firmware](https://github.com/iampaulc/open-camera-firmware)
  (@iampaulc): its Leica support is for D-Lux / V-Lux / C-Lux class Venus-engine
  cameras and the Q (.quf), and has nothing to do with the M9.
- libgphoto2: the M9 is on its USB/PTP control support list (file transfer /
  remote control, not flashing).

## Listing criteria

Directly related to the M9, with public results (code, documents or data),
and an author who can be credited. To recommend a project: open an issue
with the link and a one-line reason; see [Contributing](../CONTRIBUTING.md).
