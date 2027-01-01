<p align="center"><a href="../全项目索引.md">🇨🇳 中文</a> | 🇬🇧 English | <a href="../es/todos-los-proyectos.md">🇪🇸 Español</a></p>

# All projects index

> Model: Cross-model (all digital M + other models) | Type: Research & Reverse Engineering

[Back to home](README.md) | Keywords: research, reverse engineering, firmware structure, colour science, LUT, DCP, open-source projects

Good community research on the digital Leica M line is collected here: firmware reverse
engineering, colour recreation, style LUTs. Everything links to the author's
original project — go there and star it to support the author.

## Firmware and camera-internals research

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="leica-m9-firmware"></a>[leica-m9-firmware](04-research/leica-m9-firmware.md) | @jacobjuul | Firmware teardown | ⭐ The most complete M9 firmware teardown so far: PWAD container, 1021-byte XOR table, CRC-32, 20 colour matrices and tone curves, 58-lens detection table, dual-processor service console; includes unpack/verify/replace tools and a reference rendering implementation (MIT) |
| <a id="leica-bedrock"></a>[leica-bedrock](04-research/leica-bedrock.md) | @DujDDx | M9 simulator | ⭐ M9 emulator: runs the stock 1.216 main-processor firmware (BF547) on a computer, with screen/buttons/virtual SD card/USB, for repair and preservation research — aiming to rebuild service knowledge such as CCD bad-pixel remapping; contains no Leica firmware, bring your own 1.216 file (SHA-256 matches this archive); PolyForm Noncommercial 1.0.0 licence (patches GPL-3.0+); created 2026-12-10, bilingual README. ⚠️ Warning: never put the experimental `M9DbgCmd.ini` into a real camera |
| <a id="leicahacks"></a>[LeicaHacks](04-research/leicahacks.md) | @alexhude | Firmware unpacker | Early M firmware reverse-engineering toolkit: `pwadsplit` unpacks M8/M9 firmware packages, `xortool` handles the M9 firmware XOR encryption |
| <a id="leica-m9-research-public"></a>[leica-m9-research-public](04-research/leica-m9-research-public.md) | @saramhs5-art | Body internals research | M9/M9-P 1.216 camera-internals research notes: USB/PTP, service initialisation, storage and FIS/NOR, resident interfaces; publishes only research findings and offline tools, no firmware or disassembly |

## Colour research and recreation

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="offline-m9"></a>[OffLineM9](04-research/anycam-offlinem9.md) | @benbaobaoshigemi | RAW rendering replica | Offline RAW rendering recreation reverse-engineered from the Xiaomi 17 Ultra's "Leica Moment · M9", with M9 style analysis and node checklists |
| <a id="anycam"></a>[AnyCam](04-research/anycam-offlinem9.md) | @benbaobaoshigemi | Colour transfer tool | Virtual-sensor colour porting: transplant M9 CCD colour and B&W, Fujifilm film simulations and other pipelines onto any RAW file (GPL-3.0-or-later) |
| <a id="leica-m9-style-lut"></a>[leica-m9-style-lut](04-research/leica-m9-style-lut.md) | @LaowuENT | Colour LUT | Style LUTs extracted from M9 firmware (1.210/1.216): Capture One ICC, generic .cube, Lightroom XMP; B&W / vintage / colour |
| <a id="leica-m-darkroom"></a>[leica-m-darkroom](02-tools-repair/leica-m-darkroom.md) | @marvinsir | Phone darkroom app | Offline Android darkroom app: M9 CCD colour model developing RAW locally on the phone, with film-negative development and LUTs |
| <a id="m9-simulation"></a>[m9-simulation](04-research/m9-simulation.md) | @Starship111-dyx | Colour simulation LUT | M9 colour-science simulation: STD 33-point .cube LUT (Rec.709) and a web demo |

## M10 research

| Project | Author | What | Does what |
| --- | --- | --- | --- |
| <a id="leica-m10-toolkit"></a>[leica-m10-toolkit](04-research/leica-m10-toolkit.md) | @Issue421 | M10 firmware analysis toolkit | Read-only analysis: package codec and offline inspection, XPan frame, ASC/film filters, touchscreen research; no firmware writer, no flashing (MIT) |
| <a id="leica-m10-shutter-counter"></a>[leica-m10-shutter-counter](02-tools-repair/leica-m10-shutter-counter.md) | @diogodh | M10 shutter counter | Wi-Fi read-only shutter count/serial/firmware/battery; excludes Live View shutter actions (MIT) |

## M240 projects

| Project | Author | What | Does |
| --- | --- | --- | --- |
| <a id="leica-m240-shutter-counter"></a>[leica-m240-shutter-counter](02-tools-repair/leica-m240-shutter-counter.md) | @diogodh | M240 shutter counter | USB read-only shutter count; author states not hardware-tested (MIT) |

## M11 research

| Project | Author | What | Does |
| --- | --- | --- | --- |
| <a id="m11-firmware-notes"></a>[m11-firmware-notes](04-research/m11-firmware-notes.md) | @matnetik | M11 firmware reverse engineering | .FW container, integrity checks, JPEG color pipeline tables and rebuild tooling; no firmware binaries, modified flashing risks bricking/warranty (MIT) |
| <a id="m11-emulator"></a>[m11-emulator](04-research/m11-emulator.md) | @YutingXu | M11 emulator | Boots stock M11 2.6.4 firmware on a computer or plays a simulated M11; no firmware included, never connects to a camera (GPL-2.0) |
| <a id="leica-m240-shutter-count-investigation"></a>[M240 shutter count investigation](04-research/leica-m240-shutter-count-investigation.md) | @sawysockii | M240 shutter count research | Hands-on proof the M240 has no readable lifetime count, with M240/M10/M11 debug-menu combinations (no licence stated) |
| <a id="msetter"></a>[msetter](02-tools-repair/msetter.md) | @timoarnall | M11 profile setup tool | Big-screen user profiles exported as settings.lcse; back up before importing (MIT) |
| <a id="m11-shutter-count"></a>[M11ShutterCount](02-tools-repair/m11-shutter-count.md) | @halftruths | M11 shutter counter | USB-C read-only shutter and usage counters; limited author-tested scope (MIT) |
| <a id="leica-m11-ev-lock"></a>[leica-m11-ev-lock](04-research/leica-m11-ev-lock.md) | @diversario | M11 AE-lock patch research | M11-D exposure-lock timing analysis and patch record; 🔴 modified-firmware high risk, not recommended for ordinary users (MIT) |

## Sibling model M8 (methods worth borrowing)

| Project | Author | What it is | What it does |
| --- | --- | --- | --- |
| <a id="leica-m8-atelier"></a>[leica-m8-atelier](01-firmware/leica-m8-atelier.md) | @Metalheadache | M8 firmware integration | INFO film presets, three auto-WB modes, camera stats, Quick RAW, dial EV/ISO; link only, full UPD not mirrored (MIT) |
| <a id="leicam8-mod"></a>[LeicaM8-mod](01-firmware/leicam8-mod.md) | @lukebaze | M8 film-look firmware | Kodachrome 64 / Portra 160 film looks for the M8 JPG pipeline (modelled from Kodak datasheets), combinable with the 14-bit DNG patch when flashing |
| <a id="leica-m8-firmware"></a>[leica-m8-firmware](01-firmware/leica-m8-firmware.md) | @gasdevmco | M8 firmware patch | M8 community firmware patches: 14-bit DNG, INFO camera stats, dial EV/ISO, etc.; its model of not bundling Leica firmware and having users patch their own factory file is worth borrowing for the M9 |
| <a id="m8-firmware-refresh"></a>[m8-firmware-refresh](01-firmware/m8-firmware-refresh.md) | @WarsawYing | M8 combined patch | Integrated M8 2.014 patches: arrow-key ISO / white-balance shift, A/B JPG look switching, 14-bit DNG, combining gasdevmco and lukebaze work (bilingual docs) |
| <a id="m8raw2dng2"></a>[m8raw2dng2](02-tools-repair/m8raw2dng2.md) | @botrx555 | RAW-to-DNG tool | Clean-room Python converter for Leica M8 diagnostic-mode RAW dumps to DNG |
| <a id="m8raw2dng"></a>[m8raw2dng](02-tools-repair/m8raw2dng.md) | @BlackCursive | RAW-to-DNG tool | Leica M8 RAW-to-DNG converter (earlier implementation) |
| <a id="rangefinder"></a>[rangefinder](04-research/rangefinder.md) | @yaakovgamliel | Research sources | Research collection for the M8 and other M film cameras (unmaintained since 2020) |

## Other models (film M / SL / Q)

| Project | Author | Model | What it does |
| --- | --- | --- | --- |
| <a id="godox-m6-ttl"></a>[godox-m6-ttl](02-tools-repair/godox-m6-ttl.md) | @sconner1337 | Film M | Godox iT30Pro L flash firmware: true film TTL flash metering on the M6 TTL (and Minolta CLE), verified by the author shooting film (PolyForm Noncommercial) |
| <a id="leica-sl-shutter-counter"></a>[leica-sl-shutter-counter](02-tools-repair/leica-sl-shutter-counter.md) | @ClickCalickClick | SL | Shutter count from undocumented MakerNote tags in SL3 RAW files; SL2 / SL2-S / CL store no count, other information only (MIT) |
| <a id="q3looks"></a>[Q3Looks](02-tools-repair/q3looks.md) | @1VeniVediVeci1 | Q | Windows tool: Q3 43 Looks management + JPG / DNG original copying (licence not stated, introduction + link only) |
| <a id="q3remote"></a>[Q3Remote](02-tools-repair/q3remote.md) | @JWdB9 | Q | Android USB wired Q3 remote: live view, shutter, exposure settings; APK is build-it-yourself (no licence, introduction + link only) |
| <a id="leica-q3-profile-editor"></a>[leica-q3-profile-editor](02-tools-repair/leica-q3-profile-editor.md) | @Giobatta22 | Q | Edit Q3 settings.lcs user profiles locally in the browser; importing edited files is untested on a real camera (GPL-3.0) |

## Related but not M9 (avoiding confusion)

- <a id="open-camera-firmware"></a>[open-camera-firmware](https://github.com/iampaulc/open-camera-firmware)
  (@iampaulc): its Leica support is for D-Lux / V-Lux / C-Lux class Venus-engine
  cameras and the Q (.quf), and has nothing to do with the M9.
- libgphoto2: the M9 is on its USB/PTP control support list (file transfer /
  remote control, not flashing).

## Listing criteria

Directly related to the Leica cameras themselves — centred on the digital M line (M8 / M9 family / M240 / M10 / M11), with film M, SL, Q and other models gathered under “Other models” — with public results (code, documents or data),
and an author who can be credited. To recommend a project: open an issue
with the link and a one-line reason; see [Contributing](CONTRIBUTING.md).


## All projects by type

### Firmware

- [Leica-M-FilmLab Film-Look Firmware [M9/MM firmware]](01-firmware/Leica-M-FilmLab.md) · Cross-model (M9/MM)
- [Leica M9 Pro Max enhanced firmware](01-firmware/Leica-M9-Pro-Max.md) · M9
- [leica-m8-atelier M8 firmware](01-firmware/leica-m8-atelier.md) · M8
- [leica-m8-firmware M8 firmware](01-firmware/leica-m8-firmware.md) · M8
- [leica-m9-film film-filter firmware M9 firmware](01-firmware/leica-m9-film.md) · M9
- [Darkroom 9 film simulation firmware M9 firmware](01-firmware/darkroom-9.md) · M9
- [Flying German application-loader firmware M9 firmware](01-firmware/flying-german.md) · M9
- [LeicaM8-mod M8 firmware](01-firmware/leicam8-mod.md) · M8
- [m8-firmware-refresh M8 firmware](01-firmware/m8-firmware-refresh.md) · M8
- [Firmware Downloads](01-firmware/official-firmware.md) · Cross-model (M8/M9/MM)
- [(Firmware name)](01-firmware/template-community-firmware.md) · Cross-model (template)

### Tools & Repair

- [⭐ On-board method: M9 hot pixel, black pixel, colour dot and line repair tool](02-tools-repair/M9-defect-repair-tool.md) · M9
- [M9 Hot-Pixel / Bad-Line Repair Tool](02-tools-repair/M9-hot-pixel-repair.md) · M9
- [M9 defect table on the card + enhanced firmware (method 2)](02-tools-repair/card-defect-table-enhanced-firmware.md) · Cross-model (M9)
- [CornerFix wide-angle colour-shift correction M8/M9 tool](02-tools-repair/cornerfix.md) · Cross-model (M8/M9)
- [FixBadPixels post-processing repair M9 tool](02-tools-repair/fixbadpixels.md) · M9
- [M9 in-camera defect repair: two methods](02-tools-repair/in-camera-defect-repair.md) · Cross-model (M9)
- [leica-m-darkroom M9 Colour Tool](02-tools-repair/leica-m-darkroom.md) · M9
- [leica-m10-shutter-counter M10 tool](02-tools-repair/leica-m10-shutter-counter.md) · M10
- [leica-m240-shutter-counter M240 tool](02-tools-repair/leica-m240-shutter-counter.md) · M240
- [libgphoto2 tethering library M9 tool](02-tools-repair/libgphoto2.md) · M9
- [M11ShutterCount M11 tool](02-tools-repair/m11-shutter-count.md) · M11
- [m8raw2dng M8 tool](02-tools-repair/m8raw2dng.md) · M8
- [m8raw2dng2 M8 tool](02-tools-repair/m8raw2dng2.md) · M8
- [M9 USB-Tethertool M9 tool](02-tools-repair/m9-usb-tethertool.md) · M9
- [msetter M11 tool](02-tools-repair/msetter.md) · M11
- [(Tool name)](02-tools-repair/template-repair-tool.md) · Cross-model (template)
- [uncoded lens-metadata fixer M9 tool](02-tools-repair/uncoded.md) · M9
- [godox-m6-ttl film M tool](02-tools-repair/godox-m6-ttl.md) · Film M
- [leica-sl-shutter-counter SL tool](02-tools-repair/leica-sl-shutter-counter.md) · SL
- [Q3Looks Q tool](02-tools-repair/q3looks.md) · Q
- [Q3Remote Q tool](02-tools-repair/q3remote.md) · Q
- [leica-q3-profile-editor Q tool](02-tools-repair/leica-q3-profile-editor.md) · Q

### Guides & Troubleshooting

- [M9 family battery and charger](03-guides-troubleshooting/battery-charger.md) · Cross-model (M9 family)
- [M9 family CCD corrosion check](03-guides-troubleshooting/ccd-corrosion.md) · Cross-model (M9 family)
- [M9 family common errors: first checks](03-guides-troubleshooting/common-errors.md) · Cross-model (M9 family)
- [M9 DNG processing basics (merged into Exposure and metering)](03-guides-troubleshooting/dng-processing.md) · Cross-model (M9)
- [M9 exposure and metering](03-guides-troubleshooting/exposure-metering.md) · M9
- [M9 frequently asked questions](03-guides-troubleshooting/faq.md) · Cross-model (M9 family)
- [M9 / M Monochrom firmware update steps](03-guides-troubleshooting/firmware-update.md) · Cross-model (M9 / M Monochrom)
- [All five CCD models compared: M9 / M9-P / M-E / M Monochrom / M8](03-guides-troubleshooting/five-ccd-models-compared.md) · Cross-model (M8/M9/M9-P/M-E/MM)
- [Full 6-bit lens code table](03-guides-troubleshooting/full-6bit-code-table.md) · Cross-model (digital M)
- [M9 high ISO noise and usable range (merged into Exposure and metering)](03-guides-troubleshooting/high-iso-noise.md) · Cross-model (M9)
- [Lens adapters and third-party lenses](03-guides-troubleshooting/lens-adapters-third-party.md) · Cross-model (M mount, M9 examples)
- [M9 family lens detection and 6-bit coding](03-guides-troubleshooting/lens-detection-6bit.md) · Cross-model (M9 family)
- [M Monochrom (CCD original) — what is different](03-guides-troubleshooting/m-monochrom-guide.md) · M9
- [M8 or M9: which to choose](03-guides-troubleshooting/m8-vs-m9.md) · Cross-model (M8/M9)
- [M9 vs M9-P vs M-E: which to buy](03-guides-troubleshooting/m9-m9p-me.md) · M9
- [M9 magenta band in the frame: what to do?](03-guides-troubleshooting/magenta-band.md) · Cross-model (M9)
- [M9 family rangefinder (patch) focus check](03-guides-troubleshooting/rangefinder-check.md) · Cross-model (M9 family)
- [M9 / M9-P / M-E red edge and wide-angle colour shift](03-guides-troubleshooting/red-edge.md) · Cross-model (M9/M9-P/M-E)
- [M9 family repair channels and how to send a camera in](03-guides-troubleshooting/repair-service.md) · Cross-model (M9 family)
- [Choosing an SD card for the M9 family](03-guides-troubleshooting/sd-cards.md) · Cross-model (M9 family)
- [M9 family sensor cleaning](03-guides-troubleshooting/sensor-cleaning.md) · Cross-model (M9 family)
- [Body and lens serial number lookup](03-guides-troubleshooting/serial-number-lookup.md) · Cross-model (Leica bodies & lenses)
- [Service menu (M240 / M10 / M11): look, don't touch cross-model guide](03-guides-troubleshooting/service-menu.md) · Cross-model (M240/M10/M11)
- [How to check the M9 family shutter count](03-guides-troubleshooting/shutter-count.md) · Cross-model (M9 family)
- [M9 family long-term storage and humidity](03-guides-troubleshooting/storage-humidity.md) · Cross-model (M9 family)
- [M9 family used-buying checklist](03-guides-troubleshooting/used-buying-checklist.md) · Cross-model (M9 family)

### Research & Reverse Engineering

- [AnyCam + OffLineM9 M9 Colour](04-research/anycam-offlinem9.md) · M9
- [leica-bedrock M9 research ⭐](04-research/leica-bedrock.md) · M9
- [leica-m10-toolkit M10 research](04-research/leica-m10-toolkit.md) · M10
- [leica-m11-ev-lock M11 research](04-research/leica-m11-ev-lock.md) · M11
- [leica-m9-firmware M9 research ⭐](04-research/leica-m9-firmware.md) · M9
- [leica-m9-research-public M9 research](04-research/leica-m9-research-public.md) · M9
- [leica-m9-style-lut M9 Colour](04-research/leica-m9-style-lut.md) · M9
- [LeicaHacks M8/M9 tools](04-research/leicahacks.md) · Cross-model (M8/M9)
- [m11-firmware-notes M11 research](04-research/m11-firmware-notes.md) · M11
- [m11-emulator M11 research](04-research/m11-emulator.md) · M11
- [M240 shutter count investigation M240 research](04-research/leica-m240-shutter-count-investigation.md) · M240
- [m9-simulation M9 Colour](04-research/m9-simulation.md) · M9
- [rangefinder M8 research sources](04-research/rangefinder.md) · M8
- [Research Projects](all-projects.md) · Cross-model (all digital M)

### Resources & Links

- [Resources & links](05-links/README.md): official downloads, manuals, forums and repair resources

### Templates (not listed projects)

- [Community firmware page template](01-firmware/template-community-firmware.md)
- [Repair tool page template](02-tools-repair/template-repair-tool.md)

